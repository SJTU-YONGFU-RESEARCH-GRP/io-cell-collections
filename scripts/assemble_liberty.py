#!/usr/bin/env python3
"""Assemble an original header and matching original cell fragments externally.

Derived output is explicit, source-pinned and never written over a vendor view.
No PVT, timing, power, function, cell name or unit is converted.
"""
import argparse
import hashlib
import json
from pathlib import Path

from import_assets import REPO, MANIFEST, bounded, load_manifest
from view_metadata import comments, liberty


def assemble(root, manifest, header_path, output):
    root = root.resolve(); output = output.resolve()
    if output == root or root in output.parents:
        raise ValueError('Derived output must be outside the repository')
    if output.exists() or output.with_suffix(output.suffix + '.sources.json').exists():
        raise ValueError('Derived output or provenance receipt already exists')
    header = next((f for f in manifest['files'] if f['path'] == header_path and f['view'] == 'liberty'), None)
    if not header:
        raise ValueError('Header is not a registered Liberty entry')
    condition = Path(header_path).stem.split('__')[-1]
    fragments = sorted((f for f in manifest['files'] if f['library_id'] == header['library_id'] and f['view'] == 'liberty_fragment' and f['path'].endswith('__' + condition + '.lib')), key=lambda f:f['path'])
    if not fragments:
        raise ValueError('No matching fragments; use an already complete Liberty file directly')
    pieces = []
    for item in [header, *fragments]:
        data = bounded(root, item['path'], True).read_bytes()
        if len(data) != item['size'] or hashlib.sha256(data).hexdigest() != item['sha256']:
            raise ValueError('Source view changed: ' + item['path'])
        pieces.append(data)
    text = pieces[0].decode('utf-8')
    if liberty(text)['cell_count']:
        raise ValueError('The selected entry already contains cells; do not duplicate them')
    close = text.rfind('}')
    if close < 0 or text[close + 1:].strip():
        raise ValueError('Header does not have an unambiguous final library brace')
    fragment_cells = []
    for item, data in zip(fragments, pieces[1:]):
        summary = liberty(data.decode('utf-8'))
        if summary['libraries'] or not summary['cells']:
            raise ValueError('Expected a cell fragment: ' + item['path'])
        fragment_cells.extend(summary['cells'])
    if len(fragment_cells) != len(set(fragment_cells)):
        raise ValueError('Duplicate cell names in one assembled corner')
    banner = b'/* Derived assembly from source-pinned header/fragments; vendor source files are unchanged. */\n'
    combined = banner + text[:close].encode('utf-8') + b'\n' + b'\n'.join(pieces[1:]) + b'\n}\n'
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('xb') as stream:
        stream.write(combined)
    receipt = {'header': header_path, 'condition': condition, 'cells': len(fragment_cells),
               'sha256': hashlib.sha256(combined).hexdigest(),
               'source_files': [{'path': f['path'], 'sha256': f['sha256']} for f in [header,*fragments]],
               'scope': 'Derived original-header/original-cell-fragment assembly, not foundry qualification'}
    with output.with_suffix(output.suffix + '.sources.json').open('x') as stream:
        stream.write(json.dumps(receipt,indent=2)+'\n')
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__);parser.add_argument('--header', required=True);parser.add_argument('--output', type=Path, required=True);parser.add_argument('--manifest', type=Path, default=MANIFEST);args=parser.parse_args()
    result=assemble(REPO,load_manifest(args.manifest),args.header,args.output)
    print(json.dumps({k:v for k,v in result.items() if k!='source_files'}))

if __name__=='__main__':main()

"""Read-only summaries of native cell views; no numerical table rewriting."""
import gzip
import re
from pathlib import Path

NAME = r'\(\s*(?:"([^"\n]+)"|([^\s)]+))\s*\)'
CELL = re.compile(r'\bcell\s*' + NAME + r'\s*\{')
PIN = re.compile(r'\b(pin|pg_pin)\s*' + NAME + r'\s*\{')


def read_text(path):
    path = Path(path)
    if path.suffix.lower() == '.gz':
        with gzip.open(path, 'rt', encoding='utf-8', errors='replace') as source:
            return source.read()
    return path.read_text(encoding='utf-8', errors='replace')


def comments(text):
    # String-aware linear removal; a comment marker inside a quoted function
    # or file path must not hide unrelated declarations.
    output = []
    cursor = 0
    scanner = re.compile(r'"(?:\\.|[^"\\])*"|/\*|//', re.S)
    while cursor < len(text):
        match = scanner.search(text, cursor)
        if match is None:
            output.append(text[cursor:]); break
        if match.group().startswith('"'):
            output.append(text[cursor:match.end()]); cursor = match.end()
        elif match.group() == '/*':
            end = text.find('*/', match.end())
            if end < 0:
                raise ValueError('Unterminated source comment')
            output.append(text[cursor:match.start()]); output.append(' '); cursor = end + 2
        else:
            end = text.find('\n', match.end())
            output.append(text[cursor:match.start()])
            if end < 0:
                break
            output.append('\n'); cursor = end + 1
    return ''.join(output)


def liberty(text):
    clean = comments(text)
    matches = list(CELL.finditer(clean))
    cells = {}
    for index, match in enumerate(matches):
        name = match.group(1) or match.group(2)
        end = matches[index + 1].start() if index + 1 < len(matches) else len(clean)
        body = clean[match.end():end]
        pins = list(PIN.finditer(body)); values = {}
        for n, pin in enumerate(pins):
            piece = body[pin.end():pins[n + 1].start() if n + 1 < len(pins) else len(body)]
            direction = re.search(r'\bdirection\s*:\s*([^;]+);', piece)
            pg_type = re.search(r'\bpg_type\s*:\s*([^;]+);', piece)
            values[pin.group(2) or pin.group(3)] = {
                'kind': pin.group(1),
                'direction': direction.group(1).strip().strip('"') if direction else None,
                'pg_type': pg_type.group(1).strip().strip('"') if pg_type else None}
        cells[name] = values
    libraries = [a or b for a, b in re.findall(r'\blibrary\s*' + NAME, clean)]
    nominal = {}
    for key in ('time_unit', 'voltage_unit', 'current_unit', 'leakage_power_unit', 'nom_voltage', 'nom_temperature', 'nom_process'):
        m = re.search(r'\b' + key + r'\s*:\s*([^;]+);', clean)
        if m:
            nominal[key] = m.group(1).strip().strip('"')
    return {'libraries': libraries, 'cells': cells, 'cell_count': len(cells), 'native_attributes': nominal,
            'summary_scope': 'cell/pin names, directions and selected native attributes; timing tables are retained in original files'}


def lef(text):
    clean = comments(text)
    starts = list(re.finditer(r'^\s*MACRO\s+(\S+)', clean, re.M | re.I)); cells = {}
    for i, m in enumerate(starts):
        body = clean[m.end():starts[i + 1].start() if i + 1 < len(starts) else len(clean)]
        cells[m.group(1)] = sorted(set(re.findall(r'^\s*PIN\s+(\S+)', body, re.M | re.I)))
    return {'cells': cells, 'cell_count': len(cells)}


def verilog(text):
    clean = comments(text); cells = {}
    pattern = re.compile(r'\bmodule\s+(\\\S+|[A-Za-z_$][\w$]*)\s*(?:#\s*\([^;]*?\)\s*)?\((.*?)\)\s*;(.*?)\bendmodule\b', re.S)
    for m in pattern.finditer(clean):
        names = []
        for declaration in re.findall(r'\b(?:input|output|inout)\s+([^;]+);', m.group(3)):
            declaration = re.sub(r'\[[^]]*\]|\b(?:wire|reg|logic|signed|unsigned|tri)\b', ' ', declaration)
            names += [p.strip() for p in declaration.split(',') if p.strip()]
        cells[m.group(1).lstrip('\\')] = sorted(set(names))
    return {'cells': cells, 'cell_count': len(cells), 'note': 'Declared ports across source conditionals are observed without macro normalization.'}


def cdl(text):
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('*'):
            continue
        if line.startswith('+') and lines:
            lines[-1] += ' ' + line[1:]
        else:
            lines.append(line)
    cells = {}
    for line in lines:
        if re.match(r'^\.subckt\b', line, re.I):
            words = line.replace('(', ' ').replace(')', ' ').split()
            pins = []
            for word in words[2:]:
                if '=' in word or word.lower().startswith('param'):
                    break
                pins.append(word)
            cells[words[1]] = pins
    return {'cells': cells, 'cell_count': len(cells)}

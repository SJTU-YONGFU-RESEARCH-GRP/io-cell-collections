# IO / Pad Cell Libraries

Reviewed redistributable original cell-library views with per-source licenses and exact source hashes. This collection is independent of the private team snapshots.

## First source snapshot — 2026-11-24

**3 library families**, **270 original source files**, **181.06 MiB** uncompressed selected file bytes. Counts describe files and library families, not qualified processes.

[Manifest](docs/manifest.json) · [Selection and limitations](docs/README.md) · [Validation](docs/validation.json)

| Family | Process/source grouping | Selected Liberty cells | Availability |
| --- | --- | ---: | --- |
| [gf180mcu_fd_io](gf180mcu/gf180mcu_fd_io/snapshot_7c52384549cd/README.md) | gf180mcu | 14 | Original Liberty header/fragments; external assembly required |
| [sg13g2_io](ihp-sg13g2/sg13g2_io/snapshot_2935954230d6/README.md) | ihp-sg13g2 | 22 | Readable views; native pairing observations |
| [ICsprout_55LLULP1233_IO_251013](ics55/ICsprout_55LLULP1233_IO_251013/snapshot_b9a77e690c6f/README.md) | ics55 | 12 | Readable views; native pairing observations |

## Setup and verification

```sh
python3 scripts/import_assets.py verify
python3 -m unittest discover -s scripts -p 'test_*.py'
```

Follow each snapshot README for original load paths, native PVT/units, missing files and pin conventions. **GF180 timing entries require an external header/fragment assembly** using the supplied script; do not load a header alone and assume it contains cells. IHP provides directly readable whole-library entries.

The initial selection keeps one traced source version per family and does not duplicate equivalent source formats. Native TT/typical is preferred; identifiable fast/slow files are included where selected. ICS55 standard cells use a TT-first entry because each native NLDM file is about 81 MB; other corners remain listed as deferred. No source timing tables or geometry were simplified to achieve a smaller file.

## Boundaries

- IO/pad, supply, corner, spacer and source-defined ESD support cells belong here. Core standard cells are maintained in `standard-cell-libraries` / `standard-cell-collections`.
- SRAM, PLL/ADC macros, transistor primitive PCells, device model cards, DRC/LVS/PEX decks, OA/CDB databases, compiled duplicate .db, characterization datasets and run outputs are excluded.
- Files at or above 100 MiB are omitted with original path/size and reason. No Git LFS, split-file payload or newly compressed large-file substitute is used. Original vendor .lib.gz files are retained byte-for-byte.
- Native cell/pin/PVT observations, tool reads and silicon/signoff qualification are separate. No library recharacterization, whole-library DRC/LVS or all-corner signoff was performed.
- SPICE and PV resources remain in their existing repositories. The PDK Platform original trees, API, databases and running services were not modified.

## Source and license handling

SOURCE.json and the repository manifest record source identifiers, relative upstream paths, file SHA-256 values, editions and structural observations. Original headers and source-specific licenses remain authoritative; no repository-wide license replaces them. Public classification is based on source permission, not a foundry or academic label. Only the reviewed GF180/IHP/ICS55 sources enter this public first batch.

For a source-pinned repeat import, use an **external** JSON source map (see [example](docs/source-map.example.json)), then `plan`, `apply`, and `verify --check-source`. The importer preflights source hashes and destination conflicts and does not execute vendor scripts or rewrite source files.

# sg13g2_io

**Original source edition:** `git-e73adb404573`. **Library role:** IO / pads.

Original bytes, internal relative filenames, native PVT and source notices are retained. The selected source files and exact SHA-256 hashes are in [SOURCE.json](SOURCE.json). Source-file availability and parser/tool smoke results do not qualify the whole library for signoff.

## Selected views

| View | Files | Observed unique cells |
| --- | ---: | ---: |
| cdl | 2 | 45 |
| gds | 1 | 47 |
| lef | 2 | 22 |
| liberty | 6 | 22 |
| verilog | 1 | 22 |

## Native timing entries

| Original entry | Native characterization | Cells directly in file |
| --- | --- | ---: |
| [`sg13g2_io_fast_1p32V_3p6V_m40C.lib`](lib/sg13g2_io_fast_1p32V_3p6V_m40C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.32, nom_temperature=-40, nom_process=1 | 22 |
| [`sg13g2_io_fast_1p65V_3p6V_m40C.lib`](lib/sg13g2_io_fast_1p65V_3p6V_m40C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.65, nom_temperature=-40, nom_process=1 | 22 |
| [`sg13g2_io_slow_1p08V_3p0V_125C.lib`](lib/sg13g2_io_slow_1p08V_3p0V_125C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.08, nom_temperature=125, nom_process=1 | 22 |
| [`sg13g2_io_slow_1p35V_3p0V_125C.lib`](lib/sg13g2_io_slow_1p35V_3p0V_125C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.35, nom_temperature=125, nom_process=1 | 22 |
| [`sg13g2_io_typ_1p2V_3p3V_25C.lib`](lib/sg13g2_io_typ_1p2V_3p3V_25C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.2, nom_temperature=25, nom_process=1 | 22 |
| [`sg13g2_io_typ_1p5V_3p3V_25C.lib`](lib/sg13g2_io_typ_1p5V_3p3V_25C.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1pW, nom_voltage=1.5, nom_temperature=25, nom_process=1 | 22 |

Use the selected original timing entry directly, with its native units/PVT:

```tcl
read_liberty "ihp_sg13g2/sg13g2_io/platform_2935954230d6/lib/sg13g2_io_typ_1p2V_3p3V_25C.lib"
```

This path is relative to the repository root. Tool-specific support for native compressed Liberty must be checked on the actual tool build; do not rewrite or rename corner sections.

## Pairing observations

| View | Cells observed | Also in selected Liberty cell set | Exact-name pin differences |
| --- | ---: | ---: | ---: |
| lef | 22 | 22 | 0 |
| verilog | 22 | 22 | 0 |
| cdl | 45 | 22 | 0 |
| gds | 47 | 22 | 0 |

Cell-set differences and per-cell pin differences are retained in `SOURCE.json`. Power/substrate pins, conditional Verilog ports, internal Liberty pins, hierarchy/helper geometry and physical-only cells can explain differences. No automatic case/bus/rail renaming or electrical equivalence is inferred. A shared cell name alone is not a signoff or version-compatibility result.

## Source selection notes

- Distinct 1.2 V and 1.5 V core characterization conditions are retained in their native names.
- Deferred source views/corners: 0; see the manifest for native paths and sizes.

## Source terms

Apache-2.0; per-file notices apply.
- [c71d239df917_LICENSE](source_notices/c71d239df917_LICENSE)

## PDK type and library permission

- PDK type: `open_source`.
- Library-license status: `redistributable_with_notices`.
- License status is an annotation; it does not add a directory level or determine the PDK category.
- Original source terms govern use and redistribution independently of GitHub visibility.

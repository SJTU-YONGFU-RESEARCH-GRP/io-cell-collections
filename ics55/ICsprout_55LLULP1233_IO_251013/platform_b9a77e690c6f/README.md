# ICsprout_55LLULP1233_IO_251013

**Original source edition:** `v1.10.103-IO-251013`. **Library role:** IO / pads.

Original bytes, internal relative filenames, native PVT and source notices are retained. The selected source files and exact SHA-256 hashes are in [SOURCE.json](SOURCE.json). Source-file availability and parser/tool smoke results do not qualify the whole library for signoff.

## Selected views

| View | Files | Observed unique cells |
| --- | ---: | ---: |
| cdl | 1 | 69 |
| gds | 1 | 24 |
| lef | 1 | 23 |
| liberty | 4 | 12 |
| verilog | 1 | 13 |

## Native timing entries

| Original entry | Native characterization | Cells directly in file |
| --- | --- | ---: |
| [`ICSIOA_N55_3P3_ff_1p32_3p63_m40c.lib`](liberty/ICSIOA_N55_3P3_ff_1p32_3p63_m40c.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1mA, leakage_power_unit=1nW, nom_voltage=3.630000, nom_temperature=-40.000000, nom_process=1.000000 | 12 |
| [`ICSIOA_N55_3P3_ff_1p32_3p63v_0c.lib`](liberty/ICSIOA_N55_3P3_ff_1p32_3p63v_0c.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1mA, leakage_power_unit=1nW, nom_voltage=3.630000, nom_temperature=0.000000, nom_process=1.000000 | 12 |
| [`ICSIOA_N55_3P3_ss_1p08_2p97_125c.lib`](liberty/ICSIOA_N55_3P3_ss_1p08_2p97_125c.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1mA, leakage_power_unit=1nW, nom_voltage=2.970000, nom_temperature=125.000000, nom_process=1.000000 | 12 |
| [`ICSIOA_N55_3P3_tt_1p2_3p3_25c.lib`](liberty/ICSIOA_N55_3P3_tt_1p2_3p3_25c.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1mA, leakage_power_unit=1nW, nom_voltage=3.300000, nom_temperature=25.000000, nom_process=1.000000 | 12 |

Use the selected original timing entry directly, with its native units/PVT:

```tcl
read_liberty "ics55/ICsprout_55LLULP1233_IO_251013/platform_b9a77e690c6f/liberty/ICSIOA_N55_3P3_tt_1p2_3p3_25c.lib"
```

This path is relative to the repository root. Tool-specific support for native compressed Liberty must be checked on the actual tool build; do not rewrite or rename corner sections.

## Pairing observations

| View | Cells observed | Also in selected Liberty cell set | Exact-name pin differences |
| --- | ---: | ---: | ---: |
| lef | 23 | 12 | 12 |
| verilog | 13 | 12 | 11 |
| cdl | 69 | 12 | 12 |
| gds | 24 | 12 | 0 |

Cell-set differences and per-cell pin differences are retained in `SOURCE.json`. Power/substrate pins, conditional Verilog ports, internal Liberty pins, hierarchy/helper geometry and physical-only cells can explain differences. No automatic case/bus/rail renaming or electrical equivalence is inferred. A shared cell name alone is not a signoff or version-compatibility result.

## Source selection notes

- IO characterization is independent of the missing ICS55 transistor model cards; no transistor simulation qualification is implied.
- Deferred source views/corners: 2; see the manifest for native paths and sizes.

## Source terms

Apache-2.0.
- [58889a0f774b_LICENSE](source_notices/58889a0f774b_LICENSE)

## PDK type and library permission

- PDK type: `open_source`.
- Library-license status: `redistributable_with_notices`.
- License status is an annotation; it does not add a directory level or determine the PDK category.
- Original source terms govern use and redistribution independently of GitHub visibility.

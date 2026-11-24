# gf180mcu_fd_io

**Original source edition:** `git-de3240d7529a-original`. **Library role:** IO / pads.

Original bytes, internal relative filenames, native PVT and source notices are retained. The selected source files and exact SHA-256 hashes are in [SOURCE.json](SOURCE.json). Source-file availability and parser/tool smoke results do not qualify the whole library for signoff.

## Selected views

| View | Files | Observed unique cells |
| --- | ---: | ---: |
| cdl | 14 | 14 |
| verilog | 14 | 14 |
| gds | 42 | 2252 |
| lef | 42 | 14 |
| liberty_fragment | 126 | 14 |
| liberty | 9 | 14 |

## Native timing entries

| Original entry | Native characterization | Cells directly in file |
| --- | --- | ---: |
| [`gf180mcu_fd_io__ff_n40C_2v75.lib`](liberty/gf180mcu_fd_io__ff_n40C_2v75.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=2.750000, nom_temperature=-40.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__ff_n40C_3v63.lib`](liberty/gf180mcu_fd_io__ff_n40C_3v63.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=3.630000, nom_temperature=-40.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__ff_n40C_5v50.lib`](liberty/gf180mcu_fd_io__ff_n40C_5v50.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=5.500000, nom_temperature=-40.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__ss_125C_2v25.lib`](liberty/gf180mcu_fd_io__ss_125C_2v25.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=2.250000, nom_temperature=125.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__ss_125C_2v97.lib`](liberty/gf180mcu_fd_io__ss_125C_2v97.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=2.970000, nom_temperature=125.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__ss_125C_4v50.lib`](liberty/gf180mcu_fd_io__ss_125C_4v50.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=4.500000, nom_temperature=125.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__tt_025C_2v50.lib`](liberty/gf180mcu_fd_io__tt_025C_2v50.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=2.500000, nom_temperature=25.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__tt_025C_3v30.lib`](liberty/gf180mcu_fd_io__tt_025C_3v30.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=3.300000, nom_temperature=25.000000, nom_process=1.000000 | 0 |
| [`gf180mcu_fd_io__tt_025C_5v00.lib`](liberty/gf180mcu_fd_io__tt_025C_5v00.lib) | time_unit=1ns, voltage_unit=1V, current_unit=1uA, leakage_power_unit=1uW, nom_voltage=5.000000, nom_temperature=25.000000, nom_process=1.000000 | 0 |

These original Liberty entries are **headers/templates**, not complete timing libraries. The matching original cell fragments are included in their native paths. Generate a derived full library in your external run directory:

```sh
python3 scripts/assemble_liberty.py \
  --header "gf180/gf180mcu_fd_io/platform_7c52384549cd/liberty/gf180mcu_fd_io__tt_025C_2v50.lib" \
  --output /absolute/path/to/run/assembled.lib
```

Run from the repository root. The tool checks every input hash and writes a provenance receipt next to the derived output. It does not modify original headers, cell fragments, pin functions, units or timing/power tables. Select the native rail/corner explicitly; do not combine fragments from different conditions.

## Pairing observations

| View | Cells observed | Also in selected Liberty cell set | Exact-name pin differences |
| --- | ---: | ---: | ---: |
| lef | 14 | 14 | 0 |
| verilog | 14 | 14 | 0 |
| cdl | 14 | 14 | 0 |
| gds | 2252 | 14 | 0 |

Cell-set differences and per-cell pin differences are retained in `SOURCE.json`. Power/substrate pins, conditional Verilog ports, internal Liberty pins, hierarchy/helper geometry and physical-only cells can explain differences. No automatic case/bus/rail renaming or electrical equivalence is inferred. A shared cell name alone is not a signoff or version-compatibility result.

## Source selection notes

- 3LM/4LM/5LM native physical variants remain separate filenames; no cross-stack replacement.
- Deferred source views/corners: 3; see the manifest for native paths and sizes.

## Source terms

Apache-2.0.
- [cfc7749b96f6_LICENSE](source_notices/cfc7749b96f6_LICENSE)

## PDK type and library permission

- PDK type: `open_source`.
- Library-license status: `redistributable_with_notices`.
- License status is an annotation; it does not add a directory level or determine the PDK category.
- Original source terms govern use and redistribution independently of GitHub visibility.

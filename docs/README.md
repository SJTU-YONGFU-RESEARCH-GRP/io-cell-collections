# Cell-library source selection and validation boundary

The first batch uses the original GF180MCU, IHP SG13G2, ICS55, HLMC55LP, SMIC180 and SKY130 SCL trees where material was actually found. It does not claim every platform process has standard-cell and IO libraries. No compatible SKY130 IO distribution was identified in the inspected first-batch sources; no directory is fabricated for it.

## Selection

One traced source edition is used per family. Height/Vt/supply and native metal-stack variants are retained in original labels rather than merged. Original basic/logic_synth/NLDM is preferred over duplicate CCS/ECSM or .db. Missing views from the chosen edition are recorded instead of borrowing another version. Each selected file is copied without byte or newline normalization.

GF180 complete-library timing files in this source are headers/templates: matching per-cell timing fragments are necessary dependencies, not duplicate assembled libraries. Only fragments for selected PVT conditions are included. The assembly helper emits a clearly derived full Liberty and source-hash receipt into an external run directory; original files remain unchanged. Digital UDP Verilog dependencies are retained without pulling in transistor models.

ICS55 standard-cell NLDM files are about 81 MB each. This TT-first batch retains one original nominal file per H7CH/H7CL/H7CR family. FF/SS and extra RC/temperature choices remain deferred, with native source paths and sizes in the manifest. ICS55 can have characterized cell views even though a transistor model is missing from its source release.

## Known native differences

- Liberty internal state pins, Verilog optional power ports, CDL substrate/well terminals, GDS helper structures and physical-only cells can yield different name or pin sets. Exact observations are preserved; no automatic alias or electrical equivalence is asserted.
- Some IHP core Liberty entries omit supply pins that are explicit in physical/netlist views. GF180 core RTL/physical/CDL conventions also differ for supply/well/internal pins. Those conventions are documented observations, not edited away.
- ICS55 physical/netlist sets include cells beyond its selected timing set; one H7CL Liberty cell is not observed in its primary LEF. Inspect SOURCE.json before using a particular cell/view combination.
- HLMC logical-only releases in this batch do not provide matched LEF/GDS in the same source tree. The large HLMC ldst timing files are omitted at the 100 MiB limit. HLMC IO's large CDL is likewise omitted, and its PHANTOM GDS files are labelled abstract.
- SKY130 9T SCL physical-only cells do not all have RTL/CDL/timing. This separate SCL source is kept private because public redistribution was not established from its selected source package.

## Verification

All selected files are SHA-256 checked, all selected readable views are summarized, and selected GDS/OAS files are opened by KLayout. Pairing uses exact native cell and port names with differences recorded. Metadata extraction does not rewrite any timing/power table, coordinate, unit or model.

Representative tool checks cover IHP SG13G2 nominal 1.20 V/25 C combinational-plus-DFF mapping in Yosys and design/library linking in OpenSTA, plus external GF180 standard/IO Liberty assembly and OpenSTA reads. These are finite software/data smoke cases, not foundry signoff, cell characterization or a timing-performance claim. Refer to validation.json for exact inputs and results.

Repeated import adds no files and refuses differing existing content, source changes, boundary escapes and public sources without a notice record. Runtime outputs belong outside the repository. Private parents must pin an already published public child; initialization follows that fixed commit, never an implicit latest-remote update.

## Classification contract

See [STANDARDIZATION.md](../STANDARDIZATION.md) for the current directory and permission contract. License-pending status is metadata only.

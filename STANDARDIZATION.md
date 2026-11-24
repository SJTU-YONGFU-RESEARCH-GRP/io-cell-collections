# Cell-library directory standard

The resource prefixes follow SPICE's `private-models` / `public-models` style and PV's commercial / open-PDK grouping. These names describe PDK type, not GitHub visibility or an automatic redistribution grant.

## Main repository

```text
private-libraries/<process>/<native-family>/platform_<source-tree-hash12>/
public-libraries/<process>/<native-family>/platform_<source-tree-hash12>/
public-libraries/collections/  # pinned, independently published collection submodule
```

`private-libraries` means commercial PDKs; `public-libraries` means open-source PDKs. Both are inside the existing private main repository. Pending-permission SKY130 libraries use the normal `public-libraries/sky130/.../platform_<hash>/` path and are labelled `pending_review` in SOURCE.json, the catalog and README. Permission status never inserts a path component.

The `collections` directory is a Git submodule storage boundary, not a third PDK category or a license category. A Gitlink cannot also contain parent-tracked files, so the mount leaves room for open-PDK libraries retained in the main repository. The combined catalog resolves the actual directory for every family.

## Standalone collection

```text
<process>/<native-family>/platform_<source-tree-hash12>/
```

The collection contains only its already reviewed redistributable open-PDK libraries. Its GitHub visibility stays public. Main-repository commercial and permission-pending material is not added to it.

## Naming and provenance

- Process directories use lowercase letters, digits and underscores. Canonical names include `gf180`, `ihp_sg13g2`, `ics55`, `sky130`, `hlmc55lp`, `smic180` and `smic180v3ebcd` where present. `gf180mcu` and `ihp-sg13g2` remain explicit aliases. Native vendor family and file names keep their original spelling.
- `smic180` is the existing standard-cell source grouping, not a claim that all its libraries equal the IO process `smic180v3ebcd`. No different SMIC technologies are merged merely to match a name.
- `platform_<hash>` retains the first 12 characters of the original source-tree SHA-256. Stable library IDs, full hashes, source paths, selected file bytes and modes remain unchanged.
- A library adds the necessary family layer before its version; SPICE models and PV tool/deck layouts retain their own resource-specific layers.
- `pdk_type` (`commercial` / `open_source`), `library_license_status` (`vendor_terms_apply` / `redistributable_with_notices` / `pending_review`) and `repository_visibility` are separate fields. Publication checks require established library permission plus source notices regardless of PDK type or path name.
- `docs/path-migration.json` maps earlier path prefixes to this layout. Original snapshot contents are never renamed internally or normalized. Existing electrical/tool-read results remain bounded evidence for identical payloads, not fresh characterization or signoff.

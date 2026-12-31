# ISO 18626 — 2021 comparison baseline

Interlibrary loan and resource-sharing transactions

This branch preserves a minimally corrected baseline for reviewing the proposed revision of ISO 18626. It does not contain the proposed 2027 amendments. The working-group review branch will contain the candidate revision, associated documentation, and functional change inventory.

## Schema

[ISO-18626.xsd](ISO-18626.xsd) is a minimally corrected copy of the saved file originally named `ISO-18626-2021-3.xsd`. It is retained under a version-neutral filename to allow direct Git comparisons with the corresponding candidate schema on the review branch.

| Property | Value |
|---|---|
| Original filename | ISO-18626-2021-3.xsd |
| Source reference | [CILLT schema URL](https://illtransactions.org/schemas/ISO-18626-2021-3.xsd) |
| Revision in source header | 2021-3, December 2025 |
| Target namespace | `http://illtransactions.org/2013/iso18626` |
| Original size | 25,984 bytes |
| Baseline size | 25,981 bytes |
| Original SHA-256 | `15ab225e033c07031d24c8a2166a388897457a380e9a3c9d4a67f92b299d20f1` |
| Corrected baseline SHA-256 | `2620f015e75ba644f015702126ff62ea3760f3ed39d33b671d6ace1e1b5730b3` |

Provenance: the baseline is the previously saved copy supplied by Allen Jones on 21 March 2026. The live source URL could not be independently retrieved during packaging on 30 December 2026. The saved copy's header identifies revision 2021-3. The original hash records the saved source; the corrected baseline hash records the exact bytes used for comparison.

### Baseline correction

At line 270 of the saved 2021-3 schema, the declaration of `sentToPatron` used `type="xs:type_yesNo"`. This references a nonexistent built-in XML Schema type. The baseline corrects the reference to `type="type_yesNo"`, which resolves to the existing local type.

This one-token correction allows successful XSD 1.0 compilation. No other bytes have changed from the saved source. It is a documented baseline correction, not a proposed 2027 functional amendment.

The original file's CRLF line endings are preserved. A whitespace-insensitive comparison (for example, `git diff --ignore-space-at-eol`) can help distinguish actual schema changes from line-ending differences.

## 2021 open codes

The [CILLT 2021 open-code tables](https://illtransactions.org/opencode/2021/) are the source for the accompanying machine-readable sample, whose source update date is 1 August 2022.

| File | Purpose |
|---|---|
| [openCodes-2021.xml](docs/openCodes/openCodes-2021.xml) | Unofficial machine-readable representation of the retrieved 2021 open-code tables |
| [openCodes-2021-registry.xsd](docs/openCodes/openCodes-2021-registry.xsd) | Sample structural schema for that registry |
| [openCodes-2021-values.xsd](docs/openCodes/openCodes-2021-values.xsd) | Sample generated value-validation schema |
| [generate-open-codes-xsd.py](docs/openCodes/generate-open-codes-xsd.py) | Generator for the value-validation schema |

The sample preserves the retrieved lexical values, default scheme URIs and row dates. Explanatory descriptions are normalized or summarized rather than represented as an official transcription. The sample registry namespace and related schemas are not adopted CILLT registry formats. No proposed 2027 code additions are included. The sample does not impose additional closed-enumeration restrictions on the published ISO 18626 message schema.

The registry XML validates against its sample registry XSD; both sample XSDs compile. The corrected protocol XSD also compiles successfully in XSD 1.0.

## Scope and review status

The published ISO 18626:2021 standard and its applicable maintenance information remain the authoritative references. This repository does not reproduce the standard's normative text or claim to supersede the published edition.

The review branch will contain the proposed 2027 schema, normative proposals, examples, reference tables and change inventory. Those materials are working-group proposals for review, not an adopted International Standard or a formal ISO ballot.

The original schema is retained with its source attribution intact. No new licence or rights grant over the source material is asserted by this baseline README.

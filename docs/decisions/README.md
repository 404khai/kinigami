# Decision log

Append-only record of Kinigami's engineering decisions (Q39).

## Rules

- Every decision has a stable ID (`Q<n>`). IDs are never reused or renumbered.
- Records are never rewritten to change their meaning. Typos may be fixed only if the meaning is unchanged, and the fix must be noted in the record's revision notes.
- A decision is changed only by a **new** record that names what it supersedes. The old record stays, with its status set to `superseded` and a pointer to its replacement.
- Each record states its provenance. Distinguish verbatim owner text, condensed summaries of owner text, and information known only by reference.
- Decisions set requirements. The current, consolidated requirements live in [`../requirements/`](../requirements/README.md). If a requirement and its source decision disagree, the decision governs and the requirement is fixed.

## Record template

```markdown
# Q<n> — <title>

| Field | Value |
| --- | --- |
| Status | accepted / superseded |
| Recorded | YYYY-MM-DD |
| Supersedes | — / Q<m> |
| Superseded by | — / Q<k> |
| Provenance | verbatim / condensed from owner decision / reference only |

## Context
## Decision
## Alternatives considered
## Rationale
## Constraints and consequences
## Revision notes
```

## Provenance of the current entries

- **Q1–Q30:** the original question-and-answer text is not available in this repository. [`Q001-Q030-reference-only.md`](Q001-Q030-reference-only.md) records only what later decisions state about them. Verbatim archival requires the owner to supply the original thread.
- **Q31–Q47:** condensed from the owner's accepted decision text in the design conversation, preserving every decision, constraint, and refinement. They are not verbatim transcripts. Decision dates were not captured separately. All were accepted on or before the recording date.

## Index

| ID | Title | Status |
| --- | --- | --- |
| Q1–Q30 | [Known by reference only](Q001-Q030-reference-only.md) | partially recorded |
| Q31 | [Tabletop-supported connected-chain articulation](Q031-tabletop-chain-articulation.md) | accepted |
| Q32 | [Controller information boundary](Q032-controller-information-boundary.md) | accepted |
| Q33 | [Communication channels](Q033-communication-channels.md) | accepted |
| Q34 | [Power transfer through couplers](Q034-power-transfer.md) | accepted |
| Q35 | [Physics formulation and link representation](Q035-physics-formulation.md) | accepted |
| Q36 | [Coupler engagement model](Q036-coupler-engagement.md) | accepted |
| Q37 | [Physical scale and validated envelope](Q037-physical-scale.md) | accepted |
| Q38 | [Candidate selection process](Q038-candidate-selection.md) | accepted |
| Q39 | [Decision records and preregistration](Q039-records-and-preregistration.md) | accepted |
| Q40 | [First implementation milestone](Q040-first-milestone.md) | accepted |
| Q41 | [Production physics backend](Q041-physics-backend.md) | accepted |
| Q42 | [Toolchain, dependencies, and determinism-relevant build settings](Q042-toolchain-dependencies.md) | accepted |
| Q43 | [Simulated time representation and scheduling](Q043-simulated-time.md) | accepted |
| Q44 | [Data formats and hashes](Q044-data-formats.md) | accepted |
| Q45 | [Inspector architecture](Q045-inspector.md) | accepted |
| Q46 | [Slice 1 analytic validation cases and validation-only forces](Q046-fixture-validation-cases.md) | accepted |
| Q47 | [Friction law for the first analytic validation cases](Q047-reference-friction-law.md) | accepted |
| Q48 | [Fixture-validation reference conditions and tolerances](Q048-fixture-validation-reference-conditions.md) (agent decision under owner delegation) | accepted |
| Q49 | [Acceptance of evaluation protocol revision 2](Q049-accept-evaluation-protocol-revision-2.md) (agent decision under owner delegation) | accepted |
| Q50 | [Inspector UI library and first 3D view](Q050-inspector-ui-library.md) | accepted |
| Q51 | [Recording snapshot payload and interval](Q051-recording-snapshot-payload.md) | accepted |
| Q52 | [Compliant-link qualification criteria](Q052-compliant-link-qualification-criteria.md) (agent decision under owner delegation) | accepted |
| Q53 | [Compliant-link L2 bending reference: exact statics with the tension lever](Q053-compliant-link-l2-bending-reference.md) (agent decision under owner delegation) | accepted |
| Q54 | [Closing the compliant-link slice: solver-settings sensitivity, limits, reference, envelope](Q054-compliant-link-slice-closure.md) (agent decision under owner delegation) | accepted |
| Q55 | [Links in recordings: format version 3](Q055-recording-links-format-v3.md) (agent decision under owner delegation) | accepted |
| Q56 | [Fixture coupler stand-in: geometry, reduced latch model, and parameters](Q056-fixture-coupler-stand-in.md) (agent decision under owner delegation) | accepted |
| Q57 | [Coupler-engagement qualification criteria](Q057-coupler-engagement-qualification-criteria.md) (agent decision under owner delegation) | accepted |
| Q58 | [Coupler protocol revision 2: indexing of the energy audit's pawl work](Q058-coupler-protocol-energy-work-index.md) (agent decision under owner delegation) | accepted |
| Q59 | [Coupler-engagement slice: interim status, findings, and open rulings](Q059-coupler-engagement-interim-status.md) (agent decision under owner delegation) | accepted |
| Q60 | [Coupler-engagement criteria v2: energy audit, activation accounting, capture-zone consistency](Q060-coupler-engagement-criteria-v2.md) (agent decision under owner delegation) | accepted |
| Q61 | [Originality-review procedure](Q061-originality-review-procedure.md) (agent decision under owner delegation) | accepted |
| Q62 | [Gate 1 paper-feasibility criteria and candidate-family distinctness](Q062-gate1-paper-criteria.md) (agent decision under owner delegation) | accepted |
| Q63 | [Gate 1 paper-gate protocol clarifications](Q063-gate1-protocol-clarifications.md) (agent decision under owner delegation) | accepted |
| Q64 | [Gate 1 run 1 disposition: corpus additions, candidate fate, evaluator note](Q064-gate1-run1-disposition.md) (agent decision under owner delegation) | accepted |
| Q65 | [Candidate revision records: file layout and corpus identifiers](Q065-candidate-revision-records.md) (agent decision under owner delegation) | accepted |
| Q66 | [cand-a version 2: revision decisions](Q066-cand-a-v2-revision.md) (agent decision under owner delegation) | accepted |
| Q67 | [Gate 1 run 2 disposition (cand-a v2)](Q067-gate1-run2-disposition.md) (agent decision under owner delegation) | accepted |
| Q68 | [cand-a version 3: revision decisions](Q068-cand-a-v3-revision.md) (agent decision under owner delegation) | accepted |
| Q69 | [Gate 1 run 3 disposition (cand-a v3)](Q069-gate1-run3-disposition.md) (agent decision under owner delegation) | accepted |
| Q70 | [cand-a version 4: revision decisions](Q070-cand-a-v4-revision.md) (agent decision under owner delegation) | accepted |
| Q71 | [Gate 1 run 4 disposition (cand-a v4)](Q071-gate1-run4-disposition.md) (agent decision under owner delegation) | accepted |
| Q72 | [cand-a version 5: revision decisions](Q072-cand-a-v5-revision.md) (agent decision under owner delegation) | accepted |
| Q73 | [Gate 1 run 5 disposition (cand-a v5)](Q073-gate1-run5-disposition.md) (agent decision under owner delegation) | accepted |
| Q74 | [Pause candidate revisions; proceed with R8 follow-ups](Q074-pause-candidates-r8-followups.md) (agent decision under owner delegation) | accepted |
| Q75 | [Coupler-engagement solver-settings sensitivity study](Q075-coupler-solver-settings-sensitivity.md) (agent decision under owner delegation) | accepted |
| Q76 | [Body-body (box-box) contact slice: scope, formulation and validation cases](Q076-body-body-contact-slice.md) (agent decision under owner delegation) | accepted |
| Q77 | [Body-contact BB7 invariance tolerance](Q077-body-contact-bb7-tolerance.md) (agent decision under owner delegation) | accepted |
| Q78 | [Body-contact protocol revision 2: axis-selection hysteresis and the angular snap control](Q078-body-contact-protocol-rev2.md) (agent decision under owner delegation) | accepted |
| Q79 | [Body-contact criteria v2 (BB6 swap) and the gyroscopic term (BB8)](Q079-body-contact-v2-bb6-swap-bb8-gyroscopic.md) (agent decision under owner delegation) | accepted |
| Q80 | [Body-contact criteria v3: BB6 swap check on the contact midplane](Q080-body-contact-v3-bb6-midplane.md) (agent decision under owner delegation) | accepted |
| Q81 | [Coupler capture boundary vs physics timestep (preregistered study)](Q081-coupler-capture-boundary-timestep.md) (agent decision under owner delegation) | accepted |
| Q82 | [Disposition of the capture-boundary timestep study (Q81)](Q082-capture-boundary-disposition.md) (agent decision under owner delegation) | accepted |
| Q83 | [Coupler concept study v1 (paper, exploratory; selects nothing)](Q083-coupler-concept-study.md) (agent decision under owner delegation) | accepted |
| Q84 | [Stop cand-a coupler revisions; scope decision to the owner](Q084-stop-cand-a-coupler-revisions.md) (agent decision under owner delegation) | accepted |
| Q85 | [Keep the Q12 envelope; start a coupler-first Family B candidate (cand-d)](Q085-keep-envelope-coupler-first-candidate.md) (agent decision under owner delegation) | accepted |
| Q86 | [Gate 1 run 6 disposition (cand-d v1)](Q086-gate1-run6-disposition.md) (agent decision under owner delegation) | accepted |
| Q87 | [cand-d version 2: revision decisions](Q087-cand-d-v2-revision.md) (agent decision under owner delegation) | accepted |
| Q88 | [Gate 1 run 7 disposition (cand-d v2)](Q088-gate1-run7-disposition.md) (agent decision under owner delegation) | accepted |
| Q89 | [cand-d version 3: revision decisions](Q089-cand-d-v3-revision.md) (agent decision under owner delegation) | accepted |
| Q90 | [Gate 1 run 8 disposition (cand-d v3)](Q090-gate1-run8-disposition.md) (agent decision under owner delegation) | accepted |
| Q91 | [cand-d version 4: revision decisions](Q091-cand-d-v4-revision.md) (agent decision under owner delegation) | accepted |
| Q92 | [Gate 1 run 9 disposition (cand-d v4)](Q092-gate1-run9-disposition.md) (agent decision under owner delegation) | accepted |
| Q93 | [cand-d version 5: revision decisions](Q093-cand-d-v5-revision.md) (agent decision under owner delegation) | accepted |
| Q94 | [Gate 1 run 10 disposition (cand-d v5)](Q094-gate1-run10-disposition.md) (agent decision under owner delegation) | accepted |
| Q95 | [Separate closing preload from the release drive in cand-d v6](Q095-cand-d-v6-servo-drive.md) (agent decision under owner delegation) | accepted design direction |
| Q96 | [Size the release drive against moving torque](Q096-cand-d-rate-the-release-drive.md) (agent decision under owner delegation) | accepted design direction |
| Q97 | [Gate 1 run 11 disposition (cand-d v6)](Q097-gate1-run11-disposition.md) (agent decision under owner delegation) | accepted |
| Q98 | [Study disposition: do not freeze the captive-screw jaw layout](Q098-cand-d-internal-screw-study.md) (agent decision under owner delegation) | accepted |
| Q99 | [Separate the six retention coordinates in cand-d v7](Q099-cand-d-six-coordinate-shutter.md) (agent decision under owner delegation) | accepted design direction |
| Q100 | [Gate 1 run 12 disposition (cand-d v7)](Q100-gate1-run12-disposition.md) (agent decision under owner delegation) | accepted |
| Q101 | [Adopt centered coaxial tri-roller coupler with positive deadbolt and actual-mass drive sizing in cand-d v8](Q101-cand-d-v8-coaxial-tri-roller.md) (agent decision under owner delegation) | accepted design direction |
| Q102 | [Gate 1 run 13 disposition (cand-d v8)](Q102-gate1-run13-disposition.md) (agent decision under owner delegation) | accepted |
| Q103 | [Adopt 2-motor desmodromic concentric-dwell 3-dog + 45° open-funnel coupler in cand-d v9](Q103-cand-d-v9-desmodromic-3dog.md) (agent decision under owner delegation) | accepted design direction |
| Q104 | [Gate 1 run 14 disposition (cand-d v9 — G1–G8 pass)](Q104-gate1-run14-disposition.md) (agent decision under owner delegation) | accepted |

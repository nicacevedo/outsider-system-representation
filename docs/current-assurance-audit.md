# Current-source scientific assurance audit

**Date: December 13, 2026.** Read [Critical review](critical-review.md) and [Follow-up audit](critical-review-followup.md) for the earlier P1–P30 proof-scope ledger, original certificate counterexamples, repairs and independent experimental results. This note distinguishes the current repository snapshot, new source inspection and new execution from historical validation. It is not a complete clean-checkout regression, mechanical proof verification, full-text bibliography audit or empirical validation.

## 1. Snapshot and audit boundaries

Starting inventory: 55 files, 29 Markdown documents and 26 Python files (25 tests and one runner). All 29 Markdown files were retrieved through the authenticated GitHub connector and scanned for relative local Markdown/Python file links; no missing file targets were found. This does not verify anchors, every external URL or every historical numerical statement. The canonical formulation and statements of P1–P30 were inspected against the existing critical-review ledger, with targeted proof/implementation inspection of the prospective polyhedral construction and the current measurement, frontier and profile algorithms. Historical audits document four important soundness bugs in older certificate/profile code; the current patched source and regression identities were confirmed. Full historical tests were not rerun in this pass.

A direct git remote connection failed DNS resolution; an attempted archive retrieval was unavailable. Local files from earlier execution sessions were not present. Do not infer a full checkout or complete new regression from the prior audit's execution history.

## 2. Newly reproduced frontier input-domain defects

The original factored reference blob 638e7c566e93d54b2cd73b664821a6af101557eb accepts several ill-formed arguments to scan without rejecting them. For the one-module library (((1,3),(2,4)),), capacity 1:

| Request | Old output | Correct treatment |
| --- | --- | --- |
| Factor on nonexistent variable index 1, empty allowed support; count | 2 | Reject invalid scope |
| Pin nonexistent index 1 to 0; count | 2 | Reject invalid pin |
| Separation kind 'regrett' | (0,(0,),(0,),1) | Reject unknown query |
| Pin variable 0 to both 0 and 1 | 1 (last value wins) | Reject contradictory/duplicate pin specification |

The first two cases silently ignore an input; the third returns an apparently valid numerical result for an undefined query. The fourth treats contradictory pinned specifications as an arbitrary overwrite. These are input-domain defects outside the intended P26 mathematical class, not counterexamples to the restricted frontier proof or evidence that previous well-formed experiments were numerically incorrect.

Corrected [verify-factored-refinement.py](verify-factored-refinement.py) to validate nonempty integer local libraries, strictly positive resource requirements, nonnegative integer capacities, integer objectives, supported separation kinds, binary candidate actions, valid sorted unique scopes and factor supports, and in-domain nonduplicate binary pins. Factor collections are materialized once before validation and repeated use so a single-use factor iterator cannot silently disappear. Inconsistent valid-domain factor relations still produce count zero or no extremum, rather than an apparently successful certificate. Disabled assertions are explicitly rejected.

The committed full source blob is 011ca8ace9f7ddaa7d8e37e0e2df424fa5c97676. The isolated old and revised holds/scan function sections (including a short standard import header) were transcribed locally; the old 2,638-byte section's FNV-1a-64 fingerprint b407c80ddea97762 and patched 4,374-byte section's fingerprint c3b4aa4e7e2bb1ac match the sections extracted from the connector source. The full modified module was **not** executed locally; the extracted functions were. FNV is an accidental-transcription check, not cryptographic verification.

[verify-frontier-domain.py](verify-frontier-domain.py), exact local/remote Git blob 0b744a878b523a98cdfe901886e602af24852730, independently enumerates all physical assignments and comparator actions on 256 seeded finite cases (one to five modules; signed rewards; positive integer resources; capacity including zero; overlapping scopes; count supports; pins; empty relations). Against the extracted patched functions:

- 3,328 count and separation comparisons passed (one count and six separation types at two objectives per case, checking absence of extrema for empty relations).
- Maximizing/minimizing witness membership and value were checked; regret comparator feasibility and objective were checked.
- Eleven malformed-domain examples were rejected; a factor iterator and valid empty relations were checked.
- Python -O rejection was checked in a subprocess.

The new committed test imports the full module when run in a checkout. The full entry point, all dependent programs and integrated runner still need a fresh clean execution after the change. Earlier timing results refer to their historical implementation and environment; guard overhead is not measured here. These guards are not a hardened arbitrary-input parser; all other interfaces (including public producer and profile/measurement collection handling) still deserve systematic boundary testing.

## 3. Mathematical and scientific interpretation

The existing [P1–P30 ledger](critical-review.md) remains the detailed restricted-theorem assessment. The latest corrections reinforce three principles:

1. Distinguish a theorem's assumptions from an implementation enforcing those assumptions. A correct proof does not make a Python index or a malformed scope meaningful.
2. Distinguish an upper-certified sufficient representation from a complete description of all physical behaviors. In this finite outer-selection class, preserving an optimum at a fixed query proves at least one original optimal executable action survives, not equality of optimizer sets, actionwise robust loss or future-learning capability. Preserving scalar intervals does not preserve their joint target relation. Claim only the tested contract.
3. Distinguish the scientific problem's lifecycle resource objective from the actual finite predicate-selection cost. The latter is exactly optimized only within the declared menu and costs, often after computing exact original floors and response intervals. Count all information acquisition, reference evaluation, predicate derivation, solver and checker work, decoder, maintenance and repeated use. Include the exact factored solver and a certified cached-answer baseline for a fixed workload. The earlier audit found 95 vs 424 peak scalar regret states for the original and count-only outer relation at N=32, despite the outer relation's lower illustrative predicate cost. Its ordering sweep at N=20 found 59 vs 16,374 for adjacent versus crossing pair orders; count-only needed 175. These historical results refute the inference from fewer retained predicates or lower frontier width to smaller computational burden in every implementation.

No new counterexample to the inspected restricted mathematical claims was established under their full stated domains. This is not universal proof verification. The compact graph assumption in P12, convex/fixed-coefficient/polyhedral assumptions of P13, continuation state sufficiency of P14–18, shared mechanism/product-support and integer resource assumptions of P21–28, fixed answer domain of P25, checked domain/witness semantics of P29, and integer/positive-resource rounding assumptions of P30 are indispensable. The canonical definition permits much richer physical, economic, stochastic and dynamic systems than any implemented solver.

## 4. Literature and external modeling credibility

Selected references were rechecked against primary or institutional records in this pass: Nickerson & Boyd's modeling value (10.1287/opre.28.1.139); Besbes, Phillips & Zeevi (10.1287/msom.1090.0264); Walter & Piet-Lahanier (10.1016/0378-4754(90)90002-Z); Masten & Poirier (10.3982/ECTA17969); implicit hitting sets (10.1137/1.9781611973082.48); data informativity (2020 and tutorial arXiv:2302.10488); Vayanos, Georghiou & Yu (10.1287/mnsc.2021.00160; online 2025, Management Science 72(2), 1509–1528, February 2026); Paradiso et al. (10.1287/ijoc.2023.0290); Goerigk & Khosravi (2023, EJOR 310(2), 529–551); Fairbrother, Goerigk & Khosravi (arXiv:2410.08863); Becker, Halffmann & Schöbel (arXiv:2612.05257, December 3, 2026 preprint). These selected source records are consistent with the cited works; not all historical bibliographic metadata and annotations were checked.

The accessible [Fairbrother et al. full text](https://arxiv.org/html/2410.08863v1) explicitly treats discrete objective-only uncertainty; its definitions of scenario reduction and approximation and sufficiency criteria are close antecedents. [Becker et al. abstract](https://arxiv.org/abs/2612.05257) explicitly states affine-uncertainty transformations preserving optimal value and optimizer sets, including relative regret. These works weaken any broad claim of originality for exact or decision-dependent uncertainty reduction. The current project's proposed differentiators are uncertain common physical feasibility, joint evidence dependence, paired physical/economic targets and explicit certification/representation resources; these are a research hypothesis about integration, not a demonstrated novelty theorem.

Add verification/validation/uncertainty-quantification practice as a major missing organizing reference: [NASA-STD-7009B, Standard for Models and Simulations](https://standards.nasa.gov/standard/NASA/NASA-STD-7009) and [ASME VVUQ](https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty). Their distinction between model/software credibility, intended-use validation and uncertainty quantification is directly relevant. The project has substantial mathematical and code verification, but no independent calibration/testbed evidence establishing real-world predictive adequacy. These references are suggested credibility frameworks, not an assertion of compliance with either standard.

## 5. Current program identity and verification record

The runner now registers 26 test programs. This is an inventory, not a claim that all 26 currently pass. Current source identities at the end of the code changes:

| verify-all.py | e6394b52e65fe372dbdb3e98cb977341833a65dc | Updated runner; not run as a whole |
| verify-audit.py | b03d69e11e5b6cd1e3d73bdc33f13ed925414f1f | Historical audit/verification record; not rerun this pass |
| verify-certificate-adversarial.py | f468494bea586be6c38fa32d4c3ec73d25a1cd40 | Historical audit/verification record; not rerun this pass |
| verify-certificate-crosscheck.py | 97ab4695779d46f56136121b3776938f27a04ff4 | Historical audit/verification record; not rerun this pass |
| verify-closure.py | 15ad490eea80f09bf903552cc2aa24f2e1033d56 | Historical audit/verification record; not rerun this pass |
| verify-constructive.py | f46544dd6176a4c96c9ea894d39d65506e2b3e63 | Historical audit/verification record; not rerun this pass |
| verify-coupled.py | d94169d3bf49971189ffaf6469d79371d340d045 | Historical audit/verification record; not rerun this pass |
| verify-dynamic.py | 5af85d82cc3b2efaebbb1cb005b63619f0e76bc0 | Historical audit/verification record; not rerun this pass |
| verify-evidence-sweep.py | 530439447da986d5d44c1f6d353f637fd467ba95 | Historical audit/verification record; not rerun this pass |
| verify-exchange.py | 55d55269d35440f6ced14fe387c45e11981e2b57 | Historical audit/verification record; not rerun this pass |
| verify-factored-refinement.py | 011ca8ace9f7ddaa7d8e37e0e2df424fa5c97676 | Patched; extracted holds/scan tested, full entry point pending |
| verify-frontier-domain.py | 0b744a878b523a98cdfe901886e602af24852730 | Fresh extracted-oracle test; test script blob matched |
| verify-independent-sensor-audit.py | d556edf4979690075085e7b15362f26948b25b0b | Historical audit/verification record; not rerun this pass |
| verify-interface-cost-audit.py | 2c08f09fa0531ee076294a36a8f0bba8d72565ea | Historical audit/verification record; not rerun this pass |
| verify-interface-sweep.py | 150225a2e0e94fbff134511cf2a8d81f380955b1 | Historical audit/verification record; not rerun this pass |
| verify-joint.py | 1e1e2a0502090ecac0c76c8deb567df98cd74c04 | Historical audit/verification record; not rerun this pass |
| verify-measurement-certificates.py | 7cc03b131e503b2e197ce1f6b2c97bd5e65de56f | Historical audit/verification record; not rerun this pass |
| verify-mip-sweep.py | 8ea3576b606c33f2c06891689e340e5c7a72c9ef | Historical audit/verification record; not rerun this pass |
| verify-network.py | d3588a6955e410c46a198e5cff09f51a611de490 | Historical audit/verification record; not rerun this pass |
| verify-order-audit.py | 0e01ffbf11c43e755dd5dfc2f14129b3d6d74c0c | Historical audit/verification record; not rerun this pass |
| verify-profile-audit.py | 3bbd05864ce8ed72ef70642cc653ca0e5156e8de | Historical audit/verification record; not rerun this pass |
| verify-profile-envelopes.py | 1ba43a74c6995b4a1c6cb9367e7ddf97722129af | Historical audit/verification record; not rerun this pass |
| verify-prospective.py | 09de6f8be8a90fa4d21dfdd1db3339bda4dbc2ad | Historical audit/verification record; not rerun this pass |
| verify-refinement.py | 494ba6e41fcf90eea5200fffbfe2aa67d0afe995 | Historical audit/verification record; not rerun this pass |
| verify-sequential.py | 0dd977a660e30747ec4636df5d6104115b4ac483 | Historical audit/verification record; not rerun this pass |
| verify-sweep.py | 43ced3036b15f99564c1d406242f7e5222e71257 | Historical audit/verification record; not rerun this pass |
| verify-task-refinement.py | 6d4e1987bcfa3a49f2281ab10234e5d0867bd4d9 | Historical audit/verification record; not rerun this pass |

## 6. Acceptance decision and obligations

Retain the conditional mathematical framework and restricted derivations. Retain valid synthetic results as verification evidence, not physical or economic measurement evidence. Downgrade broad claims of 'minimum representation', 'scientifically exact', 'validated', 'scalable', and 'independent certification' unless the scope (menu cost, typed contract, assumed maintained class, tested workloads, independent recomputation) is explicit.

Priority order: (i) clean-checkout execution of every registered script, including dependent modules after the frontier patch, captured logs and reproducible environment/source manifest; (ii) uniform validated API/schema, input-bound certificate records and formal proof logging or independent proof checking; (iii) independent real measurement, calibration, withheld physical/intervention data and falsification/abstention semantics; (iv) workload-based lifecycle cost comparisons with exact factored/ordered and certified cached-answer baselines, symmetry-aware MILP, specialized robust resource allocation and scenario reduction; (v) one sharply delimited scientific contribution compared theorem-by-theorem to the closest literature. No universal correctness, empirical validity, deployed safety, or publication priority is established. This audit should be used with the two preceding reviews rather than interpreting the latest tests as universal certification.

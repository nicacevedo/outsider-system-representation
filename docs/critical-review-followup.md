# Follow-up critical audit: current certificate sources and resource interpretation

**December 13, 2026.** Read [critical review](critical-review.md) for the full P1–P30 ledger and original two checker defects. This follow-up started with 51 repository files (28 Markdown, 23 Python including the runner). It does not claim external peer review, empirical coverage, full proof verification or a fresh execution of every historical program. Git clone still failed DNS resolution; seven complete local Python source copies were matched against Git blob hashes and executed.

## 1. Additional implementation defects: P30 input domains

The mathematical envelope theorem requires positive integer resources, integer rewards and a positive integer rounding grid. Old source blob 5588283e2d2173eefceac9530bbdd37bbaf66527 did not enforce these domains. With q=0, B=0 and no evidence factors, these two out-of-domain calls returned false brackets without asserting:

| Local library, grid | True gain extrema | Old min bracket / max bracket |
| --- | --- | --- |
| One module: ((1,0),(1,1)), h=1.5 | 0,1 | [0,0] / [0,0.5] |
| Two modules: ((2,7),(1,4)), ((1,1),(0,2)), h=3 | 0,4 | [1,1] / [4,5] |

Pairs are (resource,reward). Fractional grid invalidates the h-1 rounding remainder bound; zero-resource action invalidates the bound on action count by consumed capacity. Checking a single representative cannot catch an invalid bound for other group members. These are actual implementation domain failures, not counterexamples to P30 within its stated assumptions or evidence that historical valid-domain results were wrong.

Patched [verify-profile-envelopes.py](verify-profile-envelopes.py) enforces integer library/capacity/objective/grid domains, positive resources, sorted valid factor scopes, binary and count supports, explicit rejection of inconsistent count or complete relations, and enabled assertions. It remains a research function on structured inputs, not a hardened parser.

[verify-profile-audit.py](verify-profile-audit.py) isolates the actual update/envelopes functions by AST from the full hash-matched source and compares against independent exhaustive world/action enumeration. There are 256 seeded cases (1–5 modules, resources 1–4, signed rewards, including zero capacity, unconstrained and noninterval-count/overlapping-factor variants), two objectives and five grid steps. All 2,560 endpoint-bracket, uniform width and unit-grid exactness checks passed. Both false-bracket inputs and seven other invalid/inconsistent inputs were rejected; the Python -O guard passed. The complete original profile entry point, with the patch, also passed its 144 historical bracket comparisons and 24 scale/grid cases. No continuous or zero-resource extension is implied.

## 2. Complete patched measurement-certificate regression

The current full producer/checker and factored solver were transcribed from the connector sources, then checked against exact Git SHA-1 blob identities. All seven original measurement certificates, four tamper tests, thirty raw sensor checks and omitted-bias stress passed with the patched checker; the committed adversarial entry point also passed against it. This closes the checker-section-only execution limitation of Section 2 in the previous review, not the entire historical regression gap.

[verify-certificate-crosscheck.py](verify-certificate-crosscheck.py) independently enumerates raw sensor equations, physical worlds, binary actions, oracle values and the complete finite predicate menu. It invokes the actual producer and independent checker and verifies their regret floors, three target intervals and minimum declared selection costs. All 96 seeded cases match. Cases vary 2–5 modules, positive integer resources 1–4, signed rewards, capacity including zero, up to four possibly overlapping sensor rows with signed coefficients, bounded residuals and shared bias in {-1,0,1}, and varied positive integer costs. Fifteen cases select the implicit exact fallback; 45 have zero minimum cost; 46 have at least one physical assignment admitted by multiple latent bias values. These are exact finite checks, not an arbitrary-input soundness or empirical coverage proof.

## 3. Ordering is an independent computational design variable

[verify-order-audit.py](verify-order-audit.py) independently tests the same symmetric complementary-pair relation under two processing orders, with the same all-operating candidate, capacity 3N/2, reward 4 and q=0,1. In the good order each pair is adjacent; in the bad order first members precede all mates. The count-only outer class is unchanged by relabeling. All regrets are zero.

| N | Original adjacent width / peak entries | Original crossing width / peak entries | Count-only outer width / peak entries |
| ---: | ---: | ---: | ---: |
| 4 | 1 / 11 | 2 / 14 | 0 / 11 |
| 8 | 1 / 23 | 4 / 108 | 0 / 34 |
| 12 | 1 / 35 | 6 / 634 | 0 / 69 |
| 16 | 1 / 47 | 8 / 3,320 | 0 / 116 |
| 20 | 1 / 59 | 10 / 16,374 | 0 / 175 |

This reinforces the prior negative comparison at N=32 (95 exact adjacent vs 424 count-only states). The sufficient outer class is more expensive than the good exact ordering but cheaper than the bad one. The theorem's fixed-order frontier bound is consistent with this. A strong baseline must allow exact factorization and reasonable ordering, not just explicit worlds. Frontier width does not include numeric count/budget dimensions; peak entries are not bytes or lifecycle costs.

## 4. Sufficiency is not one guarantee

The fixed-floor outer contract preserves the regret optimum and at least one implementable optimal action, not the entire optimizer set or worst-regret function. If U is contained in V, the optimum values may agree while the outer optimal set strictly shrinks. Example: the original mechanism gives both actions cost zero; one added mechanism gives a cost zero and b cost one. Original optimum set {a,b}, outer optimum set {a}; both minimax regrets zero. Equal scalar intervals can likewise coexist with additional spurious joint target tuples. Separate acceptable-answer existence, equal optimal values with a certified optimum, equal optimizer sets, equal worst loss at every action, equal action-indexed physical/observation behavior, and continuation equivalence. Compare against a cached independently certified task-answer/witness baseline for a fixed workload with construction and verification charged, as well as the exact original factored solver.

The [full text of Fairbrother, Goerigk & Khosravi, 2024](https://arxiv.org/html/2410.08863v1), Sections 2.1–2.3, distinguishes preserving optimum and optimizer set from preserving every action's robust objective under objective-only uncertainty and fixed feasibility. Our contract is weaker in optimizer-set preservation but adds uncertain common physical feasibility and paired scientific responses. [Becker, Halffmann & Schöbel, Dec 3 2026 preprint](https://arxiv.org/abs/2612.05257) describes affine-uncertainty transformations preserving regret optima and optimizer sets in its abstract; full comparison remains open. No novelty claim. Other checked source records: bounded-error parameter bounds (10.1016/0378-4754(90)90002-Z), safe LP bounds (10.1007/s10107-003-0433-3), piecewise affine adjustable policies (10.1007/s10107-023-02053-0), adjustability (10.1007/s10107-023-02049-w), decision-dependent information discovery (10.1287/ijoc.2023.0290), proof logging (10.4230/LIPIcs.CP.2025.21). The entire historical bibliography remains unaudited at theorem level.

## 5. Current execution and remaining acceptance gates

| Full source executed | Git blob SHA-1 | Result |
| --- | --- | --- |
| verify-factored-refinement.py | 638e7c566e93d54b2cd73b664821a6af101557eb | Passed full entry point |
| verify-measurement-certificates.py | 7cc03b131e503b2e197ce1f6b2c97bd5e65de56f | Passed full patched entry point |
| verify-profile-envelopes.py | 1ba43a74c6995b4a1c6cb9367e7ddf97722129af | Passed full patched entry point |
| verify-certificate-adversarial.py | f468494bea586be6c38fa32d4c3ec73d25a1cd40 | Passed current checker |
| verify-profile-audit.py | 3bbd05864ce8ed72ef70642cc653ca0e5156e8de | 2,560 bracket cases, nine rejected inputs, -O guard |
| verify-order-audit.py | 0e01ffbf11c43e755dd5dfc2f14129b3d6d74c0c | Ten exact order comparisons |
| verify-certificate-crosscheck.py | 97ab4695779d46f56136121b3776938f27a04ff4 | 96 complete optimum crosschecks |

Python 3.13.5, standard library. [verify-all.py](verify-all.py) now lists 25 programs (blob 852e5676609232bc811b35043a1ee9dc3ee8dffb); other eighteen were not rerun in this follow-up. Do not equate registered count with a current full regression. The complete checkout and full regression, versioned input-bound certificate schema, arbitrary-domain rejection, formal proof logging, independently calibrated physical observations, held-out interventions, full workload resource comparisons, and originality assessment remain acceptance gates. The 30 numbered mathematical results remain conditional; these tests strengthen particular implementations and expose specific failures, not mechanical verification of all proofs.

**Subsequent current-source audit:** [Current assurance audit](current-assurance-audit.md) adds an independently tested frontier domain correction and current source manifest. The runner now lists 26 verification programs. Its fresh execution in full is still pending; the new test ran against matched extracted oracle functions, not a complete local checkout.

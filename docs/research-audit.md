# Research audit, validation record and dependency-based roadmap

[Canonical theory](canonical-theory.md) · [New constructive extensions](behavior-and-certificates.md) · [Independent verification](verify-audit.py) · [Overview](overview.md)

**Audit date:** 2026-12-12. This is an internal technical review, not external peer review, a systematic bibliographic audit, or empirical validation. The prior documents are retained as development records. Use the canonical theory for current definitions and quantifier order.

## 1. Reproducibility and validation

Both existing verification scripts were retrieved from GitHub, copied locally, checked against their exact Git blob hashes, and executed successfully. Direct git clone was unavailable because the execution environment could not resolve github.com. The hash comparison establishes byte-for-byte equality of the scripts, not a full repository checkout.

| Script | Git blob SHA-1 | Result |
| --- | --- | --- |
| [verify-constructive.py](verify-constructive.py) | f46544dd6176a4c96c9ea894d39d65506e2b3e63 | All assertions passed |
| [verify-coupled.py](verify-coupled.py) | d94169d3bf49971189ffaf6469d79371d340d045 | All assertions passed |
| [verify-audit.py](verify-audit.py) | b03d69e11e5b6cd1e3d73bdc33f13ed925414f1f | Independent implementation; all assertions passed and committed blob matches executed file |

Environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, HiGHS via SciPy. The coupled script requires only Python standard library. Reproduce with:

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python docs/verify-constructive.py
    python docs/verify-coupled.py
    python docs/verify-audit.py

Do not use Python's -O flag, which removes assertions. The original scripts and independently written audit agree on the following main results.

| Existing result | Reproduced result / qualification |
| --- | --- |
| Scalar minimax regret | 84 LP comparisons; action 7/15, regret 14/75 at the specified weight |
| Constant-action objective cell | Action 11/24; regret 143/600 |
| Five experiment grids | 0.19800000, 0.07999982, 0.05333333, 0.05000000, 0.03999984 |
| Exact analytical acquisition thresholds | 0.8 for the decision contract, 1 for the additional physical-response contract; grid is only a check |
| Finite conflict example | Decision-informative cost 1; full-identification cost 3 |
| Coupled benchmark | All 24 experiment/architecture designs; all 12 main regret entries; physical radii and economic-gain radii; redundant aggregate test |
| Joint design costs | 2, 4, 5 for the loose/tight/exact contracts under specified accounting; response-evaluator break-even cost 1 |
| Native economic signal error | 3/5 for balanced and first-only architectures |
| Information timing | Seven worst regrets: 22/5, 18/5, 22/5, 18/5, 6/5, 18/5, 0 |
| Omitted-world stress | 12 infeasible cases out of 120; expanded-class robust regret 33/5; all redesigned actions feasible |
| Correlated cost/RHS McCormick bounds | 1/2, 1/3, 3/10, 5/18, 9/34, 17/66 |
| New independent conflict test | 21,952 deterministic instances: all 7^3 nonempty acceptable-answer assignments and 8^2 binary test patterns, checked exhaustively |
| New uncertain-matrix LP relaxation | Six partition sizes; computed upper envelopes converge toward analytical optimum (3-2 sqrt(2))/2; theoretical gap checked numerically |

Exact fractions establish arithmetic values in finite benchmarks; floating LP and grid tests are diagnostics, not independently verified global numerical certificates. The 21,952 conflict tests cover only the specified finite combinatorial class, not correlated observation errors or infinite query families. The new behavioral quotient is proved in the companion note and illustrated analytically; it is not yet implemented as a general active-region enumeration algorithm. None of the above is real-system validation.

## 2. Audit of the mathematical claims

| Result | Assessment | Necessary qualifications |
| --- | --- | --- |
| General master formulation | Coherent as a design specification, not a solved optimization problem | Maintain a nonempty uncertainty set, explicit query contract, full-evidence evaluator, simultaneous coverage and actual availability |
| Information radius / two-point lower bounds | Valid metric and finite-sample arguments | Target space, permissible answer class and data-law assumptions matter; half-diameter is not generally attainable |
| Hausdorff / support-function / IPM bounds | Valid in stated compactness, convexity or integrability conditions | Convex hull is not physical feasibility; common feasible implementation must be proved; risk measures need own regularity |
| Economic sensitivity bounds | Valid for smooth regular setting and explicit finite changes | Marginal signals are not inferred from small value error alone; dual multipliers not automatically market prices |
| Prop. 1 conflict cover | Valid under finite worlds and product observation sets | Direct prior work: decision region determination / hyperedge cutting; correlated errors require joint observation sets |
| Prop. 2 bounded-error information width | Valid for compact prior, additive box error | Same observation must be possible for both worlds; distinguish fixed-data from prospective radius |
| Prop. 3 vertex reduction | Valid for fixed comparator set within each continuous parameter class | Fails for correlated uncertain cost and feasible sets; existing counterexample retained |
| Prop. 4 objective-cell bound | Valid using a common Lipschitz constant and fixed common action domain | Architecture of one action per cell; dimensionality and measured computational cost remain open |
| Prop. 5 literal-affine quotient | Valid minimum rank among linear encodings of included coefficient maps | Not generally minimum behavioral rank, storage or runtime; must preserve joint projected uncertainty and observation semantics |
| Prop. 6 uncertain-RHS LP | Valid for fixed outcome slopes; joint comparator polytope | Correlated cost and capacity require relaxation/global separation |
| Prop. 7 McCormick upper gap | Valid with exact comparator linear constraints | For uncertain matrices, relaxed comparator may be infeasible; new repair and compactness results distinguish quantitative/qualitative convergence |
| Prop. 8 nonanticipative finite recursion | Valid under finite observable cells, explicit histories and safety | Same mechanism persists; observation history may carry additional latent-state/cost information |
| Inner–outer certificates | Valid under stated common feasibility, error envelopes and comparator repair | Mechanism-specific comparator repair is not common executable lifting |
| Small-gain module bound | Valid conditional on nonnegative matrix, spectral radius <1 and actual error inequalities | No universal propagation constants; coupling and near-instability may defeat assumptions |
| Prop. 9 behavior quotient (new) | Proof supplied for fixed constraint normals, compact nonempty feasible polytopes, full-dimensional convex parameter prior | Minimum rank for feasible behavior; outcome-map extension requires common full-dimensional feasible action domain; nonlinear cases open |
| Prop. 10 uncertain-matrix certificate (new) | Proof supplied using explicit uniform strict feasibility margin; numerical example checked | No general polynomial complexity; floating-point solver certificate is not exact; uniform rate absent without justified margin |

No principal numerical table required correction. That does not establish every theorem for every possible interpretation, and the review is not formal machine-checked proof verification. Important scope revisions: fix the meaning of prospective abstention, make the distinction between false issuance and conditional invalidity explicit, separate coverage failure from the finite error decomposition, distinguish literal from behavioral minimality, and distinguish convergence of a relaxed regret graph from same-mechanism feasibility repair.

## 3. Novelty and literature audit

The following sources were specifically rechecked against proceedings/publisher or institutional records. They are high-priority antecedents, not an exhaustive citation-by-citation check of the repository's broad bibliography.

| Literature | Relevance to the audited theory |
| --- | --- |
| Javdani, Chen, Karbasi, Krause, Bagnell & Srinivasa (2014), [Near Optimal Bayesian Active Learning for Decision Making](https://proceedings.mlr.press/v33/javdani14.html) | **Closest direct predecessor of conflict cover.** Decision region for answer z is {s:z acceptable in s}; informativity iff compatible worlds fit in one such region. Hyperedge cutting already formalizes overlapping regions and active information acquisition. Our exact finite bounded-error cover is a restricted specialization, not a claim of conceptual novelty. |
| van Waarde et al. (2020, 2023), [Data Informativity](https://doi.org/10.1109/TAC.2020.2966717), [tutorial](https://doi.org/10.1109/MCS.2023.3310305) | Common control/analysis tasks with partially identified systems. Compare any proposed necessary/sufficient evidence criterion against these results. |
| den Boer & Sierag (2021), [Decision-based model selection](https://doi.org/10.1016/j.ejor.2020.08.025); Besbes, Phillips & Zeevi (2010 issue), [Testing the Validity of a Demand Model](https://doi.org/10.1287/msom.1090.0264) | Decision adequacy rather than statistical fit, but our scientific query family extends beyond one decision loss. |
| Masten & Poirier (2020, 2021), [breakdown frontiers](https://doi.org/10.3982/QE1288), [falsification adaptive sets](https://doi.org/10.3982/ECTA17969) | Assumption sensitivity and minimally nonfalsified classes; not guaranteed real-system coverage. |
| Andrews & Kwon (2024 issue), [misspecified moment inequalities](https://doi.org/10.1093/restud/rdad033); [correction](https://doi.org/10.1093/restud/rdad056) | Spurious precision and low power against misspecification. |
| Bonhomme & Weidner (2022), [Minimizing sensitivity to model misspecification](https://doi.org/10.3982/QE1930) | Local minimax robustness around reference models. |
| Cerreia-Vioglio, Hansen, Maccheroni & Marinacci (2026 issue, online June 17, 2025), [Making Decisions Under Model Misspecification](https://doi.org/10.1093/restud/rdaf046) | Distinguishes ambiguity among structured models from uncertainty due to their approximate nature. |
| Royset (2020), [Stability and Error Analysis for Optimization and Generalized Equations](https://doi.org/10.1137/19M1251424); Qian et al. (2017), [Certified Trust Region Reduced Basis](https://doi.org/10.1137/16M1081981) | Stability and quantitative model-relative optimization certificates. |
| Hoffman (1952), [On Approximate Solutions of Systems of Linear Inequalities](https://doi.org/10.6028/jres.049.024); [Computable Error Bounds for Convex Inequality Systems](https://doi.org/10.1137/S1052623495284832) | Error bounds and Slater-type regularity are established; the new repair lemma is elementary, and the proposed contribution is integration with coupled uncertain-system regret. |
| [On Polyhedral Projection and Parametric Programming](https://doi.org/10.1007/s10957-008-9384-4); [projection and vector LP](https://doi.org/10.1007/s00186-016-0554-0) | Direct computational foundations for support-function and behavior-preserving compression. |
| Blackwell (1953), [Equivalent Comparisons of Experiments](https://doi.org/10.1214/aoms/1177729032); Le Cam deficiency; [modern channel-ordering review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11764511/) | Compare information structures across bounded loss families. Approximate statistical equivalence does not imply deterministic hard feasibility; use as foundation for future stochastic compression. |

Do not infer novelty from the breadth of the canonical formulation. Existing detailed bibliographies remain selective reading lists; several recent entries are preprints or abstract-level assessments, and all unverified metadata and theorem claims must be checked before publication.

## 4. Research dependency graph

The project should have one canonical problem, a sequence of increasingly demanding constructive classes, and an auditable set of validation obligations. The following graph is a logical dependency map, not a claim that every node must be solved before any experiment can be run.

    System semantics + query contract + cost/workload
       |
       +--> Evidence and uncertainty (coverage, falsification, assumptions)
       |       |
       |       +--> Identified response sets / common-answer conflicts
       |       |       |
       |       |       +--> Information-limited floors and acquisition
       |       |
       |       +--> Joint structural family / observation and policy interface
       |               |
       |               +--> Exact behavior-preserving quotient
       |               +--> Approximate structural and compositional bounds
       |                               |
       +--> Common feasibility / oracle benchmarks
                       |
                       +--> Robust regret and economic/counterfactual response
                                       |
                                       +--> Verified upper/lower certificates
                                                       |
                    Resource and availability requirements
                                       |
                            Joint design / Pareto frontier
                                       |
               Independent evidence, stress tests and empirical assessment

Critical cross-links: an experiment must preserve future observation semantics; the quotient must preserve physical opportunities and joint intervention dependence; common decisions must respect timing; economic signals require value/response stability, not just fit; certificate cost belongs in the resource objective; independent evidence may falsify the maintained class and restart the process.

## 5. Highest-value research gates

The following sequence is ranked by logical dependency, tractability and potential value, not presumed publication novelty.

| Gate | Concrete research question | Deliverable / stopping test |
| --- | --- | --- |
| G0: canonical specification and regression | Are claims, loss definitions, evidence scopes, benchmark results and code consistent? | Current canonical document, audit log, exact regression values and independent checks. Keep existing examples as regression tests. |
| G1: noisy joint evidence | Can heterogeneous constraints and observations support the whole required query family with defensible error assumptions? | A bounded-error polyhedral or finite-union evidence generator with correlated/shared measurement errors, nonemptiness/falsification tests, assumption frontiers, and independent withheld-world evaluation. Do not choose discrepancy radii to favor the selected model. |
| G2: behavioral quotient | Which uncertain mechanisms can be eliminated without changing physical capabilities, economic responses and future observation maps? | Implement Proposition 9 by active-region LP/dual enumeration; compare with literal-coefficient rank and projection cost. Include redundant and switching constraints, intervention-expanded rank, and degenerate action domains. |
| G3: certified robust decisions | Can exact or computably tight regret bounds be obtained with uncertain coupling matrices? | Implement Proposition 10 in a generic partitioned relaxation and separation solver, with independent primal/dual or interval checks, actual solver gaps, compactness-only degeneracy tests, and comparison to exact small global references. |
| G4: dynamic representation | Which history compression preserves implementable actions and information value? | Exact finite multistage baseline with noisy action-dependent observations and a persistent unknown mechanism; compare compressed policies and belief/consistent-set representations. Test information timing and shared uncertainty. |
| G5: economic/causal response | When does an approximation preserve quantities, values, scarcity, finite interventions and regime changes? | Separate native prediction, oracle responses and implemented-policy consequences; active-region and interval bounds; explicit policy vs valuation interventions; conditional sensitivity or set-valued results at nondifferentiability. |
| G6: compositional fidelity | Can local module approximations imply global feasibility, regret and response bounds? | Derive interface residual and propagation constants for a chosen network class; compare to direct full-system verification. Test near degeneracy and changes of active constraints. |
| G7: joint resource design | Does integrated evidence/representation selection beat strong baselines on actual resources? | Optimize with measured construction, storage, query and certification costs. Compare full robust solver, fixed structural model, decision-focused method, goal-oriented reduction and acquisition-only baseline. Report Pareto frontier and uncertainty. |
| G8: empirical credibility | Are the conditional assumptions defensible in a real system? | Independent physical measurements and held-out interventions, measured resource costs, documented calibration/discrepancy, and credible risk/availability guarantees. |

G1–G3 are the immediate priorities, with G5 query semantics built in from the start. G4 and G6 require independent arguments beyond the existing static and small-gain examples. G7–G8 are indispensable for a practical contribution. The strongest potential thesis is an exact or quantitatively certified characterization of **behavior-preserving representation and evidence requirements for a declared family of constrained physical–economic capabilities**, not a generic new name for robust model selection.

## 6. Proposed next reference system and experimental protocol

Use a small network of continuously operated devices with uncertain shared conversion and coupling coefficients, rather than another purely deterministic finite toy. Let $\theta$ be fixed across an experiment, with a finite set of structural alternatives and bounded parameters. Known hard balances belong in an affine hard action domain. Define uncertain inequalities with affine-in-$\theta$ matrices, and physically interpretable outcome features. Use normalized linear objective weights initially; add a finite family of capacity and mechanism interventions with explicitly shared uncertain parameters.

Construct observations $y_e=H_e\theta+\nu_e$ where the error vector belongs to a specified joint polytope (including shared bias and instrument-specific errors). Evaluate all feasible observation cells/regions where exact; otherwise use verified upper and lower bounds. Include a deliberately omitted mechanism and a separate falsification test. Do not label a synthetic stress family an empirically justified uncertainty set.

Compare full feasible behavior, literal affine quotient, behavior-preserving quotient, one aggregated decoder, and a direct robust optimizer. Where uniform strict feasibility holds, use the explicit repair bound; include a changing-rank case where no uniform bound holds. The benchmark should report: identified response widths, common regret floor, architecture loss, numerical shortfall, certificate gap, native and package-level response errors, abstention, and actual resource costs. Keep the evaluator independent and count its role/cost when it delivers an answer.

A successful next stage should provide at least one genuinely nontrivial new characterization or algorithmic advantage over the closest existing methods and a reproducible comparison. It must not promise arbitrary-system identification, general nonlinear certification, or real-world validity without evidence.

## 7. Remaining gaps

The project still lacks a real-system uncertainty construction, validated observation error laws, full dynamic/causal identification, a general implementation of the behavioral quotient or partitioned robust solver, compositional guarantees derived for realistic coupled equipment, measured lifecycle cost, independent external validation and a systematic novelty assessment. These are research obligations, not omissions that can be removed by restating the master problem. The audit closes several formalization and reproducibility gaps while preserving these explicit limitations.

## 8. Subsequent validation extension (December 12)

[Constructive theory V](joint-evidence-and-certification.md) records additional executed tests. [verify-joint.py](verify-joint.py) (blob 1e1e2a0502090ecac0c76c8deb567df98cd74c04) checks exact evidence vertices, behavioral ranks, 144 partitioned LP dual proposals yielding nine rational regret brackets, and paired optimized response intervals. [verify-exchange.py](verify-exchange.py) (blob 55d55269d35440f6ced14fe387c45e11981e2b57) checks 66 exact sampled oracle calculations and 96 LP dual proposals, with an exact outer regret optimum 3741/7480. These are small synthetic examples, not empirical tests. The earlier audit remains a record of its original scope. G2/G3 now have executable small-instance references; optimized explicit quotient storage and a generic verified outer solver remain open.

## 9. Prospective design validation extension (December 12)

[Constructive theory VI](prospective-design.md) and [verify-prospective.py](verify-prospective.py) (Git blob 09de6f8be8a90fa4d21dfdd1db3339bda4dbc2ad) add prospective observation-cell verification, exact rational sensor subset evaluation, and the counterexample of equal current physical intervals but different post-calibration responses. The script executed successfully, with 18 distinct realizable refinement vertices in the two-continuous-sensor case, four minimum-cost contracts and independent grid diagnostics. The continuous objective guarantee is analytical; all eight acquisition subsets are covered. No general cell construction, measured lifecycle costs or empirical validation are claimed.

## 10. Sequential design validation extension (December 12)

[Constructive theory VII](sequential-representation.md) records two executed standard-library scripts: [verify-sequential.py](verify-sequential.py), blob 0dd977a660e30747ec4636df5d6104115b4ac483, and [verify-closure.py](verify-closure.py), blob 15ad490eea80f09bf903552cc2aa24f2e1033d56. All assertions passed locally and committed Git blob hashes match. Results include four fixed/adaptive comparisons, five commitment deadlines, 2,380 full-history/quotient DP value comparisons, and extensive/isotone/idempotent closure checks over all 4,095 nonempty subsets for both closures. Finite certified policies are replayed in all 12 true augmented worlds. The model and acquisition costs are synthetic; state counts are not measured computational resources. The two-sided theoretical and empirical gaps in the earlier audit remain open.

## 11. Dynamic approximation validation extension (December 12)

[Constructive theory VIII](dynamic-approximation.md) adds [verify-dynamic.py](verify-dynamic.py), final blob 5af85d82cc3b2efaebbb1cb005b63619f0e76bc0. Locally executed and all assertions passed. Exact oracle cross-checks (648 open-loop schedules per physical initial case), three exact controller optima (6,10,12), outer certificates (6,12,12), genuine-world replay, singleton lower witnesses for the outer-safe architectures, branch counts (8 genuine for each, 8/28/27 outer), and terminal stock/capacity-gain diagnostics. No empirical or scalability claim. These values depend on the declared deterministic architecture, outer-set safety and synthetic dynamics.

## 12. Consolidated regression and theory ledger (December 12)

[Research synthesis](research-synthesis.md) records a fresh execution of every existing benchmark script, followed by the new [verify-refinement.py](verify-refinement.py) (blob 494ba6e41fcf90eea5200fffbfe2aa67d0afe995), and a successful execution of the complete [verify-all.py](verify-all.py) runner (blob 0aeeeb879344b5a294bdda67f660642df8adf4da). All ten completed successfully. The audit compares all local script blobs with remote identities; direct clone remains unavailable due to network resolution. The synthesis records assumptions/limitations of the twenty propositions, exact key conflicts and factorization, information floors, joint terminal contracts and the calibration timing experiment. A broader actual joint restricted-controller search was attempted but exceeded the execution limit; only outer optima and policy replay are asserted for the new key menu. The targeted bibliography recheck is not a comprehensive literature/novelty audit. Use the synthesis as the current validation record; this document retains prior historical runs.

## 13. Compositional network validation extension (December 12)

[Constructive theory IX](compositional-network.md) and [verify-network.py](verify-network.py), blob d3588a6955e410c46a198e5cff09f51a611de490, were added. The locally executed source matches the committed blob. Core exact comparisons, brute-force small oracle/feasibility checks, all 32 sensor designs, paired curve equality and uniform rounding inequalities passed. Optional timing also passed vectorized all-candidate equality for sizes 4,6,8,10; measured medians and serialized payloads are recorded with methodology and scope in the note. The updated [verify-all.py](verify-all.py), blob 3274e990993669af725d10701cfd6622b55004cf, ran successfully with all eleven scripts; all executed blob identities match the previous audit or the new script. The model remains synthetic; no empirical validation or general solver comparison is claimed.

## 14. Sweep consolidation and task-directed refinement

The previous four sweep scripts are consolidated in [network sweep](network-sweep.md), with theorem scopes, sensor/coverage stress tables, exact relation and joint-profile checks, and measured MILP comparison. Their verified source blobs are 43ced3036b15f99564c1d406242f7e5222e71257 (verify-sweep.py), 530439447da986d5d44c1f6d353f637fd467ba95 (verify-evidence-sweep.py), 150225a2e0e94fbff134511cf2a8d81f380955b1 (verify-interface-sweep.py), and 8ea3576b606c33f2c06891689e340e5c7a72c9ef (verify-mip-sweep.py). The new [verify-task-refinement.py](verify-task-refinement.py), final blob 6d4e1987bcfa3a49f2281ab10234e5d0867bd4d9, passed all 114 cost-optimum comparisons against an independent direct contract evaluator, minimal conflict and information-floor checks, and the changing-coherence-domain counterexample. See [task-directed refinement](task-directed-refinement.md) for exact results and limits. [verify-all.py](verify-all.py) now lists sixteen scripts, blob e9937d117a1cc738e6c6acfcdb49953183c91ca7. Its fresh combined run completed the first fourteen and reached the execution limit during the MILP script; the MILP and final revised task-refinement scripts were then run individually and passed. All sixteen have fresh successful executions; a complete one-command pass is not claimed. The fresh N=14 MILP comparison gives 86.767 ms exact exchange and 3,579.897 ms scenario MILP medians. [Refinement literature](refinement-literature.md) is a targeted record/abstract-level audit, not a systematic novelty review. No external physical validation or measured lifecycle advantage.

## 15. Factored construction verification

[Factored refinement](factored-refinement.md) and [verify-factored-refinement.py](verify-factored-refinement.py), final blob 638e7c566e93d54b2cd73b664821a6af101557eb, add exact counting, projected support, overlapping-factor scalar and paired gain separation, nested threshold/conflict selection and binding-capacity tests. The final local execution completed all assertions, with 24 relation stress cases, 48 objective-specific regret/gain comparisons, 30 small exhaustive design comparisons, six binding-capacity cases, and a symmetric scale sweep through 32 devices. The committed source matches the executed blob. [verify-all.py](verify-all.py) now lists seventeen scripts, blob 295f715a2722878f3ef07a0ececb15a1ff820b31. Only the new script was executed in this stage; the previous sixteen-script record remains historical. Timing is descriptive and peak-state counts exclude other working memory. No independent physical validation or comprehensive solver comparison.

## 16. Measurement compilation, certificate replay and profile-envelope verification

[Constructive theory XIII](measurement-certification.md) adds [verify-measurement-certificates.py](verify-measurement-certificates.py), final blob c78c64cb03567c53317559a8a6e226ea0fb2cd04, and [verify-profile-envelopes.py](verify-profile-envelopes.py), blob 5588283e2d2173eefceac9530bbdd37bbaf66527. Both executed successfully and committed blobs match. The first verifies seven end-to-end JSON round-trip certificates, four rejected altered certificates, 30 noisy overlapping raw-equation counts and supports, and shared-bias/omitted-bias analytical stress cases. The second verifies 144 endpoint-bracket comparisons against exact profile extrema plus 24 scale/grid cases; representative feasibility and uniform error inequalities checked. N=16 grid 4 has 1,665 vs 4,496 peak states and true extrema 17,60 enclosed by [14,17] and [59,60]. Timing is descriptive, no independent empirical data, no formal proof kernel, and no measured total memory guarantee. [verify-all.py](verify-all.py) now lists nineteen programs, blob 8cf8e076f6d9bba3f44b0e6afba527b008f4e68d. Only the two new scripts were run in this stage; previous seventeen-script history remains unchanged.

## 17. Critical corrective audit (December 12–13, 2026)

[Critical review](critical-review.md) records two actual false-acceptance counterexamples against the old checker c78c64cb03567c53317559a8a6e226ea0fb2cd04. The repaired checker blob is 7cc03b131e503b2e197ce1f6b2c97bd5e65de56f. Complete old and patched checker sections were locally transcribed and matched by length and FNV-1a-64 fingerprints, and tested; the full current module was not freshly executed. [verify-certificate-adversarial.py](verify-certificate-adversarial.py), blob f468494bea586be6c38fa32d4c3ec73d25a1cd40, passed against the matched patched checker section. Two valid certificates accepted, two false certificates and five malformed vectors rejected; disabled-assertion guard tested. [verify-independent-sensor-audit.py](verify-independent-sensor-audit.py), blob d556edf4979690075085e7b15362f26948b25b0b, freshly executed and hash-verified: exact reproduction of 128 sensor designs, 4,786 cells, coherence penalties and all nine bias stress rows; 504 distinct physical posteriors. [verify-interface-cost-audit.py](verify-interface-cost-audit.py), blob 2c08f09fa0531ee076294a36a8f0bba8d72565ea, freshly executed and hash-verified: 95 vs 424 exact/outer peak scalar regret states at N=32. [verify-all.py](verify-all.py) now lists 22 programs, blob b2c97176408622368e378cd17d0d2362f37d3709. DNS prevented a fresh checkout and the entire post-patch suite was not rerun. Historical test records are retained, not presented as current full validation. No formal proof-kernel or empirical validity claim.

## 18. Current follow-up regression

[Follow-up audit](critical-review-followup.md) records full hash-matched runs of seven programs: current factored-refinement, patched measurement certificates, patched profile envelopes, certificate adversarial, new profile audit, new order audit and new certificate crosscheck. All passed. The new scripts verify 96 complete minimum-cost certificates against explicit enumeration, 2,560 profile brackets and ten order comparisons; two additional out-of-domain false-bracket cases were corrected. Runner blob 852e5676609232bc811b35043a1ee9dc3ee8dffb registers 25 tests. Eighteen other programs were not rerun in this follow-up; no full current regression claim. Exact hashes and scope are in the follow-up table.

## 17. Current-source assurance audit (December 13)

[Current assurance audit](current-assurance-audit.md) records the 55-file starting snapshot and all 29 Markdown documents' local-link inspection (no missing file targets), historical versus fresh validation, and a new frontier-domain correction. Old [verify-factored-refinement.py](verify-factored-refinement.py) silently ignored out-of-range scope/pin indices, accepted an undefined separation kind and overwrote duplicate pins. The patch enforces the declared integer/binary domains and materializes factors before validation/inference (full source blob 011ca8ace9f7ddaa7d8e37e0e2df424fa5c97676). [verify-frontier-domain.py](verify-frontier-domain.py), blob 0b744a878b523a98cdfe901886e602af24852730, passed 3,328 independent count/separation comparisons over 256 cases, 11 invalid input tests, iterator, empty-relation and -O checks, using the matched extracted holds/scan functions. The complete revised frontier module and dependent suite were not run in this pass because checkout was unavailable. The runner now registers 26 tests (blob e6394b52e65fe372dbdb3e98cb977341833a65dc); this is not a fresh suite pass. All previous verification results retain their historical scope.

# Focused research agenda

[Overview](overview.md) · [Formal framework](framework.md) · [Refined foundations](refined-foundations.md) · [Methodology](methodology.md) · [Literature](literature.md)

**Purpose:** narrow the general framework into falsifiable theoretical and computational contributions. Rankings are research judgments, not evidence of novelty. Prioritize work that exposes the outsider's epistemic limitation, rather than treating a detailed simulator as truth.

## 1. Research questions and prioritization

| Priority | Question | Closest existing work | Distinctive target |
| --- | --- | --- | --- |
| A1 | What queries are answerable from available evidence? | Data informativity, partial identification, optimal recovery | Joint physical/economic/optimization query contract with evidence-limited accuracy and common implementability |
| A2 | What representation preserves answers under changing objectives and conditions? | Economic duality, parametric reduction, approximation metrics, value equivalence | Certified directional opportunity approximation plus executable lifting across plausible systems |
| A3 | Which mechanisms must be retained for economic signals and interventions? | Focused information criterion, structural econometrics, causal abstraction, optimization sensitivity | Joint assessment of levels, finite changes, local signals and mechanism changes under imperfect knowledge |
| B1 | How should fidelity be allocated among interconnected modules? | Compositional abstraction, small-gain and goal-oriented reduction | Evidence-dependent error propagation and cost allocation across physical/economic interfaces |
| B2 | What evidence should be acquired next? | Application-oriented identification, experimental design, decision-dependent information discovery | Query-specific information value, distinguishing uncertainty reduction from increased representational complexity |
| B3 | How can the outer problem be solved at scale? | Robust optimization, multifidelity management, adaptive refinement | Computable certificates and query-adaptive models under a consistent backbone |

Start with A1–A2 in a narrow tractable class. Add A3 early enough that the research does not collapse into single-objective model selection. B1–B3 become meaningful when the first query contracts and uncertainty sets are defined. A generic minimax statement, literature synthesis, or adding a learned surrogate to a bilevel problem is not by itself a theoretical contribution.

## 2. First mathematical setting: finite structural library and common decisions

Let the evidence-supported alternatives be $S_1,\ldots,S_N$, and let a finite library of representations be $M_1,\ldots,M_M$. For each query $q$, generate candidates $a_{m,q}$ with executable lifting, and evaluate each in all alternatives using common semantics. For a fixed finite query set define

$$
e_{m,q,k}=\max_{s=1,\ldots,N}\ell_{q,k}(a_{m,q},S_s).
$$

A finite-candidate selector can choose the least-cost $m$ satisfying $e_{m,q,k}\leq\epsilon_{q,k}$ for all required criteria. This is an exact enumeration baseline relative to the enumerated sets, not a guarantee over unmodeled systems or untested queries.

Compare it to a direct robust oracle **over the allowed information and common action space**:

$$
r_{\rm act}(q)=
\inf_{a\in\cap_s X_{S_s}(q)}
\max_s[J_{S_s}(a;q)-v_{S_s}(q)].
$$

For sequential decisions replace intersection of static actions by shared implementable policies. If the feasible intersection is empty, return infeasibility for strict common feasibility, not a nominal action. The oracle shows whether a high-regret representation is poor or the available evidence makes small regret impossible. It also prevents overclaiming a benefit from only optimizing one model's decisions.

A finite library may make (P) straightforward; the scientific work is establishing the library's coverage and exploiting structure to obtain stronger guarantees.

## 3. Exact diagnostic example: an unidentified physical response

Consider a normalized one-period device with decision $a\in[0,1]$. The observer knows the baseline response $y(0)=0$ but does not know the sign of the response to intervention $a$. Two plausible systems have $y_s(a)=sa$, $s\in\{-1,+1\}$. The observation is identical in both; other physical restrictions are assumed compatible with signed deviation $y$ (not a nonnegative production variable).

For query $y(1)$ the identified set is $\{-1,+1\}$ and its bounding interval is $[-1,1]$. Every point estimate has worst absolute error at least 1; zero attains it but is not the response of either system. The direction is unidentified.

For minimization of $f_w(y)=wy$, $w\in[-1,1]$, the oracle values are

$$
v_s(w)=\min(0,ws).
$$

For $w\neq0$, the two systems prefer opposite boundary actions. Regrets of action $a$ are $|w|a$ and $|w|(1-a)$ in some order, hence

$$
r_{\rm act}(w)=|w|/2,\qquad a^\star=1/2.
$$

A cheap constant model $y_m(a)=0$ gets the baseline right but leaves all actions nominally optimal. Its tie-break can attain the robust floor or yield worst regret $|w|$. A detailed nominal model choosing either sign is not uniformly superior. No refinement of those models makes the sign known.

A measurement at $a=1$ with bounded error $|\nu|\leq b<1$ distinguishes the signs if the assumptions hold. An extra measurement at $a=0$ does not. With Gaussian noise, the signs cannot be perfectly identified from a finite sample, and confidence or risk must replace certainty. This example isolates the distinction between observational accuracy, value error, action regret, marginal direction, and value of intervention evidence.

This is a mathematical toy example, not a simulation result or real device model.

## 4. A substantive benchmark: coupled physical–economic system

Use a synthetic system with hidden heterogeneous conversion and flexibility, a small network and multiple periods. Begin with a linear/polyhedral variant for exact or certified evaluation; then introduce discrete modes, nonlinear efficiencies and endogenous responses.

Suggested components:

- Inputs $u_{j,t}$, useful outputs $y_{j,t}$, and conversion maps $y_{j,t}=F_j(u_{j,t},z_{j,t};\theta_j)$.
- Storage or inventory $z_{j,t+1}$ with balance, capacity and loss terms.
- Shared flows, resource bounds, and demand or service requirements.
- Observable signals with controlled noise and an explicit observation mask.
- Physical mechanism alternatives (e.g., constant vs state-dependent efficiency, ramp limits, or hidden temporal coupling).
- Optional market module with an explicitly stated behavioral or clearing rule.

Retain a vector of physical outcomes (resource consumption, useful outputs, unmet demand, emissions, wear, investment, etc.) and value them using a bounded family of weights. Keep a distinction between analyst objectives and actual price-mediated behavior. Define the allowed interventions, including a resource-capacity change and a change in one physical mechanism.

### Experimental design

| Axis | Controlled variation |
| --- | --- |
| Evidence | Number and design of observations/interventions, noise, missing variables |
| Structural knowledge | Alternative mechanisms, known invariants, model discrepancy |
| Representation | Fidelity choices by module, resolution, coupling and uncertainty model |
| Objectives | Held-out directions/weights, nonlinear cost family, risk criteria |
| Conditions | Held-out load, capacity, prices, disruptions and combinations |
| Implementation | Information and recourse actually available to the action rule |

Maintain separate roles for the hidden generator (scoring only), a detailed but imperfect simulator, the plausible system set, and the selectable decision model. Run both coverage-success and intentional coverage-failure settings. Under intentional misspecification, assess whether the methodology detects failure, widens bounds or abstains; do not count unsupported narrow certificates as successes.

### Baselines and measurements

Compare observational fit selection, highest affordable fidelity, single-objective decision-based selection, direct robust optimization, fixed global multifidelity selection and query-adaptive selection. Include an oracle with true structural knowledge only for scoring and lower-bounding attainable cost. Make solver effort and evaluation budgets comparable, reporting training and per-query cost separately.

Metrics: actual cost/regret, robust feasibility, economic signal error (sign and magnitude), finite response error, held-out query performance, coverage and width of uncertainty regions, fraction of certified queries, computation and information cost. For continuous domains, separate empirical worst error from a proven upper bound. Use repeated evidence realizations to quantify uncertainty in comparisons.

Ablate structural ambiguity, intervention testing, marginal response testing, lifting, nonanticipativity, cross-query coherence and adaptive acquisition. An improvement that disappears after stronger baselines or held-out regimes is informative, not something to suppress.

## 5. Tractable theorem and algorithm targets

### T1. Information-limited performance

Derive the radius of information or common-action regret floor for the selected class. When exact evaluation is impossible, derive lower bounds by constructing indistinguishable or nearly indistinguishable structural alternatives. Compare those lower bounds to certified performance of proposed representations. Success is a nontrivial gap characterization, not re-proving generic triangle inequalities.

### T2. Uniform objective and implementation bounds

Develop conditions on directed opportunity-set errors, feasible disaggregation and policy interfaces sufficient for uniform regret over a specified objective class. For polytopes and linear objectives use support functions or directional separation; for nonlinear objectives use suitable Lipschitz or structural bounds. Show when convexification loses physically important modes. Distinguish universal lifting from existence of system-dependent disaggregation.

### T3. Response-preserving structural approximations

Characterize when approximations preserve finite differences or directional derivatives of value and outcome mappings. Begin with regular convex parametric problems and use finite changes or set-valued derivatives at regime boundaries. Relate required accuracy to query tolerances rather than preserving every internal parameter. Market-price equivalence needs economic assumptions in addition to sensitivity theory.

### T4. Compositional fidelity allocation

If module error propagation can be bounded by a nonnegative stable matrix $K$, use the small-gain form in [refined foundations](refined-foundations.md) to allocate local fidelity by cost. Investigate how uncertainty in couplings affects those constants and when feedback or active-set changes defeat a uniform bound. Compare compositional certificates to full-system evaluation and identify conservatism.

### T5. Acquisition and adaptive certification

Choose an experiment or refinement that reduces the worst unresolved query radius or certified regret per unit resource cost. A data-acquisition action changes what is observable; a computational refinement changes the representation but not necessarily the evidence. They must be priced and evaluated separately. Compare greedy designs with optimal small-instance acquisition policies and robust information-discovery formulations. Avoid assuming diminishing returns without proof.

## 6. Decision rule for future research

A direction is worth pursuing if it satisfies at least one of the following with a measurable target: strengthens an identifiable conclusion, makes a previously unimplementable decision implementable, provides a new computable certificate, expands a validated query domain, or reduces lifecycle resource cost without sacrificing required fidelity.

Start with the finite and polyhedral setting; move to nonlinear/hybrid or large-scale systems only after the core distinctions are demonstrated. Avoid promising universal applicability, claiming novelty from generality alone, or adding algorithmic complexity without evidence that it addresses a real limitation.

## 7. Deliverables and status

| Deliverable | Status |
| --- | --- |
| Refined definitions and conditional mathematical deductions | Drafted |
| Curated complementary literature | Initial targeted review |
| Finite diagnostic example | Analytically specified |
| Benchmark equations and reproducible implementation | Proposed; not implemented |
| Application-specific theorem and novelty review | Open |
| Independent real-system validation | Open |

The benchmark, proofs beyond the elementary deductions and empirical experiments remain future research tasks; this document does not assert that they have been completed.

## 8. Third-stage priorities (2026-12-11)

The [gap-driven literature review](gap-driven-literature.md) and [gap-closure theory](gap-closure-theory.md) sharpen the agenda. Before claiming a new representation-selection result, specify the evidence-supported structural class and its assumption-relaxation family. First derive information-limited lower bounds and common implementability, then directional representation error and computable upper certificates. Track both the information–representation–certification frontier and the assumption-breakdown frontier. A finite/polyhedral partially known system class, informed by data-informativity results for structured systems, is the recommended initial setting. Separate structural mechanisms fixed across time from genuinely time-varying disturbances and report the effect of rectangular relaxations. Use a held-out, deliberately misspecified testbed and adaptive-data inference protocols. These are proposed next research targets; no code, general proof or empirical results have been added in this pass.

## 9. Fourth-stage constructive results and next research gates

The [constructive information note](constructive-information.md) gives exact restricted conflict-cover and prospective information-radius characterizations. The [constructive representation note](constructive-representation.md) gives vertex-based regret certificates, an objective-cell compression bound and a minimal linear structural quotient for affine outcome maps. The [worked benchmark](constructive-benchmark.md) solves a toy decision/evidence design problem and includes reproducible numerical cross-checks.

| Priority | Established in restricted setting | Next research gate |
| --- | --- | --- |
| A1 Evidence informativity | Exact finite conflict cover and bounded-error linear target widths | Extend to correlated error laws, unknown observation mechanisms and structured continuous conflicts; compare to decision-region determination and test-cover literature |
| A2 Representation/implementation | Common feasible actions, exact regret LPs, minimal linear mechanism coordinates | Parameter-dependent feasibility, nonanticipative lifting, finite-memory policies and verified uncertainty projection |
| A3 Economic/physical fidelity | Exact paired affine effects, optimized-value active-region enumeration, direction and capacity signals in benchmark | Nonsmooth endogenous economic responses and structural interventions with new unknown mechanisms |
| B1 Compositional fidelity | Existing conditional small-gain bounds | Derive interface-specific constants and joint evidence constraints for coupled devices, compare with full-system certificates |
| B2 Evidence design | Exact finite nonadaptive cover, finite-state adaptive recursion, solved scalar intensity design | Scalable experiment separation, simultaneous response and decision tolerances, sequential coverage and experiment safety |
| B3 Outer selection and certification | Exact cell/library baselines and upper/lower distinctions | Implement coupled multi-device benchmark, measured resource costs and deliberate coverage-failure tests |

These are research gates, not promises of universal results. The exact characterizations and example are substantive mathematical progress but use familiar tools; originality must be tested against existing work on test cover, robust decision-region determination, optimal recovery, parametric optimization and data informativity. The recommended immediate project is a multi-device polyhedral system with partial information and intervention families, so the theory can be compared to strong direct robust and model-reduction baselines. Earlier status tables describe the stage at which they were written.

## 10. Fifth-stage results: coupled-system certificates and information timing

The [coupled-system theory](coupled-system-theory.md) extends the earlier constructive class to uncertain physical right-hand sides. It provides exact common feasibility and regret LPs for fixed slopes, a convergent uniform McCormick certificate for correlated cost/capacity uncertainty, a nonanticipative finite-stage regret recursion, an exact literal-coefficient quotient retaining feasibility and observation maps, and conditional inner–outer regret bounds. The [coupled benchmark](coupled-benchmark.md) and [verification code](verify-coupled.py) evaluate 24 finite experiment/decoder designs and seven timing schedules using exact fractions. They show that accurate outcomes on retained actions do not ensure accurate native optimized economic responses, and that eventual knowledge does not replace timely knowledge.

| Direction | New result or diagnostic | Highest-value unresolved gate |
| --- | --- | --- |
| A1 Evidence and query identification | Independent effects of capacity and effectiveness measurements; joint projected observation/response quotient | Extend to bounded/noisy and correlated evidence, model discrepancy, assumption frontiers |
| A2 Structural representation | Exact feasibility-preserving affine quotient and native scarcity-signal counterexample | Minimal behavior-preserving quotient, beyond literal coefficient preservation; cost of joint projection |
| A3 Implementability | Exact common RHS feasibility, staged nonanticipative benchmark | Continuously uncertain constraint matrices, verified repair/recourse, partial observation |
| A4 Economic/counterfactual fidelity | Paired oracle value changes, exact demonstration of aggregation-induced scarcity error | Endogenous prices and regime-aware marginal and finite effects |
| B1 Compositional fidelity | Conditional inner–outer comparator repair and outcome-error bounds | Compute uniform local and coupling constants for meaningful interconnected models |
| B2 Acquisition | Exact prospective experiment/decoder selection and information timing | Adaptive experiment selection with noisy action-dependent observations and statistical validity |
| B3 Computation/certification | Exact uncertain-RHS LPs and quantitative partitioned LP gap | Implement general separation/relaxation algorithm with independently verified solver bounds, assess scalability |

Do not attribute the capabilities of a full external evaluator to a cheap reduced model. The benchmark explicitly prices that module and demonstrates a break-even threshold. Actual resource costs, general nonlinear extensions, real-system evidence and originality remain unresolved. The next recommended restricted problem is a continuously uncertain coupled system with nontrivial uncertain constraint coefficients, bounded correlated measurements and explicitly priced, observation-respecting recourse. Compare actual native and package-level query errors, and include deliberate structural coverage failures.

The fifth-stage benchmark additionally includes a controlled omitted-world stress test: 12 infeasible world/query combinations for the original decoder in an expanded 15-world class, all feasible after robust redesign at higher regret. This demonstrates conditional coverage failure and a falsification event under ideal direct measurement; it does not validate the expanded class empirically.

## 11. Sixth-stage audit and revised research gates (2026-12-12)

The [canonical theory](canonical-theory.md) is now the consolidated specification. [Research audit](research-audit.md) records verified benchmark results, theorem assumptions, a direct prior-work connection to decision region determination (Javdani et al., 2014), and the prioritized dependency graph G0–G8. [Constructive theory IV](behavior-and-certificates.md) establishes a restricted minimum linear rank for feasible behavior with fixed constraint normals and extends McCormick regret certificates to affine uncertain constraint matrices using a uniform strict-feasibility repair bound. Qualitative compactness convergence is proved separately without that margin. The [independent audit script](verify-audit.py) passes 21,952 finite conflict instances and replicates the previous numerical benchmarks, as well as the new uncertain-matrix example. Both earlier verification scripts were also rerun byte-for-byte and passed.

Immediate priorities: (G1) construct joint bounded-error evidence models with correlated observations and falsification tests; (G2) implement behavioral rather than literal-coefficient reduction and quantify its actual costs; (G3) implement verified general uncertain-matrix regret separation with explicit solver bounds. Preserve economic/physical intervention semantics throughout. Dynamic history compression, compositional interface bounds, measured lifecycle costs and real-system validation remain open. No publication-level originality is asserted.

## 12. Seventh-stage results: joint evidence, behavioral rank and two-sided certificates

[Constructive theory V](joint-evidence-and-certification.md) advances G1–G3 through the following restricted results: Proposition 11 gives a joint-error prospective scalar information radius, correlated observations require subset rather than individual-experiment conflict resolution, exact dual-support/active-region enumeration computes behavioral rank, and Proposition 12 combines a witnessed outer master with rationally verified global regret upper bounds. The integrated continuous benchmark uses a shared measurement bias, redundant and switching constraints, paired optimized capacity effects, and uncertain coupling coefficients. Nine decision brackets were verified (eight exact); a two-mechanism outer minimax example closed the exact gap in three master iterations. The two new scripts were run successfully and their committed blobs matched locally executed content. No large-scale speedup or empirical validation is claimed.

Next priorities: (G1) prospective multi-query evidence design under correlated errors and competing structural families; (G2) explicit posterior affine-hull quotient construction and measured projected-model costs; (G3) generic robust outer master/separation implementation with adaptive partitions, certified infeasibility and degeneracy handling; (G4/G5) nonanticipative noisy observation policies and paired optimized outcomes beyond fixed-normal examples. The main unresolved issue is joint resource optimization using measured costs, not further proliferation of abstract definitions.

## 13. Eighth-stage results: prospective design and continuation compatibility

[Constructive theory VI](prospective-design.md) advances G1–G4 through Proposition 13, an exact finite observation-cell characterization and a constructive piecewise-affine policy for prospective polyhedral query contracts, and Proposition 14, an exact continuation-compatible summary criterion and finite-history partition construction. The [prospective benchmark](verify-prospective.py) verifies eight sensor subsets and four minimum-cost contracts across all realizable observations (and an analytically handled continuous objective interval). Correlated calibration provides complementary rather than generally submodular information value. A current-query sufficient posterior interval can lose the relation needed for future calibration. The implementation is an analytic special case, not a generic cell generator or dynamic compression solver.

Next priorities: automate polytopic observation-domain refinement and boundary handling; integrate witness-exchange certificates for variable slopes/normals with prospective design; implement continuation partition refinement for finite noisy action-dependent experiment histories; quantify actual representation and certification costs rather than assumed acquisition costs. G5 paired response graphs and G6 compositional interfaces remain essential. Preserve the distinction between current-query, decision-only, and future-learning sufficiency.

## 14. Ninth-stage results: adaptive learning and conservative continuation (2026-12-12)

[Constructive theory VII](sequential-representation.md) advances G4 and connects G1–G3: Proposition 15 gives exact finite adaptive acquisition with safety, stopping and observable commitment bookkeeping; backward continuation partition refinement is implemented; Proposition 16 gives conservative outer-state update soundness and distinguishes certified cost from actual policy cost. [verify-sequential.py](verify-sequential.py) evaluates 16 fixed subsets, four contracts and five deadlines; the strict adaptive contract costs 5 versus fixed cost 7, and a two-test commitment deadline raises the adaptive cost to 7 (zero or one test makes it impossible within the menu). The exact continuation quotient has 77 classes versus 595 history nodes; the 70-class current physical signature is insufficient for exact continuation. [verify-closure.py](verify-closure.py) verifies two closures on all 4,095 nonempty world subsets; preserving physical and bias marginals retains a sufficient worst-cost policy but loses some cheap realized paths, while discarding all bias information prevents exact-contract certification. Both scripts ran and their committed blobs match the local files.

The next priority is physical transition dynamics with correlated observations and accrued regret, followed by measured representation cost, two-sided approximation bounds and a generic continuous prospective certification implementation. Do not infer runtime or memory speedup from state counts, or infer exact impossibility from an infinite conservative upper bound. See the new note for the precise research gates and literature connections.

## 15. Tenth-stage results: dynamic physical transitions and the price of approximation

[Constructive theory VIII](dynamic-approximation.md) advances G4–G5 with actual evolving stock, hidden accrued cost and persistent measurement bias. Exact minimax regret is 6; the rectangular outer-safe controller optimum is 10 and its conservative certificate is 12; bias forgetting gives 12. Proposition 17 constructs a genuine-trajectory restricted-controller search and witness lower bounds with a fixed representation and safety rule. Proposition 18 separates reached-summary inflation from artificial branches and supplies conditional directed-excess bounds. [verify-dynamic.py](verify-dynamic.py) verifies these results and paired capacity-response diagnostics with exact arithmetic. This is not a general compressed-policy solver or measured resource advantage.

Immediate next work: selective relation refinement from witnesses and artificial branches, joint terminal scientific-contract synthesis (regret plus physical and paired economic response), conditional observation-sensitive propagation bounds, and measured lifecycle costs. Continuous dynamic uncertainty and empirical validity remain open. Keep controller safety restrictions explicit when interpreting lower bounds.

## 16. Consolidation and relational refinement (2026-12-12)

[Research synthesis](research-synthesis.md) supersedes the cumulative priority lists as the current dependency-based roadmap; the previous stages remain development records. Propositions 19–20 connect information conflicts to exact relation-key selection and persistent observational ambiguity to dynamic query floors. [verify-refinement.py](verify-refinement.py) checks all 16 relation keys, 64 outer-contract cases and four calibration timings. Initial-inventory-only retention is sufficient for the tested regret-6 joint contract but not exact reconstruction; the current-inventory key is exact throughout all reachable histories. Operating observations alone have irreducible terminal stock/gain radii 1/2 and 1; one exact calibration at t=0,1,2,3 enables exact responses at operating regrets 1,1,4,6. This is a synthetic fixed-time comparison, not a general optimal acquisition result.

All ten benchmark scripts passed via [verify-all.py](verify-all.py). The immediate priority is one declared coupled network class with defensible joint evidence, explicit physical/observation interfaces, witness-guided refinement and rigorous common feasibility/optimization bounds, measured complete lifecycle costs, and held-out interventions. Do not add unrelated examples without a concrete theorem, algorithm, coverage, or baseline-comparison purpose. See G0–G8 in the synthesis for stopping criteria. No empirical validity or publication-level originality has been established.

## 17. Eleventh-script network extension (2026-12-12)

[Constructive theory IX](compositional-network.md) advances G6 and G7 while integrating G1–G3 and G5. Propositions 21–22 give exact conditional-product common feasibility, max-plus regret decomposition and a uniform additive local-interface error bound, and deduplicated sets of same-mechanism optimized value curves. The [network reference](verify-network.py) checks all common candidates for N=2,4,6,8 at three weights, 32 prospective acquisition designs at N=4, and all candidates at N=10 in the optional batched comparison. At N=10 the exact factor payload measures 388 vs 81,094 bytes and the batched compositional computation is 29.6 vs 196.1 ms in the tested run; it loses to the vectorized baseline at N=4 and N=6. A deliberately omitted shared regime invalidates 12 of 27 previously common-safe actions. No measured lifecycle, general speed or empirical guarantee is established.

Next priorities: discover conditional separators from defensible joint evidence (not stipulated), extend budget interfaces to multi-resource/continuous and dynamic network couplings with common lifting and independent certificates, reduce the exponential outer action search, and compare against robust knapsack and structural decomposition methods. Keep paired joint physical/economic/observation signatures when required. Continue the G0–G8 roadmap from the synthesis; all eleven regression scripts now pass.

## 18. Aggregate sweep and task-directed construction

[Network sweep](network-sweep.md) documents the four previously committed sweep scripts and Propositions 23–24. [Task-directed refinement](task-directed-refinement.md) gives Proposition 25, an exact conflict-guided minimum-cost predicate-menu construction under fixed answer semantics. The new reference evaluates 38 network cases and three contracts, agrees with exhaustive selection in all 114, and retains strictly enlarged uncertainty sets at the exact information-limited decision values in 32/38 and joint scalar values in 27/38. The 76.5% reduction in outer contract checks does not establish runtime/lifecycle savings. The coherence counterexample shows that changing the target-realizability domain invalidates monotonicity; use a fixed independently certified answer domain or a separate nonmonotone formulation.

Priority: integrate exact/verified factored physical separation with a conflict oracle and an optimized hitting-set master; compare to symmetry-aware scenario MILP, robust knapsack scenario relaxation, core-guided methods and problem-dependent scenario reduction. Measure actual costs including predicate derivation and evaluator. Introduce independent physical evidence and held-out interventions before making a real-world validity claim. [Refinement literature](refinement-literature.md) identifies direct precedents and comparison requirements. The sixteen-script regression is now integrated; all scripts passed fresh individual/combined executions, but the complete single-command run reached the execution limit before its last two scripts, which passed separately.

## 19. Factored conflict construction

[Factored refinement](factored-refinement.md) implements the prior factored-conflict-oracle priority in a restricted binary single-resource class. Exact support projection and frontier separation combine with inner grouped threshold masters and an outer implicit hitting-set master. [verify-factored-refinement.py](verify-factored-refinement.py) passes 30 small selection comparisons, 24 overlapping/nonadjacent-factor tests and six binding-capacity cases; the symmetric 32-device count-only representation is certified without expanding 601,080,390 outer mechanisms. Its zero capacity gains make it an easy scaling case, not a general economic response test; the binding cases address this limitation. The next critical priorities are evidence-supported discovery of candidate scopes, replayable certificates, multi-resource/width-limited elimination and profile compression, comparison to strong scenario-reduction and core-guided baselines, and measured end-to-end resources. Do not infer general tractability, empirical validity or publication priority from the exact examples.

## 20. Measurement-conditioned and replayable construction

[Measurement certification](measurement-certification.md) adds Propositions 28–30, exact finite sensor-equation compilation and evidence-derived supports, independent replay of representation sufficiency and minimum declared cost, and certified approximate paired economic profiles. Seven certificates pass including zero-cost and 32-device cases; 30 noisy overlapping measurement systems match raw-equation enumeration; four deliberately altered certificates are rejected. The profile sweep verifies 144 brackets and demonstrates a state-count/precision tradeoff on binding capacities. Coarse grids can lose a positive-gain certificate even when the true minimum is positive. The two prototypes are not yet integrated into one adaptive approximate certificate solver. Next priorities: independent real sensor calibration and mechanism validation, held-out interventions, explicit abstention/safe fallback; input-bound schema and formal PB/SMT proof logging; adaptive envelope refinement with resolved/unresolved outcomes; multi-resource and continuous interfaces; actual lifecycle comparison. Do not equate the synthetic measurement compiler with learning the true sensor graph or physically validating assumptions.

## 21. Corrective priority after the critical review

[Critical review](critical-review.md) is the current audit and acceptance-gate document. Stop expanding synthetic theory until the certificate checker and full regression are independently secured: two actual false-acceptance defects were found and patched, and the new adversarial cases must remain regressions. The original exact pair-factored class also has fewer scalar regret DP states than the count-only sufficient class (95 vs 424 at N=32), so replace assumed predicate-cost advantage with measured end-to-end comparison including the exact structured baseline. Acquire independently calibrated physical data and held-out interventions; implement input-bound versioned proof records and explicit rejection/abstention. No empirical validity, universal correctness, or publication priority has been established. See the review for required acceptance gates and the limited fresh-test scope.

## 22. Current corrective gates

[Follow-up audit](critical-review-followup.md) strengthens the patched checker validation (96 direct complete optimum comparisons) and profile domain validation (2,560 independent bracket cases), while demonstrating variable-order sensitivity of resource comparisons. Require a clean full 25-program regression, versioned input-bound proof records, independently justified physical measurements, fixed contract and matched strong baselines before broad claims. Explicitly distinguish optimal-value preservation from complete optimizer-set/behavior preservation. Do not prioritize more toy propositions over these gates.

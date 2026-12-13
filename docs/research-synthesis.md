# Research synthesis and consolidated validation

[Overview](overview.md) · [Canonical theory](canonical-theory.md) · [Historical audit](research-audit.md) · [Dynamic approximation](dynamic-approximation.md) · [Full regression](verify-all.py)

**Date: 2026-12-12. Status:** internal mathematical and computational consolidation, not a formal proof-assistant verification, external peer review, or empirical validation. This document is the current research map; the canonical theory remains the specification of the general problem. Historical derivations and benchmark definitions remain in their individual documents. The new results below are restricted theorems and finite reference computations.

## 1. One research problem, not a collection of unrelated techniques

An outsider has heterogeneous imperfect evidence about a physical-economic system: measured inputs and outcomes, observed behavior, engineering constraints, partially known components, economic institutions, mechanistic hypotheses, prior models and expert knowledge. A detailed reference simulator is not automatically truth. The objective is to discover and construct a least-resource scientific procedure that preserves the capabilities warranted by this evidence, across a declared family of conditions, objectives, interventions and future observations.

The canonical tuple (system universe, assumptions, evidence, admissible acquisition, query family, answer spaces, losses/tolerances, architecture class, lifecycle resources, validity and availability requirements) should not be replaced by a new umbrella optimization every time a special case is solved. Instead specialize its system semantics, query contract and computational class.

For deterministic finite-horizon systems write S for a maintained mechanism, augmented hidden state s for physical state, persistent nuisance/observation parameters and any initial conditions or accrued quantities necessary for the queries. A common executable action is a function of the observable history, not S. A joint transition relation T_S(s,a,y,s') specifies actual admissible physical outcomes and observations; for probabilistic systems specify conditional laws and dependence. An intervention must identify which mechanism/institution changes and what is held fixed. Distinguish valuation changes, policy interventions, and retrospective counterfactuals. The latter may require a cross-world coupling not identified by marginal interventional laws.

For history h, maintain the compatible class U(h), with nonemptiness and coverage assumptions. Denote the joint scientific capability by the family of action-indexed behavior/outcome/observation relations of these systems, with paired responses evaluated under the same mechanisms. Individual query answers can be point estimates, bounds, identified sets, implementable policies, or abstentions. Joint coherence is required only when declared and then cannot be replaced by independent marginal midpoints.

An admissible design includes an experiment/action policy, encoder, representation, update interface, decoder, executable lift and certificate/evaluator. Its resources include acquisition, construction, maintenance, storage, inference, optimization, implementation and independent certification, for a stated workload. An evaluator that supplies an answer or decision is part of the design and must be charged; independent evidence must not be narrowed just because a representation discards it.

For a fixed history define the worst typed loss on U(h). For a deterministic prospective design require all realizable histories to be safe and all required answers to satisfy the contract. For a probabilistic design specify separately false issuance probability, availability probability and deployment risk. Use the canonical prospective problem; no probability is implied by a finite uncertainty set or an enumerated world count.

## 2. The four separations that organize the theory

1. **Identifiability versus representation.** Evidence can fail to distinguish consequential mechanisms even with unlimited computing resources. Additional equations cannot fix absent information. Conversely sufficient evidence can be damaged by an encoder, architecture, or approximate update.
2. **Behavior versus coefficient descriptions.** Redundant constraints or unused parameters need not be retained. Preserve action-outcome relations, intervention behavior and observation semantics required by the contract, not automatically the original parameter list.
3. **Scientific response versus optimized decision.** Good nominal or robust decision performance does not ensure accurate physical or economic explanations, marginal signals or paired optimized changes. Conversely exact inference can arrive too late for an irreversible decision.
4. **Achievement versus justification.** Independently assessed actual worst loss, optimal performance of an architecture, and a verified upper certificate can differ. Unknown structural coverage is outside a finite error decomposition unless a defensible discrepancy bridge is supplied.

Let r_info be the infimum over all admissible procedures using the available evidence/information timing, r_arch the best actual loss under a fixed architecture, R(pi) the actual loss of a returned procedure, and U_cert a valid upper bound. With nested admissible classes and identical targets/evaluation class,

    r_info <= r_arch <= R(pi) <= U_cert.

One can insert a resource-constrained infimum only if its class is nested in the architecture class. Finite differences isolate information, architecture (including safety rule), resource, algorithmic and certificate gaps. Infinite values do not admit subtraction. A lower bound for one fixed candidate is not necessarily a lower bound on an optimum. A conservative infinite bound is unresolved, not exact infeasibility. Structural misspecification is a distinct failure of coverage.

## 3. Theorem ledger and dependencies

The numbered propositions have been reread at the level of their statement, proof approach and limiting assumptions, with regression checks where implementations exist. The ledger is not a claim of machine-checked proofs. Standard results/specializations are credited as such.

| Proposition | Established restricted result | Essential domain / remaining boundary |
| --- | --- | --- |
| 1, [information](constructive-information.md) | Exact finite conflict cover | Product observation sets, finite systems; joint coherent contract must be represented in the acceptable sets if required. General correlated observations need joint subset conflicts. |
| 2, same | Prospective scalar linear information radius | Compact prior, bounded box errors; half-width for unrestricted scalar answer, not general vector/coherence radius. |
| 3, [representation](constructive-representation.md) | Vertex reduction for regret | Fixed comparator action sets within continuous parameter class; separate affine parameter and weight dependence. Cannot apply to correlated uncertain feasibility. |
| 4, same | Objective-cell decision approximation | Common feasible domain, Lipschitz bound and actual constant-action decoder. Not efficient in arbitrary dimension. |
| 5, same | Minimum exact linear rank for literal affine maps | Full-dimensional prior (or affine-hull coordinates), included maps only. Does not prove minimal memory, bit size or behavioral dimension. |
| 6, [coupled systems](coupled-system-theory.md) | Exact regret LP with uncertain RHS | Fixed slopes, joint comparator polytope. No arbitrary correlated uncertain-matrix extension. |
| 7, same | Partitioned McCormick regret gap | Exact linear comparator constraints; correlated cost-capacity uncertainty retained. Numerical solver error needs separate verification. |
| 8, same | Finite nonanticipative regret recursion | Explicit observation branches and mechanism persistence, same timing/physics for oracle comparator. |
| 9, [behavior/certificates](behavior-and-certificates.md) | Minimum linear rank preserving feasible behavior | Fixed normals, bounded nonempty feasible polytopes, full-dimensional convex prior; full outcome-map necessity additionally needs common open feasible region. |
| 10, same | Quantitative uncertain-matrix regret certificate and qualitative convergence | Compact affine model, exact common feasibility; quantitative repair needs uniform strict margin; qualitative convergence does not imply same-mechanism repair. |
| 11, [joint evidence](joint-evidence-and-certification.md) | Exact prospective joint-error scalar width | Compact graph, shared observed value, unrestricted scalar answer; LP when graphs polytopic. |
| 12, same | Witnessed lower master and verified global upper certificate | Valid physical witnesses, common feasible candidates and sound global separation. Grid is lower witness generator, not upper certificate. |
| 13, [prospective design](prospective-design.md) | Refined observation-cell vertex criterion and constructive policy | Compact polytopic graphs; fixed slopes/normals per alternative, convex polyhedral answer contract, finite query family. Tolerance must enter monotonically; include every boundary-compatible alternative. No generic continuously varying objective-weight vertex theorem for adaptive actions. |
| 14, same | Exact continuation-compatible partition | Finite histories and declared signatures, experiments, costs, observation labels and successor classes. Support-preserving is not distribution-preserving. |
| 15, [sequential representation](sequential-representation.md) | Exact adaptive acquisition/commitment/stopping DP | Sufficient augmented state and bookkeeping, finite acyclic process, observed additive costs; no compulsory future cost after stopping. Hidden cost needs retained accumulated state or path-wise treatment. |
| 16, same | Conservative closure-update soundness and outer-cost ordering | Extensive isotone closures, nested safety/terminal semantics, monotone transitions. Ordering of outer DP bounds is not a general ordering of actual optimal restricted-controller values. |
| 17, [dynamic approximation](dynamic-approximation.md) | Exact finite synthesis for fixed summary architecture and witness lower bounds | One action per summary across genuine histories; fixed initial summary, updates and safety even when evaluator witnesses narrowed. Not universal lower bound for other safety architectures. |
| 18, same | Reached-summary and artificial-branch certificate split, directed-excess bounds | Fixed controller and actual reachability; Lipschitz losses on the appropriate augmented domain; artificial branches need separate control. |
| 19, below | Exact relation-key selection by coordinate conflict cover | Finite joint relations and fixed coordinate-key architecture, exact reachable sets. Minimum selected coordinate cost is not necessarily lifecycle minimum. |
| 20, below | Persistent indistinguishability lower bound under adaptive safe operation | Pair of mechanisms with invariant relation under every common-safe action and identical observations; target separation must persist. No implication for a richer acquisition menu. |

Dependencies: P1/P2/P11 establish information limitations; P5/P9/P19 determine structural and relational sufficiency; P3/P4/P6/P7/P10/P12 characterize decisions and certifiable computation; P13 makes acquisition prospective; P8/P14/P15/P16 carry information and implementation through time; P17/P18 separate dynamic architecture and certificate losses; P20 ties the evidence limitation to dynamic observability and paired economic queries. The economic target and intervention semantics must be specified *before* using any of these results. Earlier sensitivity, support-function, inner/outer approximation and small-gain bounds remain conditional auxiliary results, not general claims of identification or scalability.

Important scope clarifications: (a) the common robust feasible set need not be the feasible set of any one physical mechanism; (b) a convex hull can preserve linear support values without preserving nonconvex physical opportunities; (c) an exact coefficient or behavioral rank does not imply a cheap projected polytope; (d) a planning multiplier is not automatically an observed market price; (e) value proximity does not imply derivative or argmin proximity without regularity; (f) the same mechanism must be held fixed across paired responses and persistent histories; (g) neither an objective average nor a few favorable evidence histories certify simultaneous prospective sufficiency.

## 4. Proposition 19: exact relation selection via conflicts

This connects the original information-conflict approach to the problem of constructing the representation itself.

Consider a finite joint relation V between a physical/cost tuple p=(p_1,...,p_d) and a latent observation variable b. Let P=proj_p V and B=proj_b V. Retaining only P and B gives a rectangular outer set. For a subset K of physical coordinates, retain instead the projected relation

$$
R_K(V)=\{(p_K,b):(p,b)\in V\}.
$$

The decoded outer set (natural join) is

$$
C_K(V)=\{(p,b):p\in P,\ (p_K,b)\in R_K(V)\}.
$$

This operator is extensive, isotone and idempotent and preserves the physical projection. If K is enlarged then C_K can only shrink; a full key recovers V. For V empty use the empty result.

For each absent pair (p,b) in P x B but not V, and each actual pair (p',b) in V, form the nonempty coordinate disagreement set

$$
\Delta(p,p')=\{j:p_j\ne p'_j\}.
$$

Collect these sets in H(V). Then

$$
C_K(V)=V \quad\Longleftrightarrow\quad
K\cap H\ne\varnothing\quad\forall H\in\mathcal H(V).
$$

**Proof.** An absent pair enters the decoded relation iff there exists an actual pair with the same b and the same selected coordinates. This is equivalent to K missing at least one of the associated coordinate disagreement sets. Excluding every absent pair gives the stated condition; extensivity gives equality. QED.

For a specified collection of exact relations, take the union of their conflict families and discard nonminimal supersets. Exactness throughout the collection reduces to a weighted hitting-set problem over coordinate keys, with minimum sum of declared nonnegative coordinate costs. For a finite dynamic process let the collection include the initial relation and every exact reachable state under every admissible common-safe action and possible observation. If a fixed key is exact on this collection, its implementation using exact transitions followed by the join closure is exact on every admissible trajectory, by induction. Conversely a key exact on all histories must preserve every relation in that collection. This supplies a minimum-key reference construction in this architecture.

It is not necessary to demand exactness everywhere when only a limited performance contract is required. To optimize that contract, evaluate the induced outer DP and/or actual restricted policies. More detailed keys give weakly better outer certificates under the monotonicity conditions of P16, but may give different memory interfaces, and actual restricted optima do not follow merely from set inclusion unless a policy simulation argument is provided. The weighted hitting set is exact for literal relation reconstruction, not for minimum runtime or task-specific regret.

This is a specialized finite relational projection/join result, based on elementary set cover and lossless-join ideas; no priority is asserted. Counterexample-guided abstraction refinement and completeness of abstract interpretations are major antecedents: [Clarke, Grumberg, Jha, Lu & Veith (2000)](https://doi.org/10.1007/10722167_15), and [Giacobazzi, Ranzato & Scozzari (2000)](https://www.research.unipd.it/handle/11577/1365861). A general CEGAR solver is not implemented here: the finite experiment exhausts the key menu and exact reachable sets. The result gives a specific way to generate relation-restoration obligations from spurious pairs.

### Observation-aware exact factorization

If after a measurement y the observation equation is injective in b for each p, then for each physical tuple in the posterior its compatible b is uniquely recoverable from (p,y). Thus the exact joint posterior can be stored as its physical projection plus y, with a decoder using the observation inverse. In the storage example y=x+b, so b=y-x. At the initial stage use the explicitly independent prior instead. This is lossless, not the same as retaining only the physical projection or dropping the observation history without justification. With bounded additional observation errors or noninjective observation maps, a set-valued inverse may need additional historical constraints.

## 5. Proposition 20: invariant observational ambiguity and dynamic query floors

Consider two possible initial worlds related by a relation that is invariant under every common-safe action. Suppose all matched transitions generate the same observable label and preserve this relation (for a deterministic transition this is a direct induction). Assume no additional permitted experiment distinguishes them. Any deterministic common-safe nonanticipative policy has identical observations and actions in the two worlds at every stage. For a scalar target whose difference is at least Delta>0 at all corresponding terminal states, the worst absolute estimation error of any common answer is at least Delta/2. This follows because the same terminal history requires one answer and the triangle inequality applies. With a random seed shared across the comparison the pathwise indistinguishability persists; probabilistic risk/coverage claims still require an explicit loss criterion. This is a specialization of observational equivalence and the two-point information bound to adaptive physical operation.

For the three-stage storage benchmark in [dynamic approximation](dynamic-approximation.md), take two worlds (e,b,x0)=(2,1,0) and (2,0,1). Both have the same efficiency and same x0+b. For any common-safe action history,

$$
x_t=x_0+e\sum_{j<t}q_j-\sum_{j<t}v_j,\qquad
y_t=x_0+b+e\sum_{j<t}q_j-\sum_{j<t}v_j.
$$

The two outputs agree, and physical stocks differ by one throughout. Their paired optimized capacity gains from capacity 3 to 4 are 0 and 2, respectively. Therefore for *every* operating-only policy the worst terminal stock radius is at least 1/2 and the paired economic-gain radius at least 1. The exact regret-optimal controller from the earlier benchmark attains both simultaneously and regret 6. The joint optimum of these three individually minimized worst losses is attained in this example. No exact representation or numerical solver can identify either scalar target to zero radius with this operating-only observation interface.

The impossibility applies to the declared safe operating actions and observation mechanism, not to an experiment that directly measures stock or bias. The distinction is crucial: an information floor is not an approximation error.

## 6. New integrated dynamic results

[verify-refinement.py](verify-refinement.py) implements all 16 choices of coordinate key in the storage benchmark with p=(e,x0,x,C), bias b, and the same three-period model and initial world class as before. The final regression asserts exact key reconstruction and outer-bound ordering, and evaluates terminal scalar stock and paired capacity-gain requirements simultaneously with regret. All values below are obtained with exact integer or rational arithmetic; infinity denotes no feasible certified policy for the stated contract.

### Exact keys and storage payloads

The exact all-common-safe-action exploration gives 1,14,57,117 distinct compatible sets by depth (189 state-depth pairs). The inclusion-minimal coordinate conflicts are {e,x,C} and {x0,x}. The inclusion-minimal exact keys are therefore {x}, {e,x0}, {x0,C}. The unique smallest cardinality key is {x}. All 16 keys were checked directly on every exact reachable set. The script also checks extensivity, idempotence, physical projection and nested key inclusion on all 4,095 nonempty subsets of the initial 12-world class for each key. Isotonicity follows analytically from projection and join.

The direct explicit joint tuple payload across all 189 state-depth pairs uses 1,670 integer fields; an exact observation-aware encoding uses 1,495 (4 fields per retained physical tuple plus one observation label for each post-observation set; independent prior stored as 4 physical tuples plus 3 bias values). This is a 10.5% reduction in this specified integer-field payload, not bytes of memory, runtime, or minimum bit size. It excludes tuple/object overhead, keys, transition table, decoder cost and caches. At an individual post-observation state the exact relation has one b per p; the observation-label encoding need not be smaller for a singleton. The complete key-join encoding used in the DP can even duplicate coordinates; distinguish the simple observation-aware storage count from that implementation.

### Joint operating-only contract

| Key | Outer optimal regret, no scientific tolerances | Outer optimal regret with stock radius <=1/2 and gain radius <=1 | Cached state-depth pairs (regret-only) |
| --- | ---: | ---: | ---: |
| Empty (rectangular) | 12 | 14 | 272 |
| e only | 12 | 14 | 264 |
| x0 only | 6 | 6 | 229 |
| x only | 6 | 6 | 189 |
| C only | 12 | 14 | 264 |
| Full key | 6 | 6 | 189 |

Every key containing x or x0 attains the exact regret bound 6 with the loose but information-optimal stock and gain tolerances; other keys have outer bounds 12 and 14, respectively. Thus the initial-inventory-only key is sufficient for the tested contract but fails exact relation reconstruction. The difference illustrates why a minimum exact representation can be unnecessarily strong. All keys fail the zero-stock or zero-gain contract, consistently with the analytical information lower bound.

The actual regret of the selected rectangular joint-contract policy is 12, versus the conservative outer certificate 14. This is not asserted to be its actual restricted optimum; the previous regret-only restricted optimum is 10. A broader exhaustive joint restricted-controller search was attempted but was too expensive and was not retained as a general result. The new executable study certifies the outer-DP optima and replays the policies; it does not assert all actual restricted joint optima. In particular, minimum key cardinality is one for a certified regret-6 joint contract within the menu, but no measured lifecycle optimum is claimed.

### Added evidence and its timing

Introduce one new nondisruptive test returning the persistent b exactly, with known illustrative acquisition cost one (recorded separately from operating regret), at a fixed boundary between periods. No other observation/physics changes. The controller sees b at that boundary and never needs to know the hidden world label. At the terminal stage require exact scalar final stock and exact scalar paired optimized capacity gain; minimize worst operating regret under common safety. Exact Bellman enumeration and all-world replay give:

| Bias calibration time | Regret optimum under exact terminal stock and gain | Number of calibration tests |
| --- | ---: | ---: |
| Before period 1 (t=0) | 1 | 1 |
| After period 1 (t=1) | 1 | 1 |
| After period 2 (t=2) | 4 | 1 |
| After period 3, before reporting (t=3) | 6 | 1 |
| Never | Infeasible | 0 |

The equal measurement provides both exact terminal scientific capabilities at every tested timing but cannot retroactively improve prior operation. The DP branches on actual observed b and later sensor observations; all 12 initial worlds were replayed for each timing, with common-safe actions and zero terminal radii. This is an exact fixed-time design comparison, not a minimum adaptive measurement cost claim over arbitrary test technologies, nor a proof of the same result with noisy calibration.

## 7. Fresh regression record

The complete previous nine-script suite and the new script have been rerun using exact copies whose Git blob SHA-1 values match the repository. Direct git clone failed because the execution environment could not resolve github.com; the local files were previously retrieved and independently hash-checked. Environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0. The new runner [verify-all.py](verify-all.py) prints file blob identities and fails on a nonzero subprocess exit. Run without Python optimization (-O removes assertions):

    python -m pip install numpy==2.3.5 scipy==1.17.0 sympy==1.14.0
    python docs/verify-all.py

| Executed script | Blob | Principal result |
| --- | --- | --- |
| verify-constructive.py | f46544dd6176a4c96c9ea894d39d65506e2b3e63 | scalar and objective-cell LP comparisons, acquisition thresholds (grid diagnostics), conflict costs |
| verify-coupled.py | d94169d3bf49971189ffaf6469d79371d340d045 | 24 designs, timing and response diagnostics, 12 omitted-world violations/120 cases |
| verify-audit.py | b03d69e11e5b6cd1e3d73bdc33f13ed925414f1f | independent principal benchmark replication, 21,952 finite conflict cases, six numerical uncertain-matrix bounds |
| verify-joint.py | 1e1e2a0502090ecac0c76c8deb567df98cd74c04 | joint evidence/rank, nine rational regret brackets, paired effects |
| verify-exchange.py | 55d55269d35440f6ced14fe387c45e11981e2b57 | exact optimum 3741/7480, action (261/1496,158/187) |
| verify-prospective.py | 09de6f8be8a90fa4d21dfdd1db3339bda4dbc2ad | 8 subsets, 18 refined vertices, four contracts |
| verify-sequential.py | 0dd977a660e30747ec4636df5d6104115b4ac483 | adaptive 5 vs fixed 7, 595 histories/77 exact classes, deadlines |
| verify-closure.py | 15ad490eea80f09bf903552cc2aa24f2e1033d56 | all 4,095 nonempty world sets, conservative update replay |
| verify-dynamic.py | 5af85d82cc3b2efaebbb1cb005b63619f0e76bc0 | exact/rect/forget actual optima 6/10/12, outer 6/12/12, response and branch decomposition |
| verify-refinement.py | 494ba6e41fcf90eea5200fffbfe2aa67d0afe995 | 16 keys, exact conflict selection, 64 outer contract cases, exact calibration timing and replay |

All ten scripts completed successfully through the new runner (blob 0aeeeb879344b5a294bdda67f660642df8adf4da). This is computational regression and internal replication, not verification of the real world or all theorem interpretations. Exact arithmetic proves the claimed finite calculations when the enumeration/model are correct; floating grids and ordinary solver outputs are only diagnostics unless paired with an independent mathematical certificate. Several tests share physical or oracle code, so they are not independent external validations.

## 8. Literature and novelty position

The most promising synthesis is evidence-conditioned, query-relative constrained physical-economic capability preservation, with explicit acquisition, behavioral/relational sufficiency, nonanticipative implementation, response contracts and two-sided certificates. It is not a new name for decision-focused model selection, robust optimization or abstraction refinement. Direct predecessors include [decision region determination (Javdani et al., 2014)](https://proceedings.mlr.press/v33/javdani14.html), data informativity, robust model invalidation and partial identification, multiparametric LP and projection, decision-dependent information discovery, rigorous LP bounds, information-state compression, abstract interpretation and counterexample-guided abstraction refinement.

Specifically rechecked publisher/proceedings records in this pass: [Vayanos, Georghiou & Yu, online June 20 2025](https://doi.org/10.1287/mnsc.2021.00160); [Bonhomme & Weidner 2022](https://doi.org/10.3982/QE1930); [Felekis et al., ICML 2026](https://proceedings.mlr.press/v306/felekis26a.html); [Nartallo-Kaluarachchi et al., Nature Machine Intelligence 2026](https://doi.org/10.1038/s42256-026-01340-7); [Ghirri et al., published June 15 2026](https://doi.org/10.1007/s10203-026-00579-4). These title/metadata and topical checks are not full proof comparisons. The broader historical bibliography has not been exhaustively reverified in this pass; unverified citations/claims should not be used to assert priority. See [literature](literature.md) and [gap-driven literature](gap-driven-literature.md) for the reading lists.

## 9. Dependency-based research program: stop adding disconnected examples

The current highest-value deliverable is a general **construction-and-certification procedure for a declared small but nontrivial constrained network class**, with an independent empirical or realistic testbed. The current examples are diagnostic unit tests, not a portfolio of independent empirical successes.

| Gate | Status after this audit | Concrete next deliverable and stopping condition |
| --- | --- | --- |
| G0: coherent contract and validation | Canonical definition, 20 numbered restricted propositions, ten-script regression | Maintain one ledger; every new claim has assumptions, proof/reference, executable check or explicit untested status. |
| G1: evidence/coverage | Exact finite and compact-polytope examples; dynamic observation floor | Build a joint evidence model for a specified coupled network with independent instrument error bounds, known laws, competing mechanisms and withheld interventions. Report falsification and assumption-sensitivity frontier; no convenient truth simulator. |
| G2: behavior/relations/representation | Literal and behavioral rank; exact finite continuation and key conflict selection | Implement explicit decoded projected sets with physical/observation interface; witness-guided refinement with independently certified cost/precision. Compare exact and task-specific keys, prove any claimed simulation ordering. |
| G3: computational certification | Rational LP bounds, exact restricted search, witness exchange | Generalize common feasibility and separation to matrix uncertainty and prospective multiquery design; certified infeasibility and adaptive refinement. Report actual primal/dual/branch gaps and unresolved cases. |
| G4: dynamics | Finite exact and compressed storage control, calibration timing | Add joint physical transition, action-dependent noisy measurement and accrued-cost uncertainty in a continuous or mixed system. Derive matched-observation excess bounds and independent artificial-branch rejection. |
| G5: economic and causal capabilities | Paired scalar gains and switching examples | Separate planning value, actual price/institution, implemented policy response and system-informed optimized response. Retain paired joint target regions, including changes of active constraints and interventions. |
| G6: composition | Conditional small-gain/inner-outer principles only | Prove subsystem-interface residual and common lifting guarantees in a particular coupled network; test bottleneck switching/near degeneracy and information sharing. |
| G7: resource optimization | Mostly illustrative acquisition costs, tuple and node counts | Measure actual construction, storage, deployment, verification and maintenance costs for identical workload/contract. Include direct full robust solver, nonadaptive acquisition, exact quotient, generic refinement and goal-oriented baselines. Report Pareto frontier, not just one assumed scalar cost. |
| G8: empirical credibility and novelty | Open | Establish independent coverage/discrepancy evidence and held-out intervention tests; conduct systematic comparison to closest antecedents and external proof review. No real deployment or originality claim until justified. |

The immediate order is G1/G2/G3 together on one system, with G5 semantics fixed from the beginning; then dynamic/compositional extensions and measured G7 costs. A sensible next network is two or more coupled converters/storage nodes with known conservation equations, uncertain local efficiencies and shared constraints, explicitly calibrated sensor uncertainty, and resource-use/emissions/shortage objectives. Start from the finite reference, then continuous polyhedral fixed-normal regime, then uncertain coupling matrices. The design should include actual joint observations, the same baseline/intervention mechanism, a withheld structural alternative, multiple workload contracts and independently assessed physical feasibility.

### Required design loop and stopping rules

1. Declare query family, hard safety, error tolerances, objective and intervention semantics, future experiments, information timing, workload and evaluator.
2. Build a nonempty maintained uncertainty set independently of candidate preference; test assumptions, report coverage limitations and falsify inconsistent classes.
3. Obtain information-limited lower bounds (including invariant observational ambiguities). When a tolerance is below that floor, add consequential evidence or explicitly narrow the contract rather than adding model detail.
4. Construct candidate representation from exact quotients or safe outer abstractions; use relation conflicts and physical witnesses to refine only what matters. Compare against full evidence/structure and direct optimizer.
5. Synthesize executable common-safe policies and evaluate native scientific and package-level answers. Keep paired responses coherent; count all answer-producing modules.
6. Independently bound optimum, returned policy, reachability and scientific losses. Adequate if verified upper bound meets every tolerance, inadequate if a valid lower witness exceeds a tolerance, otherwise unresolved. Report availability.
7. Compare measured resources and accepted designs, then test independent held-out data and interventions. If evidence falsifies the maintained class, restart; do not tune uncertainty just to preserve a selected model.

The research claim that would constitute a strong next milestone is a reproducible theorem/algorithm showing a useful certified information-and-representation reduction for that declared coupled class, with a measured resource advantage over appropriate existing baselines and explicit failure cases. Universal outsider identification, general nonlinear/dynamic tractability, economic price inference and arbitrary-system coverage remain unresolved. The new finite results establish a tighter methodological loop, not completion of the project.

## 10. Subsequent constructive extension: compositional network interfaces

The ledger is extended by [Constructive theory IX](compositional-network.md):

| Proposition | Established restricted result | Essential domain / remaining boundary |
| --- | --- | --- |
| 21 | Exact conditional-product common feasibility, max-plus regret and additive interface error certificate | Finite separable local rewards/constraints, nonnegative integer shared resources, exact regime-conditioned product class; common safety exact; outer minimax search may remain exponential. |
| 22 | Exact sets of paired system-informed value curves by local convolution and deduplication | Same fixed mechanisms across capacity changes; preserve joint profile tuples/labels when more than one marginal query is required; profile count may be exponential. |

P21 connects the evidence relation of P11/P19 to the decision and certification ideas P6/P7/P10/P12 via local physical resource interfaces; P22 extends the paired-response semantics in the earlier theory. The new [network reference](verify-network.py) compares explicit world enumeration against lossless regime factors, quantifies actual regret loss from discarding the regime, and measures a specified serialization and computation workload. At N=10, factor payload 388 vs 81,094 bytes and batched time 29.6 vs 196.1 ms are observed in one three-repetition median run; smaller instances favor the vectorized baseline. Not measured total memory/lifecycle cost. The core checks and the full eleven-script runner pass, with hashes d3588a6955e410c46a198e5cff09f51a611de490 and 3274e990993669af725d10701cfd6622b55004cf, respectively. The prior regression table remains historical.

G6 has progressed from generic error principles to an exact static separable-resource interface; G7 has progressed to measured payload and regret-vector computation, not comprehensive cost. G1's synthetic factorization/offset model still needs evidence support; G2/G3 need separator discovery and nonenumerative outer optimization; G4 and continuous/multiresource network composition remain open. The next deliverable should preserve this one network family while expanding its physical and observation coupling, comparing to strong decomposition/robust knapsack methods rather than adding disconnected cases.

## 11. Aggregate-dependent networks and task-directed refinement

The ledger is extended by [Constructive theory X](network-sweep.md) and [Constructive theory XI](task-directed-refinement.md):

| Proposition | Established restricted result | Essential domain / boundary |
| --- | --- | --- |
| 23 | Exact aggregate-count and multi-resource separator, with valid integer witness master | Finite local mechanisms/actions, additive nonnegative integer evidence and resource increments; exact common feasibility; master may be exponential. |
| 24 | Exact count criterion for projected finite relation reconstruction and joint response profile propagation | Explicit maintained relation, retained key/marginal/score supports, additive statistics; cardinality/profile state complexity may be exponential. |
| 25 | Minimum declared cost of a task-sufficient outer representation by implicit conflict hitting sets | Finite evidence-valid predicate menu, fixed answer space and per-world acceptability, exact contract oracle; does not cover changing coherence domains or prove minimum lifecycle resources. |

The four prior sweep programs are now documented and integrated in the runner. The new [task-refinement reference](verify-task-refinement.py) verifies 114 cases against a direct exhaustive evaluator: minimum declared cost sums 70/103/137 for decision/joint-scalar/exact contracts, versus greedy 88/138/200. A strict outer class suffices in 32/38 decision cases and 27/38 joint-scalar cases; 1,020 contract calls vs 4,340 for cost-ordered enumeration, not a measured time speedup. In the structured network, a single aggregate predicate gives identical regret optima and six scalar intervals with 96 admitted tuples instead of 12. This preserves task values, not the full behavior or coherent target set. The full exact relation is used to construct/verify predicates in this small reference. A new [literature positioning note](refinement-literature.md) grounds the method in implicit hitting sets, CEGAR, robust scenario reduction, informativity and structured elimination.

All sixteen test programs passed fresh executions; the combined runner passed its first fourteen before the execution limit, and the last two passed separately. See the [audit](research-audit.md) for source identities and scope. The immediate research target is a factored conflict oracle and strong baseline comparison with actual construction/verification cost, followed by independent physical evidence. Do not interpret the new predicate costs as measured costs or the outer class as true physical knowledge.

## 12. Factored construction extension

[Constructive theory XII](factored-refinement.md) extends the ledger:

| Proposition | Restricted result | Boundary |
| --- | --- | --- |
| 26 | Exact frontier-based counting, support projection, safety/regret separation and paired profile extrema | Finite-scope evidence factors, optional count support, binary local types/actions, integer resource; scalar states bounded by frontier width and budget; profile multiplicity may be exponential. |
| 27 | Exact nested conflict construction with grouped threshold master and implicit hitting-set selection | Fixed finite evidence-valid menu, fixed answer domain and exact oracles; grouping identical master columns does not assume model symmetry; minimum declared selection cost, not lifecycle optimality. |

[verify-factored-refinement.py](verify-factored-refinement.py) validates 24 overlapping/nonadjacent-factor relations, 48 objective-specific regret/gain comparisons and 30 exact small selection comparisons. The binding-capacity cases require genuinely nonzero economic responses: in three six-device cases joint scientific preservation strictly raises minimum representation cost. A twelve-device case achieves both regret floors (10,10) and gain intervals [2,4], [1,3] with count plus two pairs, cost 5 versus 12 for exact reconstruction using all original pairs. The symmetric N=32 example has 65,536 original and 601,080,390 count-only outer worlds, two outer checks and peak candidate separation table 424; it has zero expansion gain and is deliberately easy. No enumeration of global worlds or full action lists in synthesis, but the masters and response profiles retain exponential worst cases. The complete new script passed, committed blob 638e7c566e93d54b2cd73b664821a6af101557eb. Earlier scripts were not rerun in this stage; runner now lists seventeen.

The specific G2/G3 integration gap from Section 11 is closed for this restricted class. Next: independently justified scope discovery and held-out evidence, independently replayable certificate transcripts, multi-resource/shared-regime extension, width and profile-multiplicity stress and optimized baseline/resource comparisons. G4 dynamic and G8 empirical validation remain open.

## 13. Measurement-conditioned certificates and response approximation

[Constructive theory XIII](measurement-certification.md) extends the ledger:

| Proposition | Restricted result | Boundary |
| --- | --- | --- |
| 28 | Exact compilation of bounded-error local measurement equations into bias-conditioned factors; projection via pinned counts | Finite latent bias and binary known local library, declared scopes and product residual support conditional on bias; augmented counts are not generally distinct projected-world counts. |
| 29 | Replayable sufficient-design and minimum-cost certificate from support counts, original-world lower witnesses, necessary conflict cuts and candidate upper guarantees | Fixed positive integer-cost menu and answer domain, exact checker, trusted inputs; independent recomputation, not a formally verified proof kernel or proof of physical coverage. |
| 30 | Certified paired optimized gain brackets from rounded-reward profile keys, propagated true envelopes and actual witnesses | Integer binary actions, positive integer resources, same mechanism and nested capacities; exact at unit grid, no polynomial bound on profile count or guarantee of smaller memory. |

[Measurement certificate reference](verify-measurement-certificates.py) passes seven end-to-end certificates (including zero-cost and 32-device cases), 30 noisy overlapping measurement systems and four tamper rejection tests. The six-device and twelve-device binding cases reproduce nonzero economic gain intervals and minimum joint cost from raw synthetic pair readings and exact bias calibration. The shared-bias example at N=32 has 65,538 physical possibilities versus 2^32 under an independent-bias relaxation; exact zero-bias calibration leaves 65,536. The omitted-bias stress shows consistency without calibration but falsification after direct calibration. [Profile envelope reference](verify-profile-envelopes.py) passes 144 comparisons against exact endpoints. At N=16 grid 4 uses 1,665 vs 4,496 peak profile states, with certified min/max brackets [14,17]/[59,60] (exact 17,60); coarse grid 16 cannot prove strict positivity. The profile approximation is not yet integrated into the certificate producer. Both new files were run and hash-verified; runner now lists nineteen, prior seventeen not rerun in this stage.

G1 has progressed from given factor relations to compiled measurement equations, but independent instrument/physical calibration and unknown scope discovery remain open. G3 has progressed to independent algorithmic replay and response brackets, not proof-assistant verification. G7 requires measured end-to-end costs and strong baselines. Next: acquire independent physical evidence, integrate resolved/unresolved profile refinement into the certificate oracle, implement versioned input-bound proof logs, and extend to multi-resource and continuous uncertainty. The new constructions are restricted and do not establish general tractability, empirical coverage or publication priority.

## 14. Critical review and corrective audit

[Critical review](critical-review.md) supersedes blanket confidence interpretations of earlier verification reports. It records a scope assessment of P1–P30, two confirmed implementation soundness counterexamples in the original P29 checker (false regret floor 4 instead of 0; false minimum cost 1 instead of 0), patched domain checks and regression tests, independent reproduction of the 128 sensor designs/4,786 cells/coherence penalties and all bias stress counts, and a negative resource comparison (exact pair factors 95 peak states versus sufficient count-only 424 at N=32). The mathematical theorem P29 remains conditional on valid witnesses and queries. The original checker was not sound on arbitrary certificate inputs; the patched checker section rejects the reproduced defects but is not formally verified. No general resource advantage follows from minimum assigned predicate costs. The independent sensor audit counts 504 distinct physical posterior sets, not 4,786 observation cells or 1,264 modeled posterior objects. The current runner lists 22 test programs; no complete post-patch suite execution in this audit. The next gates are soundness, reproducible full regression, actual independent physical data, exact-factor and established-method baselines, and precise measured lifecycle costs, before more claims of generality or novelty.

## 15. Current corrective follow-up

[Follow-up audit](critical-review-followup.md) records two additional implementation false-bracket defects outside P30's integer/positive-resource domain and fixes; 96 direct full measurement certificate optimum comparisons and 2,560 independent profile brackets pass. Seven current complete source files were hash-verified and executed, including full patched measurement and adversarial entry points. At N=20 the same exact factor relation needs 59 or 16,374 peak DP entries depending on order, versus count-only 175. Preserve the distinction between task-value, optimizer-set, all-action loss, joint behavior and continuation guarantees. Runner now lists 25 programs, eighteen not rerun in this follow-up. Remaining gates: full regression, independent physical evidence, formal certificate checking, resource-comparable baselines and novelty assessment.

## 14. Current assurance gate

[Current assurance audit](current-assurance-audit.md) supplements the detailed [critical review](critical-review.md) and [follow-up](critical-review-followup.md). Four additional malformed frontier requests were reproduced and rejected after input validation was added; 3,328 independent enumeration comparisons passed on matched extracted patched functions. This is a code-domain correction, not a new mathematical proposition or a fresh complete module/suite execution. The 26-program runner is registered, full clean regression remains an acceptance gate, and the current audit records exact source identities. The central scientific limitations remain independently established physical coverage, complete lifecycle costs, formal proof checking and nearest-prior-art comparison.

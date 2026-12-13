# Constructive theory XI: task-directed, conflict-certified representation construction

[Canonical problem](canonical-theory.md) · [Research synthesis](research-synthesis.md) · [Network sweep](network-sweep.md) · [Executable reference](verify-task-refinement.py) · [Literature positioning](refinement-literature.md)

**Status:** exact finite representation-menu theorem and independently cross-checked synthetic reference. This constructs task-sufficient outer descriptions from an already maintained uncertainty class. It does not learn physical truth, provide general minimum model complexity, or establish measured lifecycle savings. The four earlier sweep programs are consolidated in [network sweep](network-sweep.md).

## 1. Separate the evidence-supported class from the representation

Let U be the nonempty finite class of physical mechanisms supported by the declared evidence and assumptions. Let U0 contain U, for example a product of local mechanism marginals. The universe U0 must specify well-defined actual physical feasibility, outcomes, oracle values and interventions for every tuple admitted by the representation. A spurious tuple may be a mathematical extension not present in U; it must have declared semantics for conservative certification.

Choose a finite menu of predicates F_j contained in U0, each independently known to be valid throughout U:

$$
U\subseteq F_j\subseteq U_0.
$$

For retained index set H, the decoded outer representation is

$$
U_H=U_0\cap\bigcap_{j\in H}F_j.
$$

The menu can contain projected relation supports, aggregate count restrictions, regime consistency, local interface restrictions, and other consequences of the evidence. Selecting fewer predicates never shrinks the true evidence-supported class: it enlarges its decoded outer description. This is representation refinement, not new evidence acquisition. Removing a spurious mechanism is justified only because the removed mechanism violates a predicate valid on U, not because the predicate makes the desired result easier to achieve.

The reference uses additive declared selection cost c(H)=sum_{j in H}c_j, c_j>=0. Costs are illustrative, not measured computational or engineering costs. The theorem also applies to any exactly optimizable fixed cost on a finite menu; additivity yields a weighted hitting-set master. Resource cost of establishing a predicate, storing its support, decoding it, certifying decisions and handling repeated workloads must ultimately be included. An independent full-relation evaluator that supplies any answer or decision is part of the design, not free information.

## 2. Proposition 25 — exact minimum-cost outer-certified task sufficiency

Fix a common answer space A and a finite query contract. For each mechanism s in U0 let C_s be the set of acceptable joint answers in A, with physical feasibility, decision loss and scientific error thresholds all built into membership. The answer may be a tuple of separately implementable decisions for known query weights, point estimates, or another declared admissible output. All queries that must be answered jointly must be included with their intended joint semantics.

A nonempty set V is sufficient for the contract iff

$$
\bigcap_{s\in V}C_s\ne\varnothing.
$$

In particular, sufficiency is downward-closed in V with the answer domain and losses held fixed. Define a conflict as any subset W of U0 whose acceptable-answer intersection is empty. For each conflict construct the predicate repair set

$$
J(W)=\{j:W\not\subseteq F_j\}
=\bigcup_{s\in W}\{j:s\notin F_j\}.
$$

Then a retained predicate set H is sufficient iff

$$
H\cap J(W)\ne\varnothing\qquad
\text{for every inclusion-minimal conflict }W.
$$

**Proof.** If H misses J(W), every s in W survives every retained predicate, so W is contained in U_H. Its empty acceptable-answer intersection makes U_H insufficient. Conversely, if U_H is insufficient, finiteness gives an inclusion-minimal conflicting subset W contained in U_H; by construction H misses J(W). Thus excluding at least one world from every conflict is both necessary and sufficient. QED.

This extends Proposition 1's conflict-cover idea from acquiring observations to selecting valid representational restrictions. In contrast to the experiment-cover theorem, the predicates are applied after the maintained evidence class has already been determined; they do not reveal an observation. It also extends the exact reconstruction objective of Proposition 19: exact reconstruction requires excluding *every* spurious world (singleton exclusions), whereas task sufficiency only needs to remove enough worlds to resolve each consequential conflict. A retained outer class may contain many spurious worlds while supporting all the required answers.

The exact finite menu optimum is the weighted hitting-set problem

$$
\min\sum_j c_j h_j,\qquad
\sum_{j\in J(W)}h_j\ge1\quad \text{for all minimal conflicts }W,\quad h_j\in\{0,1\}.
$$

A genuine conflict W contained in U cannot be repaired by any evidence-valid predicate: J(W) is empty. This is an information limitation for the fixed contract and answer space. If an empty repair set instead includes spurious worlds, it proves inadequacy of the current predicate menu, not necessarily of the available evidence; a stronger valid predicate or alternative representation may be required. The distinction matters whenever the menu lacks an exact fallback. Our experiment includes such a fallback.

### Implicit conflict generation (exact finite algorithm)

One need not list all conflicts in advance.

1. Solve a minimum-cost master over the repair-set constraints generated so far.
2. Construct the candidate outer class U_H. Test the complete declared contract, using an exact oracle or valid two-sided certificates.
3. If sufficient, return the design and its verified answers.
4. If insufficient, find any independently justified conflicting subset W of U_H. Add the cut that at least one predicate in J(W) must be retained.
5. If the master becomes infeasible, no design in this menu can meet the contract. If the oracle is unresolved rather than disproving sufficiency, report unresolved or refine the oracle; do not add an unsupported cut.

Every cut is necessary for any sufficient candidate and excludes the failed master solution, since W survives all its predicates. Thus the master optimum is always a lower bound on minimum sufficient design cost, and a sufficient returned master optimizer attains that lower bound. Finiteness ensures termination with exact oracles; a nonminimal conflict is valid though possibly weaker. For finite action domains, a decision conflict can be found by intersecting per-world acceptable action sets and shrinking a failed intersection by deletion. For independent scalar absolute-error tolerance epsilon, an extrema pair with separation greater than 2 epsilon is a conflict. Under a fixed continuous convex answer space and convex per-world constraints in dimension d, Helly's theorem can bound conflict size by d+1; this does not hold in general for integer/nonconvex answer sets. Pairwise conflict tests are not generally sufficient.

This is an implicit hitting-set algorithm and counterexample-guided abstraction construction, not a claim of novelty for these established principles. Its mathematical specialization is to evidence-valid outer physical representations, common safety, minimax regret and scientific target contracts. See [Clarke et al. (2000)](https://doi.org/10.1007/10722167_15), [Gamba, Bogaerts & Guns (2021)](https://www.ijcai.org/proceedings/2021/191), [Efficient Strategies for CEGAR-Based Model Checking](https://doi.org/10.1007/s10817-019-09535-x), and [Optimal scenario reduction for one- and two-stage robust optimization](https://doi.org/10.1016/j.ejor.2023.03.019).

### Crucial qualification: coherence can break the monotonicity

If the answer must belong to the target set of the *candidate class itself*, the answer domain changes with V. Then shrinking V can remove a previously admissible estimate, and adequacy is not downward-closed.

For example take scalar targets V1={-1,1} and V2={-1,0,1}, V1 subset V2. Under the answer constraint x in V, the minimax absolute-error radius is 2 on V1 and 1 on V2. At tolerance 1 the larger target set is sufficient and the smaller one is not. An estimate of 0 admitted by the outer class is not a valid coherent target of the original class. It cannot be justified as such by an outer bound.

For a coherence requirement relative to the maintained class U, one can fix the answer domain to the independently certified target-realizability set f(U), making the monotonicity argument valid again (including the cost of the membership/interface check). Or one can formulate the nonmonotone selection problem separately. The implemented benchmark uses unrestricted independent scalar estimates, not coherence of a nominal mechanism. The earlier six-dimensional profile and coherence diagnostics remain distinct. Do not apply the implicit conflict theorem to changing answer domains without a new proof.

## 3. Exact finite reference experiment

[verify-task-refinement.py](verify-task-refinement.py) uses the two-resource mechanism libraries of [network sweep](network-sweep.md). New seeds 2000,...,2011, N=3 or 4, each evaluated at three aggregate-count widths (0,1,N) give 36 heterogeneous cases. Add the structured four-device family and the deliberate exactly-one-high-consumption aggregate case for a total of 38. The full maintained relation is enumerated for the small reference. Its unconditional local marginal product defines U0. Each world has integer local type, two resource requirements, and reward slope.

The 9- or 12-predicate menu comprises four exact aggregate supports (type count, total resource 1, total resource 2, total reward), all pairwise local mechanism projection supports, one supplied shared-mode membership predicate, and the full maintained relation as a high-cost fallback. The respective assumed costs are 1 per aggregate, 2 per pair, 3 for shared mode, and 2N+4 for full relation. All candidate supports are inferred from the maintained relation or the supplied local mode factors and checked to contain U. The method is not discovering a physical regime from raw measurements or learning from a finite sample of an unknown population.

Every local action is 0,1,2. Use two known objective queries, g and g-r1. For each query the exact information-limited optimum r_q on the maintained U is computed by enumeration. For each mechanism compute six targets: device-0 resource-1 coefficient, device-0 reward slope, and the same-world optimized gains from either of two capacity expansions under both objectives. The target width on U is computed directly. The physical coefficient is an accessible safe unit-probe coefficient in this reference; the reward slope is a stipulated valuation quantity, not an observed market price. The paired gains use identical mechanisms for the baseline and expanded capacity.

Three contracts are tested for every case:

- **Decision:** find a common-safe action for each known objective, with regret no greater than its exact floor r_q. This preserves the optimum value and at least one implementable optimal robust action, not necessarily the whole optimizer set.
- **Joint scalar contract:** additionally preserve all six exact identified scalar interval widths. Since U is contained in U_H, equality of widths implies equality of both interval endpoints. This permits unrestricted point estimates and does not require the complete joint target set or one coherent model.
- **Exact:** reconstruct U itself. This implies the first two contracts, but is stronger.

The direct floor values and full predicate construction use the explicit reference relation; these costs are deliberately not hidden in an end-to-end speed comparison. The reference precomputes physical feasibility, oracle values, regret and paired target tables using bounded int64 arithmetic (all tested coefficients and values far inside bounds). It uses bitsets for sets and decision conflicts, and a cost-sorted exhaustive subset master for the hitting-set constraints. The witness method reduces **contract-oracle calls**, not the enumeration of candidate masks inside the master. No nonenumerative or polynomial-time implementation is claimed.

The minimum-cost solution and deterministic tie-break were checked against independent direct contract evaluation of all cheaper candidate subsets, with no conflict extraction in that evaluator. A greedy baseline starts from all predicates and deletes expensive predicates if sufficiency survives. That baseline yields an inclusion-minimal solution, not necessarily minimum cost. The solver also verifies infeasibility when the first objective's threshold is below its exact information floor (when positive). Deletion-minimal decision conflicts are checked by removing each member, and the largest generated conflict contains seven worlds.

### Results (114 cases)

| Contract | Number of cases | Sum of minimum costs | Sum of greedy costs | Greedy strictly worse | Strict outer representation sufficient |
| --- | ---: | ---: | ---: | ---: | ---: |
| Decisions | 38 | 70 | 88 | 11 | 32 |
| Joint scalar | 38 | 103 | 138 | 17 | 27 |
| Exact reconstruction | 38 | 137 | 200 | 28 | 0 |

| Contract | Contract checks, conflict-guided | Contract checks, exhaustive cost order |
| --- | ---: | ---: |
| Decisions | 313 | 839 |
| Joint scalar | 431 | 1,285 |
| Exact reconstruction | 276 | 2,216 |
| Total | 1,020 | 4,340 |

The witness-guided method agrees with the independent direct evaluator on all 114 minimum selections and requires about 76.5% fewer outer-class contract checks in this finite workload. Conflict extraction and master costs differ between methods; this count is not a measured time speedup or end-to-end resource advantage. There were 2,620 world entries in generated nonempty repair witnesses (counts can include the same world in different conflicts). Seven decision-only cases need no predicates beyond the product of marginal sets. Joint scalar requirements raise minimum cost in 17/38 cases relative to decision-only requirements. Exact reconstruction raises minimum cost in 22/38 cases relative to the joint scalar contract. Counts are case-level descriptions, not statistical probabilities. The design costs are chosen assumptions and the summed costs across different synthetic cases are only a descriptive comparison.

### Two revealing examples

| Instance | Contract | Least cost | Retained predicates | Decoded worlds / original worlds |
| --- | --- | ---: | --- | ---: |
| Structured 4-device | Decision | 1 | total resource 1 | 96/12 |
| Structured 4-device | Joint scalar | 1 | total resource 1 | 96/12 |
| Structured 4-device | Exact | 4 | type count, total resource 1, pair(0,1) | 12/12 |
| Exactly one high-consumption device | All three | 1 | type count | 4/4 |

The first example establishes that the required decisions and all six scalar intervals can be preserved despite an eightfold enlargement in the number of admitted worlds. The added worlds are not falsely asserted to be actual possible mechanisms: the representation is an explicitly conservative computational approximation. The retained aggregate restricts the relevant feasible/optimization directions enough to preserve the stated contract. The second example shows the opposite: a count constraint is essential for the desired capability and also reconstructs the entire relation. Neither exact reconstruction nor task-relative approximation always dominates the other on all resource and fidelity axes.

## 4. Validation and next scientific deliverables

Run

    python docs/verify-task-refinement.py

with Python and NumPy. The final executed source has Git blob SHA-1 6d4e1987bcfa3a49f2281ab10234e5d0867bd4d9; all assertions passed, including the independent direct evaluator and the coherence counterexample. This extends the reproducible finite experiments, not empirical evidence.

The strongest next step is to couple the predicate master to a **factored counterexample oracle**, so neither the candidate uncertainty relation nor all actions need be expanded. The algorithm should produce a verified conflicting subset via small inner witness masters (P12/P17/P23), a constructive upper certificate on the proposed outer class, and proofs that retained predicates follow from the original evidence rather than fitting them to the desired result. The exact regime/aggregate separator is a starting point, but arbitrary retained projection predicates may require variable elimination with an induced-width analysis, constraint programming, or independently verified relaxations. Shared and overlapping constraints must be retained correctly. A full evidence evaluator can still be necessary and its cost must be reported.

Other high-value gates: compare against a greedy deletion rule and optimized core-guided/implicit hitting-set baselines using actual time and memory; use held-out scientific queries to measure transfer without confusing them with guarantees; extend to prospective history-dependent predicate selection with acquisition/maintenance costs; and investigate nonmonotone coherent answer classes and continuous feasibility using fixed independently certified answer domains. The new theorem provides a precise finite minimum-cost construction, not general automatic discovery of cheap, empirically valid physical models.

## Factored construction extension

[Constructive theory XII](factored-refinement.md) removes the explicit-world/action-table requirement for a binary single-resource finite-scope evidence class. It derives candidate predicates from the implicit maintained relation, uses exact frontier scalar/profile separation, and constructs decision conflicts through grouped threshold masters. The outer hitting-set master branches on repair sets rather than precomputing a subset list. The earlier explicit reference remains a useful small baseline. Master and profile search can still be exponential; actual lifecycle cost is not established.

## Terminology clarification

As detailed in [follow-up audit](critical-review-followup.md), equal regret optimum with a verified common optimum does not imply equality of the full optimal-action set or regret function. Independent scalar interval preservation is not joint target realizability. Fairbrother et al.'s [definition of optimality-sufficient sets](https://arxiv.org/html/2410.08863v1) includes equality of optimizer sets, a stronger decision-only property than the fixed-floor contract here. Match the guarantee and charge original construction/evaluation before comparing representations.

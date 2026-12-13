# Constructive theory XII: factored conflict oracles and representation construction

[Canonical theory](canonical-theory.md) · [Research synthesis](research-synthesis.md) · [Network sweep](network-sweep.md) · [Task-directed refinement](task-directed-refinement.md) · [Executable reference](verify-factored-refinement.py)

**Status:** exact finite nested construction and verification for a binary, single-resource network class with known local mechanisms and finite-scope evidence factors. This removes explicit global-world and full action-list construction from the synthesis path. It does not remove worst-case exponential complexity, establish general scalable model discovery from raw data, or claim novelty for variable elimination or implicit hitting sets.

## 1. Problem class and evidence-valid candidate predicates

For N modules, let x_i in {0,1} index known local mechanism alternatives (r_i(x_i),g_i(x_i)), with positive integer resource requirements and integer reward slopes. Local action a_i in {0,1}. The shared physical constraint is sum_i r_i(x_i)a_i <= B for nonnegative integer capacity B. For known objective q, the reward is sum_i (g_i(x_i)-q r_i(x_i))a_i; the reference uses q=0,1. Zero operation is always feasible. Mechanism x remains the same across candidate, comparator and capacity intervention.

The nonempty maintained evidence relation U is represented implicitly as the intersection of finite-scope predicates and, optionally, an exact support of the total type count. A scope S has a table of allowed assignments to its variables. The count support need not be an interval. This is a stipulated evidence model, not a distributional independence assumption.

For any proposed scope S, derive its exact support by testing satisfiability of the original evidence relation with each local assignment pinned:

$$
F_S=\{z: \exists x\in U,\ x_S=z\}.
$$

Similarly derive the exact attainable count support by testing each count c with the original relation and the restriction sum x_i=c. Both use the factored counting oracle below, not a global list of worlds. Thus every generated predicate is valid on U by construction. If the menu contains the original factor scopes and count constraint, their exact projected supports reconstruct U: each derived support is contained in the corresponding original allowed table and contains every actual projection. The full selected menu therefore gives exactness, even if some factors overlap. If scopes are omitted, exactness is not assumed; a separate count equality test or proof can establish it.

All predicate validity is relative to the maintained U, whose physical coverage still needs independent evidence. This construction does not fit a constraint to improve the regret result.

## 2. Proposition 26 — frontier-based exact scalar and response separation

Fix a variable processing order. After processing the first i variables, the frontier F_i consists of processed variables belonging to a selected finite-scope factor that still has an unprocessed variable. Retain the assignments of those frontier variables. A factor is evaluated exactly when its last variable is processed; every required previous assignment remains in the frontier at that point. If a count restriction is selected, retain the accumulated type count c. Otherwise omit that state coordinate.

### Counting and evidence supports

A state (frontier assignment, c) stores the number of processed assignments yielding it and satisfying all completed factors. Extend by each permissible next type, reject completed-factor violations, and sum counts at equal new states. Reject final counts outside the support. Partial-count pruning uses only necessary bounds on possible final counts; holes in the support are handled at termination. Pinned variables constrain the corresponding transition. This yields the exact cardinality and an exact satisfiability oracle.

### Safety and regret separation

For a fixed implemented action a, replace counting by maximization of accumulated resource consumption to obtain its exact worst resource requirement. For regret, additionally retain the comparator's consumed budget z and extend with each binary comparator action b_i, pruning z>B. The accumulated objective is

$$
\sum_{j\le i} (g_j(x_j)-q r_j(x_j))(b_j-a_j).
$$

At each state retain the maximum partial objective and a witness prefix. At the end maximize over admissible counts, frontier assignments and budgets. The output is the exact same-world regret

$$
R_q(a)=\max_{x\in U_H}\left[v_x(B;q)-\sum_i(g_i(x_i)-q r_i(x_i))a_i\right],
$$

where v_x is the system-informed maximum reward under the same physical resource limit. Worst resource and regret witnesses are actual assignments in the candidate outer relation U_H, not mixtures of incompatible mechanism components.

**Proof.** For prefixes sharing the frontier assignments, accumulated count and comparator budget, all future factor checks and permitted suffix choices coincide. The suffix adds the same objective for each given suffix choice. Hence dominated partial objective values may be discarded exactly. Induction proves the DP invariant; terminal filtering enforces all factors and budgets. The corresponding counting proof sums disjoint prefix assignments instead of taking a maximum. A unary probe extremum is a scalar additive objective supported on one coordinate.

If w=max_i |F_i|, the number of scalar separation states at a prefix is at most 2^w (N+1)(B+1) for regret, and 2^w(N+1) for counting/safety, dropping the count factor when not selected. There are at most four local type/comparator transitions per regret state. Factor checking, frontier representation, witness storage and count integer bit lengths contribute further costs. This is a bound for a fixed order, not an optimal treewidth claim; the frontier width is related to path decompositions/variable ordering. The resource dependence is pseudopolynomial. Multiple integer resources or additive statistics multiply the retained numeric state dimensions. A bad order, large frontier, or large binary-encoded capacity can make the method expensive.

### Paired optimized economic response

Scalar regret separation does not by itself preserve the same-mechanism gain from capacity B to B+1. For this target replace the comparator-budget coordinate by the **entire** fixed-mechanism prefix optimized value profile V(z), z=0,...,B+1. Initialize V=0. For one local type update by the binary knapsack recurrence

$$
V^+(z)=\max\{V(z),V(z-r_i)+g_i-q r_i\}
$$

when z>=r_i, otherwise leave V(z) unchanged. Negative local rewards are allowed; zero operation is permitted. Merge only identical (frontier, count, profile) states. At the end the exact min/max of V(B+1)-V(B) give the paired gain interval, with a compatible witness for each endpoint. This follows by induction: an identical prefix profile and frontier/count state has identical attainable suffix profile updates. Both capacity evaluations use one curve, not independently optimized uncertainty envelopes.

The scalar state bound does **not** apply to the profile oracle: the number of distinct profiles can grow exponentially. Retaining complete joint target sets across several objectives would require simultaneous profile tuples, not merely separate scalar extrema. The current contract preserves three scalar intervals (one resource probe, two paired capacity gains), not the complete joint target set or a coherent nominal system.

The underlying reasoning is structured dynamic programming/variable elimination. Dechter's [Bucket elimination: A unifying framework for reasoning](https://doi.org/10.1016/S0004-3702(99)00059-4) (1999) is a direct foundational predecessor. The specialization here is to common physical feasibility, same-world regret, evidence-derived predicate support, and paired scientific response extrema.

## 3. Proposition 27 — nested factored conflict construction and exact master grouping

Fix a finite candidate predicate menu M derived as above, nonnegative selection costs, nonempty U, a fixed answer domain and monotone scientific contract. For each known objective q impose a regret threshold t_q and common physical safety. For the scalar scientific targets impose widths equal to the original identified widths (equivalently preserve both endpoints, since every U_H contains U).

### Inner decision threshold master

For each previously encountered candidate mechanism x add one or both valid rows

$$
\sum_i r_i(x_i)a_i\le B,\qquad
-\sum_i (g_i(x_i)-q r_i(x_i))a_i\le t_q-v_x(B;q).
$$

The right-hand oracle is solved for that fixed world by integer knapsack DP. These rows are necessary for any answer to the threshold contract. The master has binary variables. Group columns that are identical **in the current finite witness master**. For a group of m columns, replace its individual binary assignments by one integer count in {0,...,m}. This is exact for the current master: each original assignment induces a group count, and each count has a binary realization with exactly the same left-hand sides. It need not be a physical symmetry of the full uncertainty class. A realizing action may violate undiscovered constraints; exact frontier separation then adds a row, and the groups are recomputed. This is distinct from imposing an unjustified symmetry restriction on the final physical controller.

The reference solves the grouped master by complete memoized count search, with suffix minima pruning. Prune only if a row cannot be satisfied even by its most favorable remaining group counts. If a candidate fails safety or regret, add the violated row of a maximizing witness. Each new row eliminates the candidate, and the finite action domain gives finite termination. If both separators succeed, a common-safe threshold action is certified. If the master is infeasible, its collected worlds are a genuine conflicting subset of the candidate outer class: the full per-world acceptable-action intersection is contained in the already infeasible row intersection. The code re-solves the full rows for these worlds to check this implication, using the same grouped solver. This is a valid proof by exact algorithm, not a separately serialized proof certificate or independent implementation of the large master.

The exact regret floor for the original U can be found by integer bisection using this feasibility test, with the zero-action regret as a finite upper bound and -1 as a lower infeasible threshold. This requires integer rewards and capacities and the zero feasible action assumption.

### Outer representation master

Use Proposition 25's implicit conflict hitting sets. For each failed candidate predicate set H, the inner decision master supplies a finite world conflict, or the factored scalar response oracle supplies an extrema pair whose width exceeds the permitted width. The pair is a conflict for an unrestricted scalar point estimate at the original half-width. For any such witness W, at least one predicate rejecting a member of W must be selected. Compute this repair set directly from the witness tuples and predicate tables. No global relation is needed for this calculation.

The outer cost master branches on an unhit repair set, exploring each choice of a predicate in that set, with a nonnegative cost bound and memoization of visited sets. Every hitting set extending a partial selection must include at least one member of an unhit repair set, so this search is exact. Nonnegative costs allow pruning only when current cost exceeds the best feasible cost; ties use an integer mask order. Every learned repair constraint is necessary for any sufficient design. A successful exact master candidate thus has minimum declared cost. An empty repair set proves menu insufficiency; if it consists entirely of maintained worlds it proves information insufficiency for the specified contract.

This is an integration of two exact witness searches with structured elimination, not a new generic hitting-set algorithm. [Chandrasekaran, Karp, Moreno-Centeno & Vempala (2011), Algorithms for Implicit Hitting Set Problems](https://doi.org/10.1137/1.9781611973082.48) is the direct outer master precedent. Compare [Goerigk & Khosravi (2023), Optimal scenario reduction for one- and two-stage robust optimization with discrete uncertainty in the objective](https://doi.org/10.1016/j.ejor.2023.03.019) and [Fairbrother, Goerigk & Khosravi, Problem-Driven Scenario Reduction and Scenario Approximation for Robust Optimization](https://arxiv.org/abs/2410.08863) for related task-dependent uncertainty representations. Their uncertainty, optimization and approximation semantics must be matched before performance/novelty claims.

## 4. Verification: independent small-instance tests

The new [reference](verify-factored-refinement.py) uses standard-library Python only. It has no dependency on precomputed global-world or action tables. Explicit enumeration exists **only in the small validation baseline**.

24 seeded finite relations with five variables test overlapping/nonadjacent factors (0,3), (1,3), (1,4), and noninterval count support; each is constructed nonempty. Exact counts, resource maxima, 48 objective-specific regret and paired gain interval comparisons, and a nonadjacent projected support match explicit enumeration. Fixed-world oracle values are additionally checked by brute-force action enumeration. Some local rewards are negative. These test more than just disjoint blocks.

The construction benchmark uses an even number N of devices, with one high-resource device per disjoint pair. Original relation consists of N/2 complementary-pair factors, each requiring exactly one high-resource type; hence there are 2^(N/2) original worlds. Local resources are 1 or 2. For heterogeneous cases, local rewards are generated by Random(seed).randint(1,7) in local order; the symmetric case gives every type reward 4. The candidate menu derives the global count support and every adjacent-pair support by pinned satisfiability from the original relation. It does not assume the projections in advance. It includes all original pair scopes. Count predicate cost is 1, pair costs 2, illustrative units. Two objective queries q=0,1. The scientific contract additionally preserves the local resource-1 probe at device 0 and the capacity +1 gain interval under each q. Probe is a coefficient query; an actual operating probe would need physical safety and measurement semantics.

At N=4,6 and seeds 0,...,5, use B=3N/2 and evaluate both decision and joint scalar contracts. All 24 minimum-cost selections including tie breaks match cost-ordered exhaustive predicate selection with direct world/action feasibility checks. In 3/12 joint cases, the aggregate count alone is insufficient and a pair predicate is also needed. This capacity permits full operation in all original worlds, so the economic gain is zero; the test does not by itself establish preservation of nonzero marginal economic responses. A separate N=10 heterogeneous case at B=15 has regret floors (0,1), selects count plus pair (2,3), cost 3, with nine outer contract checks, 23 proposed actions and peak candidate separation table 140.

## 5. Binding-capacity experiments: scientific queries can change the minimum representation

To address the zero-gain weakness of the full-operation cases, six additional binding-capacity cases were executed. All include at least one nonzero capacity gain interval. Indices in pair labels below are zero-based. Exact floors on the original relation and paired intervals are calculated through the factored oracle. The three N=6 cases are also independently checked by exhaustive predicate selection for both contracts (six additional comparisons).

| N, seed, B | Regret floors q=0,1 | Gain intervals q=0; q=1 | Decision cost | Joint scalar cost | Joint selected predicates |
| --- | --- | --- | ---: | ---: | --- |
| 6,0,5 | 8,7 | [0,3]; [0,2] | 2 | 3 | count, pair(0,1) |
| 6,1,8 | 2,3 | [1,1]; [0,0] | 1 | 3 | count, pair(2,3) |
| 6,3,4 | 7,6 | [2,4]; [1,3] | 1 | 3 | count, pair(2,3) |
| 8,3,8 | 6,5 | [0,2]; [0,1] | 5 | 5 | count, pair(0,1), pair(4,5) |
| 10,1,10 | 11,11 | [1,2]; [0,1] | 3 | 3 | count, pair(8,9) |
| 12,1,12 | 10,10 | [2,4]; [1,3] | 5 | 5 | count, pair(2,3), pair(8,9) |

For N=6, seed 1, B=8, the count-only representation supports exact decision floors, but it does not preserve the exact positive gain of one at q=0. The joint scientific contract requires a more expensive representation. This is a constructive counterexample to decision sufficiency implying economic sufficiency.

All selected joint outer classes are strictly larger than their original relations. Their cardinalities are (8,12), (8,12), (8,12), (16,24), (32,140), (64,280), respectively (original, outer). At N=12 the solver uses 37 outer contract checks, 494 inner proposed actions across checks, and peak 224 states in one candidate separation table; the largest collected conflict has 41 distinct worlds. Exact reconstruction using all six original pair constraints costs 12 units; count plus two pairs costs 5 and preserves the chosen joint scalar contract. This is declared menu cost, not runtime or measured memory savings. The larger binding cases are proved through the exact algorithm, not cross-checked by full enumeration.

## 6. Structured scaling without world enumeration

For the symmetric reward-4 family set B=3N/2. The original count is exactly N/2, so every mechanism in the count-only outer relation permits all N actions simultaneously, and rewards under both q are positive. The all-operating action has zero regret. The capacity expansion gains are zero, and the device-0 resource interval is [1,2] in both classes. With no retained predicate the all-high mechanism forbids full operation, while low-resource mechanisms make its omission strictly suboptimal; the zero-cost representation fails. Thus the positive-cost minimum is one count predicate. This independent analytical argument explains the large-instance results.

| N | Original count | Count-only outer count | Outer checks | Inner proposed actions | Peak candidate separation states | Local elapsed seconds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 16 | 70 | 2 | 4 | 34 | 0.007 |
| 12 | 64 | 924 | 2 | 4 | 69 | 0.014 |
| 16 | 256 | 12,870 | 2 | 4 | 116 | 0.026 |
| 24 | 4,096 | 2,704,156 | 2 | 4 | 246 | 0.092 |
| 32 | 65,536 | 601,080,390 | 2 | 4 | 424 | 0.188 |

Counts are computed by exact DP; the outer count is also the binomial coefficient choose(N,N/2). There is no enumeration of these world sets. Elapsed times are descriptive single local runs including menu derivation, original floor verification, original response extrema and outer selection, and excluding the final printed count recomputation. The peak-state statistic is the maximum retained table size of a single candidate contract separation call, not all construction tables, working memory, or a guarantee on the profile count. The algorithm stores witness tuples, factor tables and caches as well. These timings are not a measured speedup over an optimized alternative. The 32-device example is a structurally easy case, intentionally showing separation between relation cardinality and computational interface complexity. The binding cases are a more meaningful economic test.

## 7. Reproduction, gaps and next steps

Run:

    python docs/verify-factored-refinement.py

Final executed source blob: 638e7c566e93d54b2cd73b664821a6af101557eb. All assertions passed. The new script is included in [verify-all.py](verify-all.py). Earlier scripts were not rerun as part of this stage; their prior regression record remains in [research audit](research-audit.md).

This work closes the specific explicit-expansion dependency of the earlier small predicate-refinement reference for this structured class. It does not discover arbitrary factor scopes, solve continuous/nonlinear or dynamic networks, provide a measured lifecycle optimum, or eliminate exponential worst-case master or profile search. The same physical assumptions are shared by the verification baselines, so this is not independent engineering validation. The user-facing scientific contract uses separate query-dependent decisions and unrestricted scalar target estimates, not a changing coherent answer domain.

Highest-value next research: (1) derive independently justified scopes and candidate aggregate statistics from actual heterogeneous evidence, testing omitted mechanisms and alternative measurement assumptions; (2) implement independently replayable proof transcripts (factor support certificates, conflict infeasibility proofs, outer-master cost lower bounds) and compare to a symmetry-aware scenario MILP, optimized core-guided master and existing scenario reduction methods; (3) extend structured elimination to multiple resources and shared regimes from P23, adaptive variable ordering/width-limited certified relaxations, and joint profile tuples; (4) quantify performance under binding heterogeneous networks as width, budget and profile multiplicity increase, including negative cases and full resource costs; (5) combine with prospective acquisition and dynamic information-state updates, then independently validated physical data. Do not extrapolate the symmetric timing curve to heterogeneous instances or infer real-world truth from exact internal optimization.

## Measurement and paired-response extensions

[Constructive theory XIII](measurement-certification.md) extends the maintained relation to a union of factors compiled directly from bounded-error synthetic sensor equations with a shared bias. It independently checks support counts, conflict-derived cost lower bounds, decision certificates and paired extrema. It also gives rounded-reward profile grouping with true envelopes and actual witnesses, exact at unit integer grid. This addresses the specific measurement-input, replay and profile-state gaps without assuming general tractability. Independently justified sensor scopes and errors, formal proof logging and integrated adaptive refinement remain open.

## Critical resource comparison: exact factor baseline

[Critical review](critical-review.md) and [verify-interface-cost-audit.py](verify-interface-cost-audit.py) compare the symmetric all-operating candidate at q=0,1 using the original exact pair-factor relation versus the count-only sufficient outer class. The peak scalar regret DP entry counts are 23 vs 34 (N=8), 47 vs 116 (N=16), and 95 vs 424 (N=32), respectively; both have zero regret. The lower declared predicate-cost design is **not** cheaper on this interface metric. The large-world example establishes nonenumerative structured reasoning, not a computational advantage over the already factored exact baseline. The test concerns one candidate/query, not total memory or synthesis cost. All future measured comparisons must include this exact structured baseline.

## Variable-order sensitivity

[verify-order-audit.py](verify-order-audit.py) and [follow-up audit](critical-review-followup.md) show that relabeling the same complementary-pair relation changes N=20 peak scalar regret states from 59 (adjacent order, width 1) to 16,374 (crossing order, width 10); the sufficient count-only outer relation has 175. Thus neither number of predicates, number of worlds, nor frontier width without numeric statistic dimensions suffices as a resource proxy. Compare reasonable variable orderings, exact factorization, and full workload costs. This is not a general peak-memory or runtime comparison.

## December 13 input-domain audit

[Current assurance audit](current-assurance-audit.md) reproduces invalid-scope, invalid-pin, undefined-kind and duplicate-pin failures in the original scalar frontier interface. The implementation now validates declared domains and materializes factor iterators. [verify-frontier-domain.py](verify-frontier-domain.py) passed 3,328 comparisons with exhaustive enumeration using the matched extracted patched oracle functions; complete post-patch module and dependent regression execution remain pending. These implementation defects are not counterexamples to P26 within its mathematical assumptions.

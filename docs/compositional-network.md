# Constructive theory IX: compositional network interfaces and measured resource comparisons

[Canonical theory](canonical-theory.md) · [Research synthesis](research-synthesis.md) · [Executable network reference](verify-network.py)

**Status (2026-12-12):** restricted exact compositional results and a synthetic scalable static network benchmark, with measured serialization and runtime comparisons. This is progress on G1–G3, G5–G7, not a general dynamic or continuous solver, an empirically calibrated device model, or a publication-priority claim.

## 1. Conditional product uncertainty and shared physical constraints

Let N modules have finite local mechanisms s_i, local feasible actions X_i(k,s_i), nonnegative integer resource consumption r_i(k,s_i,a_i), and additive reward f_i(k,s_i,a_i;q) for known query q. Use maximization conventions (equivalent to minimizing negative reward). Assume a zero-resource comparator action exists in every local mechanism, so all at-most-budget local value profiles are finite. A shared regime k may affect local mechanisms, capacities, rewards and resources. Given evidence I, assume the joint compatible class has the exact finite representation

$$
U(I)=\bigcup_{k\in K(I)}\{k\}\times\prod_{i=1}^N U_{ki}(I).
$$

Every retained conditional factor is nonempty; a completely empty class is inconsistent. This is a set-product assumption conditional on k, not stochastic independence. Evidence with additional cross-module restrictions may invalidate it; retain a richer separator or explicitly account for an outer relaxation. The shared resource constraint is

$$
\sum_i r_i(k,s_i,a_i)\le B_k,
$$

where B_k is a nonnegative integer. All other hard constraints are local. The observer sees q and I, not k or s_i unless identified by evidence. The implemented a must be common feasible. The oracle knows the mechanism, with the same physical constraints. This is a static reference: no adaptive recourse or hidden information is granted.

## 2. Proposition 21: exact compositional feasibility and regret

For each retained k define the local common set $X_{ki}^{\cap}=\bigcap_{s_i\in U_{ki}}X_i(k,s_i)$ and local worst resource $\bar r_{ki}(a_i)=\max_{s_i\in U_{ki}}r_i(k,s_i,a_i)$. The exact common feasible actions are those with

$$
a_i\in X_{ki}^{\cap}\quad\forall k,i,\qquad
\sum_i\bar r_{ki}(a_i)\le B_k\quad\forall k.
$$

Necessity and sufficiency follow because the conditional product contains all simultaneous choices of local mechanisms, including each maximizer of consumption. Taking the maximum separately *across* different regimes would not in general be exact.

For a common-feasible a define the local regret interface at integer comparator budget z:

$$
D_{ki}(a_i,z)=
\max_{s_i\in U_{ki}}
\max_{\substack{b_i\in X_i(k,s_i)\\r_i(k,s_i,b_i)\le z}}
\left[f_i(k,s_i,b_i;q)-f_i(k,s_i,a_i;q)\right].
$$

Keep the same local mechanism in both reward terms. Define at-most-budget max-plus convolution by

$$
(P\star Q)(B)=\max_{0\le z\le B}\{P(B-z)+Q(z)\}.
$$

The exact worst regret of the implemented action is

$$
\boxed{R(a;q)=\max_{k\in K(I)}(D_{k1}(a_1,\cdot)\star\cdots\star D_{kN}(a_N,\cdot))(B_k).}
$$

**Proof.** Expand regret as a maximum over k, conditional joint mechanisms and a feasible oracle comparator b. For each fixed k and budget allocation z_i with sum at most B_k, conditional product structure allows each local mechanism/comparator pair to be chosen independently while using its own unchanged mechanism in both terms. The maximum is the sum of the local interface values. Every feasible global comparator gives an admissible allocation (its actual resource uses), so its regret is bounded above by the convolution. Conversely, choosing local maximizing pairs for a maximizing allocation gives a joint admissible mechanism and feasible comparator, attaining that value. Taking the maximum across k proves equality. QED.

The proof removes global mechanism enumeration from candidate regret evaluation without decoupling the shared physical resource constraint or switching regimes between implemented and comparator terms. Local regret entries may be negative; do not clamp them to zero separately. The complete regret is nonnegative for a common-feasible candidate.

For one common feasible action, after constructing local profiles, direct convolution costs O(|K| N B_max^2) elementary max/add operations. If the ith profile saturates by a resource limit L_i, allocate at most L_i to it (the prefix profile is nondecreasing), giving O(sum over k,i of B_k min(B_k,L_i)) operations. This is pseudopolynomial in numerical capacities, not polynomial in their binary encoding. For several resources use a vector budget and multidimensional convolution, with product-of-grid-sizes complexity. The outer minimax action search can remain exponential; the implemented reference enumerates a finite common feasible action set, rather than claiming polynomial-time robust synthesis. Nonseparable flows, nonadditive rewards, and unrepresented cross-module dependencies require new interfaces, not blind application of this formula.

### Quantitative composition of approximate interfaces

Suppose each local interface has a certified upper approximation on the same budget domain,

$$
D_{ki}(a_i,z)\le \bar D_{ki}(a_i,z)\le D_{ki}(a_i,z)+\epsilon_{ki}
$$

uniformly over all candidate local actions and budgets. Monotonicity and additive shift equivariance of the convolution give

$$
R(a)\le \bar R(a)\le R(a)+\max_k\sum_i\epsilon_{ki}=R(a)+\eta.
$$

Proof: for every allocation the sum increases by between zero and its regime's sum of errors; maximization over allocations and regimes preserves the inequalities. Therefore on the *same exact common feasible set*, if a_hat minimizes the upper approximation and r_* is the exact minimax optimum,

$$
r_*\le R(\hat a)\le\bar r\le r_*+\eta,\qquad \bar r-\eta\le r_*.
$$

Any additional optimization error must be included. This is a modular fidelity allocation rule: local interface errors sum within a shared regime, not across unrelated regimes. It does not make a rounded profile automatically cheaper to store or evaluate, and it does not certify actual feasibility from an approximate resource model. Use exact common safety here; a conservative resource bound may restrict the action set, inducing separate architecture loss. The test rounds integer profile values upward to multiples of three, giving epsilon<=2 per module and a verified uniform gap <=2N. Rounding supports an explicit error budget, but no resource advantage from this rounding is demonstrated.

## 3. Proposition 22: paired economic responses via sets of value profiles

The local oracle budget profile of a *fixed* local mechanism is

$$
P_{ki,s_i}(z)=\max_{b_i\in X_i(k,s_i),\ r_i(k,s_i,b_i)\le z}f_i(k,s_i,b_i;q).
$$

For each regime, start with the singleton set containing the identically zero prefix profile, and recursively form

$$
\mathcal P_{k,j}=
\{P\star P_{kj,s_j}:P\in\mathcal P_{k,j-1},\ s_j\in U_{kj}\}.
$$

Store distinct profiles only, on the whole required capacity domain. The resulting union across regimes, retaining regime labels if needed by later queries, is exactly the set of possible system-informed optimized reward curves. This follows by induction using the same resource allocation argument as Proposition 21 and the conditional product of local mechanisms. Two identical intermediate profiles admit identical sets of subsequent profiles when the remaining factors are the same; thus deduplication is exact.

For a capacity expansion from B to B+1, the exact identified set of paired optimized gains is

$$
\{P(B+1)-P(B):P\in\mathcal P_N\}.
$$

Both evaluations use one curve belonging to a single global mechanism. Subtracting marginal envelopes independently is generally only an outer interval, and may give an impossible negative benefit from a monotone capacity expansion.

This is an exact response-specific representation, not a full physical system model. If the query contract needs several objective weights or interventions jointly, propagate tuples of profiles from each *same local mechanism* (and any required physical probe, observation or regime labels) before merging. Separately computed marginal profile sets do not establish their joint compatibility. The number of distinct profiles can be exponential. No universal compression or complexity guarantee is claimed.

Related established literature: Igor Averbakh, [Minmax regret linear resource allocation problems](https://www.sciencedirect.com/science/article/abs/pii/S0167637703000919); [Min–max and min–max regret versions of combinatorial optimization problems: A survey](https://www.sciencedirect.com/science/article/pii/S0377221708007625); [A Dynamic Programming Approach for a Class of Robust Optimization Problems](https://doi.org/10.1137/15M1007070); and classical multiple-choice knapsack dynamic programming. The factorization uses standard separable resource allocation, max-plus convolution and conditional-product reasoning. A full comparison to existing robust knapsack algorithms and graphical-model elimination methods is required before asserting originality. The particular integration here is exact physical feasibility, same-mechanism regret, paired value-curve preservation and evidence-dependent composition.

## 4. Integrated scalable synthetic benchmark

Use even N in {2,4,6,8,10}. Each device has local action a_i in {0,1,2}; the shared capacity is B=N+1. There are two common regimes k=0,1. In regime 0, the first half of the devices have resource coefficient r=1 and output coefficient g=4+t, and the second half have r=2 and g=2+t; regime 1 reverses the halves. Local type t is 0 or 1 independently in the *set-product* sense within each regime. The same regime and local types persist for baseline and intervention. Consumption is r_i a_i, output g_i a_i, and the reward is

$$
f_i(a_i;p)=[(3-p)g_i-p r_i]a_i,\qquad p\in\{0,1,2\}.
$$

These are normalized discrete physical and valuation quantities, not calibrated engineering efficiencies or actual prices. The capacity expansion B to B+1 changes only the shared resource limit. The local action domain is discrete by definition, not a numerical approximation of continuous hardware. With no evidence there are 2*2^N distinct global mechanisms. The local factors and regime labels preserve them exactly.

### Joint evidence and prospective sensor selection

A local type measurement reports y_i=t_i+k; the shared unknown offset is tied to the physical regime in this deliberately stipulated example. Observing y_i=0 identifies k=0, y_i=2 identifies k=1, and y_i=1 alone is ambiguous. Filtering within each k retains a conditional product. A simultaneous y_0=0 and y_1=2 is inconsistent, detected as an empty regime set. An additional diagnostic reveals k exactly, costing two assumed units; each local measurement costs one assumed unit. All tests are nondisruptive and exact as specified (the shared offset is not independent measurement noise).

For N=4 and B=5, enumerate all 32 subsets of the four local measurements and the regime diagnostic, all realizable outcomes, and all three weights. Evaluate the worst conditional optimal regret, physical radius of resource consumption at a safe unit probe at device 0, and scalar paired capacity-gain radius. Answers are separate scalar estimates and common actions, not necessarily one nominal mechanism.

| Measurements | Assumed acquisition cost | Prospective regret | Physical radius | Economic radius |
| --- | ---: | ---: | ---: | ---: |
| None | 0 | 33 | 1/2 | 3/2 |
| Device 0 | 1 | 33 | 1/2 | 3/2 |
| Devices 0 and 2 | 2 | 27 | 1/2 | 3/2 |
| All local | 4 | 24 | 1/2 | 3/2 |
| Regime only | 2 | 0 | 0 | 3/2 |
| All local and regime | 6 | 0 | 0 | 0 |

The regime diagnostic alone suffices for an oracle-optimal operating action at every tested weight and every compatible local type in this symmetric library. This is an example-specific ordering of reward/resource opportunities, not a general theorem. It does not identify the magnitude of the capacity expansion gain. A complete local observation vector of all ones remains compatible with both regimes; acquiring all local tests without the regime diagnostic cannot achieve exact physical resource identification. Across the full menu the least cost for tolerances (24,1/2,3/2) or (24,0,3/2) is 2 (regime only), and for (0,0,0) it is 6 (all tests). No lifecycle-cost optimum is asserted.

### Exact decision and paired-response results

All candidates were compared between full-world evaluation and the compositional algorithm for N=2,4,6,8 at each of three weights, plus five evidence cases at N=4. In the N<=4 cases the common feasible sets and all oracle capacity values were additionally compared to exhaustive local-action enumeration, independent of the convolution. The larger timing cases also compare every candidate between implementations. All assertions passed.

| N | Worlds | Common actions | Exact minimax regret p=0,1,2 |
| ---: | ---: | ---: | --- |
| 2 | 8 | 4 | 9, 7, 5 |
| 4 | 32 | 27 | 33, 23, 11 |
| 6 | 128 | 156 | 48, 32, 16 |
| 8 | 512 | 1151 | 57, 39, 21 |

For N=8 the 512 worlds yield only ten distinct oracle curves at p=0 and p=1, and five at p=2. For every listed N, the exact paired gain intervals are [6,9], [2,4], [0,0] at the respective weights. For N=8 the independently subtracted value-envelope intervals are [-18,33], [-14,20], [-8,8], respectively. Even the sign of the true nonnegative gain is obscured by independent subtraction.

The script also finds two mechanisms with identical complete oracle curves at all three weights but different output at a fixed device-0 probe. Hence even retaining all these value curves is not sufficient for the complete physical query family. This illustrates the distinction between value-specific, physical-behavior and future-learning representations.

For upward rounding to multiples of three, at N=8 the exact regret / rounded upper optimum / actual regret of the upper-optimal action are (57,57,57), (39,42,39), and (21,24,24) for p=0,1,2. Every candidate satisfies the uniform 2N bound. The third case demonstrates actual decision degradation due to the approximate interface, whereas the second has only certificate inflation for the selected action.

## 5. What is lost when shared uncertainty is rectangularized?

Replace the conditional regime mixture by the product of each device's unconditional marginal mechanism set. All local possibilities are retained, but arbitrary global combinations become possible. This expands the maintained class from 32 to 256 distinct tuples for N=4. Exact common feasibility falls from 27 actions to 15.

| Weight | Original joint optimum | Actual regret of rectangle-optimal action on original class | Outer rectangle optimum |
| ---: | ---: | ---: | ---: |
| 0 | 33 | 48 | 54 |
| 1 | 23 | 32 | 34 |
| 2 | 11 | 12 | 15 |

For p=0 the actual decision loss is 15 and the additional evaluation conservatism is 6. The exact conditional factorization avoids both without retaining every global tuple explicitly. This demonstrates why preserving the separator k is essential to the certificate.

A deliberately omitted regime sets r=2 for all devices and g=2 for the stress witness. Twelve of the original 27 common-safe actions violate the shared capacity in that regime, including (0,1,0,2), whose consumption is 6 rather than the limit 5. Every violating action is excluded by the rectangular class. This does not prove rectangularization is always empirically safer; it happens to include the omitted regime here. It establishes that exact factorization is only exact for the maintained class, and that a wider class can provide genuine protection against a specified omission at an operational price. Counts of actions are not probabilities. The withheld regime and observation model are synthetic; real coverage requires independent evidence.

## 6. Measured computational comparison

The optional timing mode compares exactly the same workload: for p=1, evaluate the regret vector for every already-constructed common-feasible candidate, including method-specific construction of oracle/interface tables. Candidate-list generation and evidence selection are outside the timing; no persistent cache across repetitions. Full-world Python enumerates all mechanisms and precomputes their oracle values. The stronger NumPy full-world baseline additionally caches identical oracle prefixes and evaluates regret by integer matrix products in batches of 1024 candidates. The factorized Python method caches candidate prefixes. The batched factorized NumPy implementation convolves local profiles for 1024 candidates at a time, without global mechanism expansion. Exact integer values are small enough for int64 throughout the tested sizes; the arbitrary-precision Python reference is used for core regressions.

Environment: Python 3.13.5, NumPy 2.3.5, Linux x86_64. Three repetitions per method, median wall time from perf_counter, sequential measurement in one local run. These are descriptive microbenchmarks, not a statistically established performance law.

| N | Worlds | Common actions | Full-world Python ms | Full-world NumPy ms | Factored Python ms | Factored NumPy ms |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 32 | 27 | 1.095 | 0.724 | 1.409 | 1.247 |
| 6 | 128 | 156 | 14.567 | 2.325 | 4.758 | 2.866 |
| 8 | 512 | 1151 | 350.806 | 16.456 | 26.763 | 7.700 |
| 10 | 2048 | 7803 | not timed | 196.071 | 216.419 | 29.574 |

The batched compositional implementation is slower than the strong full-world baseline at N=4 and N=6, faster by about 2.14x at N=8 and 6.63x at N=10. The unvectorized factored Python algorithm does not beat the strong baseline at N=10. Thus the benefit depends on both structural representation and implementation. At N=10 the largest direct matrix block contains 2048*1024 entries; the corresponding factorized per-regime budget state contains 1024*12 entries, excluding temporaries and other tables. These are array dimensions, not measured peak memory.

The actual serialized uncertainty objects were measured using pickle protocol 5, with the same local tuple values and shared references preserved by the serializer. The full-world object is the explicit tuple of mechanism tuples; the factor object includes regime labels and local alternatives. In this benchmark the explicit world tuple also determines regime by its resource pattern. Neither measurement includes the decoder, candidate actions, caches, execution code, certificates or maintenance costs.

| N | Explicit worlds bytes | Conditional factors bytes |
| ---: | ---: | ---: |
| 4 | 463 | 172 |
| 6 | 2079 | 244 |
| 8 | 16031 | 316 |
| 10 | 81094 | 388 |

The N=10 factor payload is about 209 times smaller (99.52% less serialized data). This is a measured comparison of two specified lossless encodings, not minimum bit complexity or actual total memory. A full-world baseline exploiting symmetry or a different exact compressed encoding may perform better than explicit enumeration; the experiment does not compare against all state-of-the-art robust resource allocation solvers.

## 7. Validation, integration and open problems

Run from the root:

    python docs/verify-network.py
    python docs/verify-network.py --timing

The core requires only standard-library Python; the timing mode additionally needs NumPy. Both were run through the timing invocation with all assertions passing. The committed script blob is d3588a6955e410c46a198e5cff09f51a611de490, matching the locally executed source byte-for-byte. The core compares every candidate and every paired curve against full enumeration for the specified cases, checks exact small-instance oracle and feasibility by brute force, verifies the approximation inequalities, enumerates 32 prospective sensor designs, tests an inconsistency and an omitted regime, and verifies the vectorized outputs in the optional timing mode. This is internal reproducibility and proof-supported exact finite arithmetic, not external empirical validation.

**Next research gates:** (1) implement separator discovery from actual joint evidence instead of stipulating the conditional product; quantify complexity in separator size/graph width and check exact or sound factorization; (2) extend local interfaces to multiple resources, network flows and continuous uncertain physical coefficients using verified envelopes and common lifting; (3) solve outer minimax search without enumerating all common actions, comparing strong robust knapsack and decomposition baselines; (4) preserve jointly indexed physical/observation and value-profile signatures across interventions and objectives; (5) extend the static composition to dynamic state and observation interfaces, preserving information timing and persistent dependence; (6) measure complete construction, storage, query, certificate and maintenance resources under fixed workload, with repeated timing/memory comparisons and actual sensor calibration and independent coverage tests.

The substantive result is that exact shared-regime retention plus local budget interfaces can yield simultaneously sound physical feasibility, exact regret, exact paired economic responses and measured storage/computation benefits in a specific constrained network. The evidence model, local additive structure, single shared resource, discrete actions and synthetic calibration remain restrictive. No universal compositional theorem for arbitrary coupled physical systems or measured lifecycle advantage is established.

## Aggregate-dependent extension and task-directed refinement

[Network sweep](network-sweep.md) extends the exact conditional-product separator to additive evidence restrictions and multiple integer resource constraints, and records heterogeneous, prospective, misspecification, joint response and stronger explicit-scenario MILP experiments. [Task-directed refinement](task-directed-refinement.md) constructs minimum declared-cost outer predicate selections for a fixed scientific contract and distinguishes task-sufficiency from exact reconstruction. The new small reference still expands the base relation; the next step is a factored conflict oracle. See [refinement literature](refinement-literature.md) for nearest precedents and baseline obligations.

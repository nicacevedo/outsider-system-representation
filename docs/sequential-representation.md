# Constructive theory VII: adaptive scientific capability, learning quotients and safe approximation

[Canonical theory](canonical-theory.md) · [Prospective design](prospective-design.md) · [Research audit](research-audit.md) · [Exact sequential solver](verify-sequential.py) · [Closure checks](verify-closure.py)

**Status (2026-12-12):** exact finite reference and conditional theoretical extensions of G1–G4. This is a synthetic controlled example, not a general continuous dynamic solver, a measured resource saving or a claim of research priority. The new contribution is the integrated comparison of scientific contracts, adaptive acquisition, history compression, commitment deadlines and conservative approximation.

## 1. Exact sequential problem: preserve what matters for future decisions and learning

Let a finite hidden augmented state consist of the persistent physical mechanism, latent observation quantities (such as shared instrument bias), and any physical/accumulated-cost state needed to interpret future queries. Let $V(h)$ be the set of states compatible with a realizable observable history $h$. An experiment is an information-gathering action; a physical action can also generate observations and change the augmented state. A safe action must be permitted in every currently compatible state and history. The observer cannot use the latent mechanism label.

For a permitted action $e$, define the labeled transition relation $T_e(s,y,s')$ and update

$$
F(V,e,y)=\{s':\exists s\in V,\ T_e(s,y,s')\}.
$$

For nondisruptive tests of a fixed mechanism, $s'=s$ and this is just filtering. Fixed shared error variables remain part of the same state throughout the experiment; they cannot be independently redrawn. If additional bounded disturbances have restrictions across time, augment state to retain those restrictions. All history-dependent admissibility, time, accumulated physical consequences and regret comparator values must be captured in the state or retained observable bookkeeping $R$. Do not assume a projected physical posterior alone is Markov.

An exact terminal query contract is a downward-closed property of the compatible set, at fixed observable context: there exists one common jointly admissible answer meeting every hard constraint and tolerance in every compatible state. For a policy query this includes implementable actions and regret against the explicitly chosen system-informed oracle. For point estimates it includes each target error (or a joint coherence constraint if required). The existential choice is made after the observations and before the hidden state is revealed. Empty compatible sets signal inconsistency; they are not accepted terminal states.

### Proposition 15: exact finite sequential design with commitment and stopping

Assume a finite acyclic horizon (or an explicit remaining-step counter), finite actions and observation labels, nonnegative observed deterministic transition costs, and a state $(V,R)$ sufficient for the terminal contract, allowed actions, transition labels, costs and updated bookkeeping. Allow a zero-cost stop iff the terminal contract is satisfied. For every other action let $R'(R,e,y)$ be its observable bookkeeping update. Then the minimum worst-case remaining acquisition/operation cost is

$$
D(V,R)=
\begin{cases}
0 & \text{if the terminal contract holds},\\
\displaystyle\min_{e\in E(V,R)}
\max_{y:F(V,e,y)\ne\varnothing}
\{c(R,e,y)+D(F(V,e,y),R'(R,e,y))\}
& \text{otherwise}.
\end{cases}
$$

The value is $+\infty$ if no continuation is available and the terminal contract is not met. This formula assumes no future cost is compulsory after valid stopping. Other terminal costs can be inserted as another competing action. An irreversible physical commitment can be encoded as an action with one observation label, a bookkeeping update, and its specified physical transition. A deadline restricts its admissible timing. If costs are hidden-state-dependent, do not add independent worst stage costs: retain accrued cost in the augmented state and impose a terminal total-cost contract, or use a correct path-dependent formulation.

**Proof.** Induct on the finite remaining horizon. An admissible deterministic strategy either validly stops or takes one common action. Each possible observation admits a separate continuation, but that continuation must be feasible for all its compatible states. Thus the least worst cost for a chosen action is the maximum of the observation-specific costs plus their optimal continuations. Minimization over common actions proves the recursion and yields a nonanticipative decision tree. Filtering or exact transition propagation makes every branch realizable from some persistent initial state and admissible disturbances; no independent switching of the mechanism is used. QED.

This is a robust finite decision-tree dynamic program. It specializes established decision-region determination and decision-dependent information discovery to the joint physical/economic contract. It does not establish a scalable or polynomial-time solution. Compare [Javdani et al. (2014), Near Optimal Bayesian Active Learning for Decision Making](https://proceedings.mlr.press/v33/javdani14.html), and [Vayanos, Georghiou & Yu, Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160), Management Science 72(2), 1509–1528 (2026 issue; online 2025). Bayesian expected-cost and deterministic worst-cost objectives differ.

## 2. Exact continuation quotient and finite implementation

Implement Proposition 14 by backward partition refinement of the full history tree. At the terminal depth label histories by their declared current scientific signature. At earlier depths assign a canonical key

$$
\left(S(h),\ \big(e,\ c_e,\ (y,[h\cdot(e,y)])_{y\in O(h,e)}\big)_{e\in E(h)}\right).
$$

Here $[h\cdot(e,y)]$ is the already-computed next-depth equivalence class; costs may be indexed by observation when needed. Observable action identities and possible observation labels are preserved. Histories with the same key are in one class. Include remaining horizon and any additional required bookkeeping in the depth or signature. This is the coarsest partition at each depth for this specified exact continuation interface, not necessarily the coarsest quotient preserving one chosen policy or one optimal value.

The terminal contract can be evaluated using the signature alone. The exact DP value in Proposition 15 is the same on every class by induction, because the action, cost and observation-successor interfaces agree. A policy synthesized on the quotient can be implemented by updating its class on the actual observation. No hidden successor label is required. The finite script independently computes DP values at every full history and every quotient class and verifies equality for four contracts.

The method is closely connected to finite automaton/state equivalence and information states. For stochastic planning, see [Subramanian, Sinha, Seraj & Mahajan (2022), Approximate Information State for Approximate Planning and Reinforcement Learning in Partially Observed Systems](https://www.jmlr.org/papers/v23/20-1165.html). Their distributional and expected-value setting is not the same as a deterministic set-valued hard-feasibility contract. An exact support-preserving quotient cannot be taken as an exact probability-preserving quotient without additional assumptions.

## 3. Synthetic reference system and exact query contract

Two devices have discrete local actions $a_i\in\{0,1,2\}$, shared capacity $B\in\{2,3,4\}$ and unknown effectiveness orientation $k\in\{0,1\}$. The action set is $a_1+a_2\le B$. Physical outcomes and objectives are

$$
Y_k(a)=(a_1+a_2,\ 8-g_k^\top a),\quad
g_0=(3,1),\ g_1=(1,3),
$$

$$
J_k(a;p)=pY_1+(1-p)Y_2,\quad p\in\{0,1/4,1/2\}.
$$

The weights are a finite query menu in this implementation. The outcomes are nonnegative. The observer's terminal contract contains common-feasible minimax regret (maximum across the three weights, with an action chosen after the weight is specified); the scalar emissions effect of probe (1,0), always feasible; and the paired system-informed optimized cost gain from increasing shared capacity to four. The latter is evaluated at each weight, never by pooling distinct weights when constructing an interval. The physical and economic error radii are half the widths of their identified scalar ranges, with independent point estimates permitted. An interval midpoint need not correspond to a real mechanism. The maintained joint physical signature is the set of compatible (k,B) pairs.

There is a fixed shared measurement bias $b\in\{0,1\}$, giving 12 initially plausible augmented worlds $(k,B,b)$. No probability distribution over worlds is assumed. Each test can be acquired once; it is nondisruptive and physically admissible in every world by assumption. The local diagnostic is informative only when it is installed on the high-effectiveness device. This observation mechanism is deliberately stipulated to create an informative adaptive choice; it is not an empirical sensor specification.

| Test | Observation | Illustrative acquisition cost |
| --- | --- | ---: |
| K | Exact k | 1 |
| C0 | B+b if k=0, otherwise the inactive symbol -1 | 3 |
| C1 | B+b if k=1, otherwise -1 | 3 |
| R | Exact shared bias b | 1 |

The choice of local diagnostic changes the observation map. The same bias is used in every observation. The exact scalar reference can calibrate the capacity diagnostic; the reference alone contains no information about k or B. All test costs are known and additive. The benchmark's physical actions are integer by definition, not a claimed numerical approximation of continuous equipment.

### 3.1 Adaptive versus fixed acquisition

Evaluate every nonadaptive subset (16 subsets), every realizable outcome, and the DP over all adaptive histories. At every leaf the solver enumerates common feasible actions and system-informed oracle values exactly using rational arithmetic. It verifies the selected adaptive policy for each of the 12 initial worlds, without interpreting the count as a probability.

| Tolerances (regret, physical radius, economic radius) | Minimum fixed subset | Fixed cost | Adaptive worst cost |
| --- | --- | ---: | ---: |
| (0,0,0) | C0+C1+R | 7 | 5 |
| (1,0,1/2) | C0+C1 | 6 | 4 |
| (2,1,1) | K | 1 | 1 |
| (1/2,0,0) | C0+C1+R | 7 | 5 |

For the exact contract the adaptive policy first measures K, then the active diagnostic Ck. If the resulting measurement is 2 or 5, capacity is already identified. If it is 3 or 4, acquire R and recover $B=m-b$. Four of the twelve worlds stop at cost four, and the other eight at five. The worst-case cost is five, a reduction of 2/7 relative to the best fixed subset. This cost comparison is exact **within this specified menu** and under the assumed costs. It does not claim that actual engineering measurement costs have this structure.

An exact nonadaptive design must resolve B in both orientations and resolve ambiguous bias. Both local diagnostics and the reference are therefore needed; their inactive labels already identify k so K is redundant. The adaptive design instead exploits k to choose the single relevant diagnostic. It also avoids calibration where the observed endpoint determines capacity. Adaptive advantage need not occur for every contract; the loose contract has identical costs.

### 3.2 Irreversible commitment deadline

To isolate timing, take operating weight p=0, require zero regret and exact physical and economic answers, and let the first device's action be committed irreversibly before a deadline of d acquired tests. After committing, the remaining tests may still be acquired and the second action is chosen at stopping. The commitment is safe if a1<=B in every currently compatible world (always true for the local domain here). It does not generate an extra observation, change sensor cost or alter the mechanism. The oracle knows k,B before acting under the same physical constraints; perfect information allows the same ordered final optimum. This is a separate experiment from the three-weight adaptive benchmark.

The DP state now includes the committed value (or an uncommitted flag) and the remaining test menu. It considers both experiment choices and the irreversible commitment. The final contract must use that fixed a1; it cannot retroactively revise it. Exact results:

| Maximum tests before committing a1 | Minimum worst acquisition cost | Result |
| ---: | ---: | --- |
| 0 | infinite | No sufficient policy |
| 1 | infinite | No sufficient policy |
| 2 | 7 | Sufficient adaptive policy exists |
| 3 | 5 | Sufficient adaptive policy exists |
| 4 | 5 | No further improvement |

With deadline two, an optimal policy begins with C1. When the label is inactive, orientation 0 is known and a1=2 is optimal for all capacities; subsequent measurements can identify B for the second action and scientific answers. When the label is active, resolving the bias if necessary identifies B before committing to the appropriate low-effectiveness first-device action. The optimal worst cost rises because the early diagnostic may be on the inactive device. The code verifies every realized path meets the deadline and the final exact contract. Infinite values are impossibility **within the stated finite action/test menu and deterministic policy class**, not universal impossibility of other experimental technologies. This shows that timing enters both the information floor and the resource optimum.

## 4. Quantified exact history compression

Generate the entire uncompressed tree of all allowable experiment orders and observations, even histories at which a particular optimal policy would already stop. Each depth retains a fixed remaining horizon. Compare three encodings:

- Current physical signature plus remaining test menu: exact for the immediate query family, but not necessarily for future evidence updates.
- Full augmented posterior plus menu: sufficient for the whole experiment process.
- Exact continuation quotient: the backward partition preserving the current physical signature, observation labels, available tests, costs and successor classes.

| Depth | Full histories | Current signature + menu | Augmented posterior + menu | Continuation quotient |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 14 | 13 | 14 | 14 |
| 2 | 76 | 28 | 38 | 32 |
| 3 | 216 | 22 | 36 | 24 |
| 4 | 288 | 6 | 12 | 6 |
| Total | 595 | 70 | 101 | 77 |

The coarsest exact continuation quotient has 77 classes, versus 595 uncompressed history nodes and 101 augmented posterior states (counted across depths). This is an 87.1% reduction in node count from the full tree, **not** a measured memory or runtime reduction: transition table storage and quotient construction must also be counted. The 70-class summary is smaller but invalid for exact future learning. For example, R=0 and R=1 leave the same physical signature and remaining menu. Yet the same subsequent C0=3 observation identifies respectively (k,B)=(0,3) and (0,2). Thus no deterministic update from that current physical signature alone can reproduce both.

The code independently compares all 595 full-history values with quotient values for each of four contracts (2,380 equalities). Infinite costs agree as well. Coarseness is relative to exact physical signature and full available continuation interface; preserving just one contract's feasibility or an optimal policy could allow further merging. The code computes equivalence classes and class-based value recursion, but is not a general serialized quotient package or a scalable minimization implementation.

## 5. Proposition 16: conservative approximate representations for sequential learning

Exact continuation equivalence may be costly. An approximate representation must not silently use inaccessible information when multiple true histories share a summary. One safe alternative is an explicitly maintained outer compatible set.

Let $C:2^{\mathfrak S}\to2^{\mathfrak S}$ be an extensive, isotone, idempotent closure operator, with $C(\varnothing)=\varnothing$. The last convention handles an impossible observation; for nonempty sets we require $V\subseteq C(V)$. Starting from $Z_0=C(V_0)$, define the implementable update on each realizable label:

$$
Z^+=C(F(Z,e,y)).
$$

Use the same observable bookkeeping as in the exact problem. Allow only actions safe for every state in $Z$ and accept terminal answers only if the contract holds over $Z$. Include all observation branches possible from $Z$, even if some are artificial because of compression. Assume safety and terminal acceptability are downward-closed under shrinking compatible sets at a fixed observable context, transitions are monotone in the set argument, and costs are observed with the same semantics as Proposition 15.

**Soundness.** By induction, the exact compatible set is contained in $Z$ at every realizable history: $V\subseteq Z$ implies $F(V,e,y)\subseteq F(Z,e,y)\subseteq C(F(Z,e,y))$. Therefore every common-safe action and every terminal answer certified over $Z$ is also valid over $V$. If a compressed-state DP finds a finite certified policy, it can be implemented on actual observations and its worst cost is bounded by its computed outer-tree cost. No hidden choice of a successor block is used.

In particular,

$$
D_{\rm exact}(V_0,R_0)\le D_C(C(V_0),R_0).
$$

The right-hand side is an upper bound on the best exact-information-state cost; it is not necessarily the minimum worst actual cost among all policies that use this summary, since the artificial branches may be unnecessarily restrictive. An infinite upper value means this conservative procedure cannot certify a sufficient policy, **not** that no exact sufficient policy exists. A finer closure $C_1(V)\subseteq C_2(V)$ for all V yields a weakly smaller computed robust cost when both are isotone and safety/terminal conditions are monotone as above; prove by induction on horizon comparing nested outer states, observation branches and common-safe menus. Idempotence aids repeated storage but extensivity and the transition inclusion carry the soundness argument.

This is the set-valued analogue of sound abstraction/abstract interpretation. See [Cousot & Cousot (1977), Abstract Interpretation: A Unified Lattice Model for Static Analysis of Programs by Construction or Approximation of Fixpoints](https://cs.nyu.edu/~pcousot/COUSOTpapers/POPL77.shtml). The basic inclusion argument is standard. Its application here distinguishes approximation conservatism, loss of learnability, physical safety and resource cost in a joint scientific contract. It does not give an approximation error rate or a complexity bound for a chosen closure.

### 5.1 Loss of information despite sound current physical predictions

Use two closures on nonempty sets of augmented worlds:

$$
C_{\rm rect}(V)=\operatorname{proj}_{k,B}V\times\operatorname{proj}_b V,
\qquad
C_{\rm forget}(V)=\operatorname{proj}_{k,B}V\times\{0,1\}.
$$

Both keep the exact current physical projection when applied once to V, but drop the dependency between physical mechanisms and instrument bias; the second additionally discards all information about bias. Successive outer updates may inflate even the physical projection. Each is extensive, isotone and idempotent on the finite universe. The implementation tests extensivity, idempotence, current physical projection and isotonicity via all single-world additions on all 4,095 nonempty subsets for each closure. Define both closures to return the empty set on an empty input; the solver only calls them on nonempty possible branches.

Recompute the DP on each closure, then independently replay any finite policy on all true worlds, checking exact-posterior containment and terminal adequacy. Results:

| Contract (regret, physical radius, economic radius) | Exact worst cost | Rectangular closure bound | Bias-forgetting closure bound |
| --- | ---: | ---: | ---: |
| (0,0,0) | 5 | 5 | infinite |
| (1,0,1/2) | 4 | 4 | 4 |
| (2,1,1) | 1 | 1 | 1 |
| (1/2,0,0) | 5 | 5 | infinite |

For the exact contract, the selected rectangular policy measures K, then calibrates R before the active capacity diagnostic. It pays five units in all twelve true worlds. The exact policy can instead measure capacity first and calibrate only if needed, paying four in four worlds and five in the other eight. Thus the rectangular closure happens to preserve the worst-cost optimum in this case but removes the cheaper realized paths of the chosen exact policy. Neither world counts nor path costs define an expected cost without a distribution. A complete bias-forgetting closure remains sound but loses the ability to certify the exact joint contract: calibration information is thrown away as soon as it is acquired.

This example establishes that an approximation which is exact for the current physical projection can be conservative or even unusable for future scientific queries. A valid approximate representation may reduce storage or complexity, but that has not been measured here; the appropriate next design problem is to select closure precision and future-observation interfaces jointly with acquisition strategy and actual resource costs.

## 6. Validation and reproducibility

Run from the repository root:

    python docs/verify-sequential.py
    python docs/verify-closure.py

Both require only the Python standard library. Both ran locally with all assertions passing, and the committed Git blob SHA-1 values match the locally executed files byte-for-byte:

| Script | Blob SHA-1 |
| --- | --- |
| verify-sequential.py | 0dd977a660e30747ec4636df5d6104115b4ac483 |
| verify-closure.py | 15ad490eea80f09bf903552cc2aa24f2e1033d56 |

The code enumerates 16 fixed sensor subsets per contract, 12 initial augmented worlds, 595 experiment histories, 77 exact continuation classes, four adaptive contracts, five commitment deadlines and two closures. Finite exact fractions are used for objective/loss calculations and integer costs; floating infinity is only an infeasible sentinel. The full history and quotient DPs are checked independently but share the same physical oracle and terminal loss functions. There is no claim of independent empirical validation. The synthetic local diagnostic, discrete capacity, exact orientation/reference measurements and costs were chosen for tractability and to isolate the phenomena.

## 7. Revised research gates

1. **G4 implementation:** generalize the finite solver from persistent-world filtering to physical transitions and action-dependent noisy observations, retaining latent state, safety, timing and accrued regret/cost without artificial stagewise independence. Include boundary cases where the projected posterior is not sufficient.
2. **G2/G4 approximate compression:** compare exact continuation equivalence, closures, and query-specific approximate information states. Develop two-sided bounds on best attainable cost/precision, distinguishing actual policy performance from outer-branch conservatism. Construct explicit finite representation tables and measure memory and construction cost, not just class counts.
3. **G1/G3 continuous extension:** combine the observation-cell theorem with certified partitioned regret separation and joint evidence graphs for continuously uncertain constraints. Use adaptive refinement and independently verified upper/lower bounds, reporting unresolved when exact closure/partition complexity is prohibitive.
4. **G5/G6 joint physical/economic dynamics:** use paired intervention effects and state-dependent scarcity in a coupled dynamic model, then derive physical and information interface guarantees for subsystem approximations. The existing benchmark's capacity gain is simple and deterministic; endogenous equilibrium and dynamic causal responses remain open.
5. **G7/G8 lifecycle and credibility:** compare actual measured construction/storage/solver/verification/measurement costs with direct robust, nonadaptive, full-history and approximate-policy baselines; independently justify physical coverage and observation bounds before claiming real-world validity.

The principal link established here is that exact scientific representation and exact learning representation are different optimization targets; adaptive acquisition and irreversible commitments make that difference operationally consequential. The next stage should quantify the price of approximate continuation and derive useful complexity bounds rather than add another umbrella definition.

## Dynamic approximation extension

[Constructive theory VIII](dynamic-approximation.md) separates the actual optimum of a fixed compressed controller architecture from its conservative outer Bellman certificate, with exact genuine-trajectory grouping and lower witnesses. It also introduces terminal directed-excess response bounds and artificial-branch accounting, and implements a physical storage example with evolving inventory and hidden cumulative cost. These extend the soundness result here without asserting general dynamic approximation rates.

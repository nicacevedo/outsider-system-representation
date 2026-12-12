# Constructive theory X: aggregate evidence, multi-resource separation and experimental sweep

[Canonical problem](canonical-theory.md) · [Research synthesis](research-synthesis.md) · [Compositional network](compositional-network.md) · [Task-directed refinement](task-directed-refinement.md)

**Status:** consolidation of the four previously committed sweep programs. Synthetic finite integer models; exact internal mathematical validation, not independent physical measurements. The current regression record is in [research audit](research-audit.md). The experiments are designed to test failures as well as successes.

## 1. Proposition 23 — exact separation with aggregate evidence

Extend the conditional-product class of Proposition 21. For each regime k let finite local mechanism sets S_ki, actions a_i in {0,1,2}, nonnegative integer resource vector r_i(s_i) in N^m, integer reward coefficient g_i(s_i), and nonnegative integer evidence statistic t_i(s_i) be given. For the common query, define

$$
U=\bigcup_k\{s:s_i\in S_{ki},\ L_k\le \sum_i t_i(s_i)\le U_k\}.
$$

Here the symbol U_k is an upper count limit, not the system class. The same construction works for an exact finite admissible score support if intermediate score states are retained. All zero actions are feasible, budgets B are nonnegative, and the objective is additive linear reward. A physical mechanism remains fixed between the implemented action and its oracle comparator.

For each resource j, common feasibility is equivalent to

$$
\max_{s\in U}\sum_i r_{ij}(s_i)a_i\le B_j.
$$

For a feasible action, worst regret is

$$
R(a)=\max_{s\in U,b\in\{0,1,2\}^N:\ \sum_i r_i(s_i)b_i\le B}
\sum_i g_i(s_i)(b_i-a_i).
$$

Compute this exactly in each regime by prefix states (c,z), where c is accumulated evidence score and z is accumulated comparator consumption. Initialize D_0(0,0)=0 and all other states to minus infinity. For every local type s_i and comparator action b_i, update

$$
D_i(c+t_i(s_i),z+r_i(s_i)b_i)
\leftarrow\max\{D_i(c+t_i(s_i),z+r_i(s_i)b_i),
D_{i-1}(c,z)+g_i(s_i)(b_i-a_i)\}.
$$

Discard states exceeding upper count and resource limits; all increments are nonnegative. At the end maximize over states with admissible count and resource vector and over regimes. The physical-resource separation is the same score DP with no comparator resource increments and local objective r_ij(s_i)a_i.

**Proof.** Induction on prefixes: each state stores the best partial objective among all assignments producing exactly its retained statistics. Two prefixes with the same state and regime have identical possible suffix assignments and suffix increments. Therefore only the largest partial objective is needed for the scalar maximum. Every complete admissible world/comparator is represented and every terminal path is admissible. Backtracking a maximizing prefix gives an actual world and comparator. Empty final states signal inconsistency, not zero regret.

For maximum count C and budget vector B, scalar separation has at most (C+1) times the product of (B_j+1) states per prefix and regime, times the local mechanism and comparator menu transition work. This is pseudopolynomial in numeric limits; vector evidence or resource counts can be expensive. The property depends on additive statistics and conditional local choices. It is not an arbitrary graphical-model elimination theorem. The program stores full witness tuples for transparency, so its actual storage/work includes tuple construction.

### Integer witness master

At incumbent integer upper bound U, solve a finite master for threshold U-1 using only previously discovered constraints. For a safety witness s add its actual resource row. For a regret witness (s,b) add

$$
-\sum_i g_i(s_i)a_i\le U-1-\sum_i g_i(s_i)b_i.
$$

Store the unshifted comparator reward so the row can be updated after an improved incumbent. Every sufficient action at the current threshold satisfies every row. If the exact master is infeasible, the incumbent is optimal. Otherwise separate the candidate exactly: an invalid candidate yields a new row excluding it at the threshold, and a valid candidate decreases the incumbent. Finite action domain, finite possible witness rows and nonnegative integer regret give finite termination. The zero action initializes a finite incumbent for the specified network. This is established constraint/scenario generation specialized to the exact aggregate-evidence separator. It avoids materializing every world and the full action list initially, but its exact depth-first threshold master remains exponential in the worst case. Symmetry restrictions are valid only for genuinely interchangeable modules in all retained regimes, with identical action domains and invariant contract.

## 2. Heterogeneous sweep and deliberate counterexamples

[verify-sweep.py](verify-sweep.py) uses seeds 1000 through 1011, N=3 through 6, two resources, local count contributions in {0,1}, independently generated integer resource and reward coefficients, and three count-band widths (0,1,N). The 36 cases share twelve libraries and are not independent statistical observations. Exact direct enumeration of worlds and actions is a verification baseline; selected candidate safety and regret values are also compared.

| Check | Result |
| --- | --- |
| Exact minimax optimum comparisons | 36/36 match |
| Candidate safety checks | 1,494 |
| Safe candidate regret checks | 147 |
| Nominal world optimum unsafe for some compatible mechanism | 31/36 |
| Master candidate trials | 258 total; maximum 17 |
| Count-only outer certificate increases | 2/36; mean 0.055556, max 1 |
| Actual regret of count-only policy increases | 0/36 |
| Full rectangle certificate increases | 33/36; mean 3.722222, max 14 |
| Actual regret of rectangle policy increases | 14/36; mean 1.75, max 9 |

The count-only outer model removes the aggregate evidence restriction while retaining shared modes. The full rectangle retains unconditional local marginal mechanisms. Both are valid outer classes relative to the maintained class, but they can exclude truly common-safe actions. Neither inclusion nor small decision loss implies exact joint physical inference. The nominal baseline optimizes for the first enumerated maintained world, not a statistically estimated best model.

A separate deliberately consequential family has exactly one high-consumption device (resource 2 instead of 1), N devices, first capacity N+1, second capacity N, all reward slopes 4. The action of one unit per device is common-safe and oracle-optimal in every world; regret is zero. With independent local marginals, safety restricts total action to floor((N+1)/2). For even N=4,6,8 the actual and certified rectangle-optimal regrets are 8,12,16. This directly refutes extrapolating the modest average count-deletion loss of the random sweep to all systems.

## 3. Evidence and coverage sweep

[verify-evidence-sweep.py](verify-evidence-sweep.py) uses four devices, two regimes, local types t_i in {0,1}, and a fixed bias b in {-1,0,1}. The aggregate sensor C returns sum(t_i)+b; R returns b exactly; K returns regime k exactly; L_i returns t_i+k. Local resource 1 depends on type and regime; resource 2 depends on regime; reward slope depends on both. Capacities (6,7), discrete actions 0,1,2. All sensors are stipulated nondisruptive. Costs C=2, R=1, K=2, each L_i=1 are assumed acquisition units, not measured costs.

All 128 subsets and 4,786 realizable observation cells were enumerated; 1,264 distinct modeled posteriors. For each cell, reconstruction is verified against the physical worlds generating that observation. The decision objective is regret for one reward, and three independent scalar target radii are evaluated (unit resource-1 coefficient and reward slope at device 0, paired optimized gain of first capacity +1).

| Design | Worst regret | Resource radius | Reward-coefficient radius | Gain radius |
| --- | ---: | ---: | ---: | ---: |
| None | 19 | 1 | 3.5 | 2 |
| C | 19 | 1 | 3.5 | 2 |
| R | 19 | 1 | 3.5 | 2 |
| K | 7 | 0.5 | 1.5 | 2 |
| C,R | 19 | 1 | 3.5 | 2 |
| C,K | 7 | 0.5 | 1.5 | 2 |
| C,R,K | 7 | 0.5 | 1.5 | 2 |
| All local | 16 | 0 | 3.5 | 0 |
| All seven | 0 | 0 | 0 | 0 |

Minimum sensor cost for tolerance tuples (30,1,4,4), (15,0,4,3), (10,0,0,2), (0,0,0,0) is respectively 0,3,3,6; one optimal selection for the last three is K+L0, K+L0, C+all local. These are separate point answers plus an implementable decision, not a jointly realizable nominal model.

### Held-out bias stress

Keep a fixed evaluation population of 160 augmented cases (32 physical mechanisms and five possible biases -2,...,2). Fit/filter with assumed integer bias bound 0,1,2. Empty compatibility causes abstention; nonempty compatibility issues an action, regret bound and target intervals. Test actual inclusion, physical feasibility and all issued bounds independently for each case.

| Sensors | Assumed bound | Issued | Excluded true mechanism among issued | Unsafe among issued | Invalid among issued |
| --- | ---: | ---: | ---: | ---: | ---: |
| C | 0 | 136 | 104 | 22 | 59 |
| C | 1 | 156 | 60 | 7 | 24 |
| C | 2 | 160 | 0 | 0 | 0 |
| C,K | 0 | 136 | 104 | 10 | 53 |
| C,K | 1 | 156 | 60 | 2 | 21 |
| C,K | 2 | 160 | 0 | 0 | 0 |
| C,R,K | 0 | 32 | 0 | 0 | 0 |
| C,R,K | 1 | 96 | 0 | 0 | 0 |
| C,R,K | 2 | 160 | 0 | 0 | 0 |

Invalid includes unsafe, regret above its bound, or a target outside its reported interval. All covered issued cases are valid. The exact bias calibration makes the underestimated bound falsifiable in these stress cases, rather than repairing the model silently. Counts are deterministic stress cases, not occurrence probabilities; no empirical calibration was performed. The enlarged bound happens to cover this deliberately specified stress population. It does not prove coverage of a real system.

## 4. Proposition 24 — count-certified finite relation discovery and joint response interfaces

Let a finite explicit relation V on discrete variables be given. For selected conditioning coordinates K, preserve each key's fiber and its marginal supports on remaining coordinates. Optionally preserve an interval or an exact support of the additive score on those coordinates. The resulting decoded relation Vhat contains V by construction. Therefore it is exact iff its cardinality equals |V|. To count Vhat, convolve counts of local score increments for each fiber's product, then sum over allowed scores and keys. Distinct keys give disjoint fibers, and each product assignment contributes exactly one count. The test avoids expanding Vhat to test equality, although constructing projections requires access to V. For a general vector score the state size is again the product of score ranges. This is an elementary lossless join/counting criterion, not a new general factor-learning algorithm.

[verify-interface-sweep.py](verify-interface-sweep.py) checks all 255 nonempty relations on three binary variables, eight coordinate-key choices, three score modes (no restriction, interval hull, exact support). Counting and explicit reconstruction agree in 6,120 cases.

| Score representation | Minimum key size 0 | 1 | 2 |
| --- | ---: | ---: | ---: |
| None | 27 | 130 | 98 |
| Interval | 52 | 187 | 16 |
| Exact support | 63 | 192 | 0 |

Even parity on three binary variables has full pairwise projections; its exact score support {0,2} preserves the relation, but [0,2] introduces impossible tuples. Exact score support is not automatically cheap or a sufficient statistic for other physical queries. For arbitrary relations a full key always works.

The same program extends Proposition 22 to two resource budgets, two objectives (g and g-r1), two one-unit capacity expansions and two local probe coefficients. Propagate per-prefix tuples of the two complete budget value profiles, retained evidence count and probe values from the **same** local type. Deduplication is exact whenever identical prefixes have the same remaining factors, since their possible suffix updates coincide. Across all 36 heterogeneous cases the resulting six-dimensional joint target sets agree with full enumeration. Total world instances 1,530, distinct target tuple counts summed across cases 587; largest prefix profile-state count 64. Width inflation from independently subtracting value envelopes reaches 72. In 35 of 36 cases a target-realizability-constrained estimate has strictly larger normalized minimax radius than unrestricted independent scalar estimates (scale 1,4,3,3,3,3); maximum difference 7/6.

For the 4,786 sensor cells from Section 3, use scales (1,3,2) on the three scientific targets. The unrestricted normalized max absolute-error minimax radius is the maximum scaled half-width. For an estimate constrained to belong to the actual finite target set, compute the minimum over that set of the maximum scaled distance to the extrema. In 1,900 cells the midpoint vector is absent from the joint target set; separately, 1,900 cells have a strict coherent-radius penalty (these are distinct tests, with equal counts in this example). 113/128 designs have larger prospective worst coherent radius, maximum cell penalty 7/6. The least acquisition costs for normalized scientific radii 1/2,1/4,0 are nevertheless all six for both answer spaces. These are target-realizability constraints, not necessarily coherence of an entire mechanistic model or common decision with that nominal model.

## 5. Stronger optimization baseline

[verify-mip-sweep.py](verify-mip-sweep.py) compares the exact separator/threshold master to a SciPy/HiGHS explicit-scenario MILP, with duplicated rows removed and symmetric oracle computations cached. Its proposed integer solution is independently checked for exact common safety and regret. The MILP status is corroborative, not the source of rigorous lower certificates; the exact master supplies optimality for the specified model. All 36 heterogeneous optima agree. The structured symmetric two-resource cases have exact aggregate type count N/2.

Three sequential repetitions per size, median milliseconds, both methods include construction and their prescribed checks. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. Prior verified run:

| N | Worlds | Regret | Exact exchange ms | Scenario MILP ms |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 12 | 12 | 0.937 | 2.390 |
| 6 | 40 | 16 | 3.987 | 7.339 |
| 8 | 140 | 12 | 8.938 | 24.172 |
| 10 | 504 | 18 | 23.906 | 185.465 |
| 12 | 1,848 | 22 | 49.929 | 711.187 |
| 14 | 6,864 | 18 | 86.393 | 3,454.520 |

A fresh run during consolidation reproduced all values and matched all 36 heterogeneous MILP checks, with N=14 medians 86.767 and 3,579.897 ms (41.26x versus 39.99x previously). An attempted 16-device comparison in the prior sweep exceeded the execution limit; no speed claim. These are workload-specific descriptive comparisons, not a runtime guarantee. The special exchange exploits identical-module symmetry; full MILP row deduplication and oracle caching are stronger than brute force but not all possible optimized formulations. A fair next comparator should include symmetry restrictions and state-of-the-art scenario relaxation/decomposition in the MILP baseline. Actual lifecycle resource advantage remains unmeasured.

## 6. Reproduction and interpretations

Four source identities (Git blob SHA-1):

| File | Blob |
| --- | --- |
| verify-sweep.py | 43ced3036b15f99564c1d406242f7e5222e71257 |
| verify-evidence-sweep.py | 530439447da986d5d44c1f6d353f637fd467ba95 |
| verify-interface-sweep.py | 150225a2e0e94fbff134511cf2a8d81f380955b1 |
| verify-mip-sweep.py | 8ea3576b606c33f2c06891689e340e5c7a72c9ef |

All four were freshly executed successfully during the consolidation, the last separately after the full runner hit the execution limit. See [verify-all.py](verify-all.py). The code shares data-generation and oracle components; full-world evaluation, direct feasibility checks and exact separation give complementary internal checks, not independent empirical replication.

Hypotheses: exact aggregate retention is sufficient in this class (proved); aggregate information is always consequential (refuted by some seeded cases); it is always unimportant (refuted by deliberate family); marginal information determines joint behavior (refuted); exact optimization implies real safety despite wrong coverage (refuted by stress); local state elimination and witnesses can reduce computation in structured cases (supported by measured workloads, not universal). The logical distinction between approximation, coverage, inference and certification remains mandatory.

The next step is [task-directed refinement](task-directed-refinement.md): select the least costly evidence-valid predicates required for a fixed contract, not always the least costly lossless relation. For research positioning and the nearest optimization, inference, abstraction and informativity antecedents, see [refinement literature](refinement-literature.md).

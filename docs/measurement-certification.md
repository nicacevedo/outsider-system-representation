# Constructive theory XIII: measurement-conditioned design, certificate replay and paired-profile envelopes

[Canonical theory](canonical-theory.md) · [Factored refinement](factored-refinement.md) · [Research synthesis](research-synthesis.md)

**Status:** restricted finite measurement-to-representation pipeline and a certified approximation of paired economic response extrema. The inputs are synthetic sensor readings and stipulated local mechanisms/error bounds, not independent physical measurements. The checker is a separate exact recomputation procedure, not a formally verified proof kernel, and its certificate payload excludes the trusted input instance.

## 1. Proposition 28 — exact measurement-conditioned factorization

Let x in {0,1}^N index a known library of local physical mechanisms, b in a finite nonempty set B be a persistent latent measurement parameter, and let the observed sensor readings satisfy

$$
y_j=\sum_{i\in S_j}H_{ji}x_i+c_jb+\nu_j,\qquad |\nu_j|\le e_j.
$$

Scopes are nonempty sorted subsets; sensor coefficients, readings and residual bounds are integers in the implementation. Residual errors can vary independently inside their specified intervals, conditional on the same b and x; no stochastic independence or probability model is asserted. If there are additional joint residual constraints, this model must be extended or explicitly regarded as an outer approximation. A finite tuple of shared biases could replace scalar b by enumeration over its joint support. Local mechanism rewards and resource coefficients depend on x, not directly on b, in this reference.

For each b compile

$$
F_{j,b}=\{z\in\{0,1\}^{S_j}: |y_j-H_jz-c_jb|\le e_j\}.
$$

Then the exact augmented compatible relation and physical projection are

$$
\widetilde U(y)=\{(b,x): b\in B,\ x_{S_j}\in F_{j,b}\ \forall j\},\qquad
U(y)=\bigcup_{b\in B}\{x:x_{S_j}\in F_{j,b}\ \forall j\}.
$$

Proof: necessity follows directly from each residual bound; for sufficiency choose each residual equal to the observed reading minus its predicted reading, which is admissible in the stated joint residual model. The common b is quantified only once. Empty modes contribute nothing; an empty complete relation falsifies the stated model/error assumptions, not merely one selected representation.

Proposition 26's frontier separation applies within every retained mode. For any objective that depends on x only, take the maximum or minimum across nonempty modes. Exact count summation counts augmented pairs (b,x); it does not count distinct projected physical mechanisms unless the mode projections are disjoint. Existence of a physical assignment is equivalent to a strictly positive augmented count. Exact projected supports for proposed scopes or additive type counts can therefore be derived by pinned satisfiability across modes. If the menu retains an exact implicit union as a fallback, it contains a sufficient representation for any contract attainable on U. Candidate projections alone need not reconstruct U.

This is a set-membership/conditioning construction, not a discovery theorem for arbitrary sensor structure. The scope library and error model are input assumptions. Table construction is exponential in maximum sensor scope, and conditioning on the persistent bias multiplies work by its domain size. Frontier, integer resource and profile complexity from the previous note remain. A continuous bias or correlated residual polytope requires other methods.

## 2. Evidence-conditioned examples and omitted-mechanism stress

Use N even, binary local resource types (1 or 2), observed pair counts plus one common b, every observed pair reading 1, and B_bias={-1,0,1}. With zero residual error, b=-1 requires every pair to be (1,1); b=0 requires exactly one high type per pair; b=1 requires (0,0). These three physical projections are disjoint. The exact relation has 2^(N/2)+2 worlds. Replacing the one persistent bias with independent per-pair biases admits 2^N worlds. Adding an exact reference measurement b=0 leaves 2^(N/2) worlds. These counts follow analytically and are checked by DP for N=4,6,12,32. At N=32 the counts are 65,538, 4,294,967,296 and 65,536 respectively.

For a withheld actual b=2 and complementary physical pairs, all measured pair sums plus bias equal 3. An observer assuming b in {-1,0,1} admits exactly one physical assignment (all high, b=1), which is wrong although observations are consistent. Adding a reference reading b=2 gives an empty maintained class. The test establishes falsification for this stipulated alternative, not a general coverage guarantee or empirical error rate. The producer assumes nonempty input and raises an assertion on inconsistency; an operational interface must convert this status into an explicit abstention and separately enforce physical safety.

Thirty independently seeded synthetic five-variable measurement systems include overlapping/nonadjacent scopes, positive/negative sensor coefficients, a shared bias and bounded residuals of width 0 or 1. For each, raw-equation enumeration of all augmented worlds independently verifies nonemptiness, inclusion of the generating world, exact augmented count, and projected count and pair supports against both forward separation and suffix counting. These tests check measurement compilation, not full optimization on all thirty systems.

## 3. Proposition 29 — replayable sufficient-design and minimum-cost certificates

The following certificate semantics specialize Propositions 25–27 to the measurement-conditioned finite binary class. The input is a fixed trusted local mechanism library, capacity, sensor readings and error assumptions, objective queries q=0,1, candidate scope menu, and positive integer predicate costs. The exact implicit physical relation is a final menu element with its own declared cost. A selected predicate set containing it decodes to U because all other predicates contain U.

A certificate contains:

1. Augmented counts for each potential assignment of each candidate scope and each possible total count. Positive counts define evidence-valid projected supports. All alternatives are listed, including zero counts.
2. Claimed exact regret floors for each objective, and an incompatible collection of original physical worlds proving infeasibility at floor minus one (when the floor is positive). Zero is a lower bound because regret on a common-safe action is nonnegative.
3. Exact identified intervals and attaining original worlds for a local physical resource coefficient and two same-mechanism optimized capacity +1 gains.
4. Finite conflicts justifying necessary predicate repair sets. A decision conflict is a collection of worlds with no common-safe action satisfying its objective threshold; a scalar response conflict is a pair or collection whose target range exceeds the permitted width. The worlds need not belong to U: a conflict in the ambient physical universe is sufficient for a valid repair cut. For each conflict recompute all predicates that reject at least one of its worlds.
5. Selected predicate indices, and an executable common-safe action for each objective. Verify the complete contract on the decoded outer class, including exact response endpoints.

**Soundness argument.** Recomputed support counts establish U containment for every menu predicate. Each genuine incompatibility proof or response-width violation establishes a necessary hitting-set cut by Proposition 25, with a fixed answer domain. Every sufficient design must hit these cuts. Infeasibility of satisfying all cuts with cost strictly below the selected cost proves a lower bound on the optimum. Verifying the selected class and actions yields an equal upper bound. Original-world conflicts at the claimed floor minus one, together with selected-class feasible actions and U containment, establish the exact information-limited regret floors. The paired extrema checked on the original and selected classes prove preservation of both endpoints, not merely similar widths. For a zero floor, nonnegative regret suffices for the lower bound. The claims are conditional on the supplied physical universe and evidence assumptions. Independent point estimates are allowed; joint nominal-target membership is not claimed.

[verify-measurement-certificates.py](verify-measurement-certificates.py) produces a JSON-serializable record and replays it after a JSON round trip. The producer uses the prior forward frontier algorithm, grouped threshold master and implicit hitting-set master. The checker rebuilds factors directly from raw sensor equations, recursively reduces residual factor tables in suffix counting and regret separation, uses exact-used-resource profiles (rather than the producer's at-most-resource profiles), re-solves finite conflict row infeasibility with a separately implemented grouped residual search, and checks that no cheaper subset hits the certified cuts. It does not call the producer's search routines. These procedures share mathematical assumptions and, in the finite conflict check, the same column-grouping principle. This is independent algorithmic replay, not a formal proof assistant or proof log of every DP transition. Verification can still be expensive; no general checking-complexity bound better than solving is claimed.

The trusted input is supplied separately to the verifier. The JSON sizes below are certificate payloads excluding inputs, executable code, and decoded tables. This is a research reference using assertions, trusted well-formed inputs and bounded tested integer magnitudes (the fixed-world verifier uses a finite negative sentinel). It is not hardened against arbitrary malformed/untrusted inputs. Run with assertions enabled (no -O). Future work should use a versioned schema, bind the input identity cryptographically, validate all input domains, and use formally checked PB/SMT certificates for conflict and cost masters.

### Executed certificate experiments

The following cases use the previous heterogeneous local libraries, one binary operation per module, resource requirements 1 or 2, q=0,1, and the raw pair sensors described above. Calibrated instances include an exact measurement b=0; the uncalibrated case uses reward 4 for both types. Candidate menu contains count support (cost 1), all adjacent pair projections (cost 2 each), and exact implicit relation fallback (cost N+2). All costs are illustrative selection units. For the calibrated instances the previous binding-capacity results are recovered.

| N, seed, capacity, calibration | Exact regret floors | Gain intervals q=0; q=1 | Minimum cost | Repair conflicts | JSON bytes |
| --- | --- | --- | ---: | ---: | ---: |
| 4, symmetric, 6, no | 4,3 | [0,0]; [0,0] | 1 | 1 | 491 |
| 6,1,8, yes | 2,3 | [1,1]; [0,0] | 3 | 6 | 930 |
| 6,3,4, yes | 7,6 | [2,4]; [1,3] | 3 | 4 | 948 |
| 8,3,8, yes | 6,5 | [0,2]; [0,1] | 5 | 17 | 3,354 |
| 12,1,12, yes | 10,10 | [2,4]; [1,3] | 5 | 36 | 14,193 |
| 32, symmetric, 48, yes | 0,0 | [0,0]; [0,0] | 1 | 1 | 2,778 |

The physical resource coefficient interval [1,2] is preserved in each. The N=32 case remains a structurally easy, zero-gain scaling example. The N=12 case has binding capacities and nonzero gains. All six certificates replay successfully; an additional zero-cost design with no informative sensor restrictions also passes. Four altered certificates (incorrect support count, unsafe action, lowered floor, missing repair set) are rejected in the six-device case. This is a small negative-test suite, not a security or formal soundness audit.

One final local run measured producer/checker seconds 1.5022/0.1911 at N=12 and 0.7688/0.1909 at N=32 (single-run descriptive measurements, not statistically robust timings). The larger structured case is easier. Exact code hashes below support reproducibility; the checker is not presumed cheaper in all instances.

## 4. Proposition 30 — certified approximate paired-profile interfaces

The previous exact paired-response interface retained a complete value curve per distinct prefix mechanism. The number of such curves can be large, even with small frontier width. We now construct a grouping that can be coarser than exact profile equality without replacing a paired gain by independent unverified value estimates.

In the same integer binary-action class, write p_i=g_i-q r_i for local reward and let h>=1 be an integer grid step. Round each local reward downward to p_i^h=h floor(p_i/h). The same resources and admissible mechanisms are retained. For a fixed prefix world, let V be its exact at-most-capacity profile and Q its profile with rounded rewards. For every budget z,

$$
0\le V(z)-Q(z)\le \min(N,z)(h-1)
$$

because each feasible action selects at most min(N,z) modules (positive integer resource usage), and its reward loss is at most h-1 per selected module. Maximizing over the same feasible set proves the bound even for negative rewards, with zero operation permitted. A sharper bound could use the maximum number of selected items at that budget and prefix.

Retain as the grouping key the same frontier assignment and count state as Proposition 26, together with Q (not V). For every such state maintain lower and upper vectors L,U, a representative true profile V_rep, and a corresponding actual prefix witness. Initialize all profiles to zero. When extending by a local type with resource r and reward p, update Q by the rounded knapsack operator and L,U,V_rep by the original operator

$$
T_{r,p}(V)(z)=
\begin{cases}
\max(V(z),V(z-r)+p),&z\ge r,\\
V(z),&z<r.
\end{cases}
$$

The operator is monotone componentwise. On merging equal keys, take coordinatewise minimum of lower vectors and coordinatewise maximum of upper vectors, retaining any actual representative and its witness. Induction shows that every exact profile in a group lies between L and U, and the representative is realizable. This is a sound envelope; its coordinate extrema need not be jointly attainable. The key uses exact rounded local-reward profiles, not arbitrary rounding of the exact profile at each step. This avoids accumulating an unaccounted rounding error. At termination intersect these envelopes with the uniform bounds Q(z) <= V(z) <= Q(z)+min(N,z)(h-1).

For each admissible terminal group, the paired gain G=V(B+1)-V(B) lies within

$$
\ell=\max(0,L(B+1)-U(B)),\qquad u=U(B+1)-L(B).
$$

Nonnegativity follows from nested capacity sets. Let g_rep be the representative's true gain. For the original exact gain extrema G_min,G_max the independent two-sided bounds are

$$
\min_{\text{groups}}\ell\ \le G_{\min}\le\min_{\text{groups}}g_{\rm rep},\qquad
\max_{\text{groups}}g_{\rm rep}\le G_{\max}\le\max_{\text{groups}}u.
$$

Each bracket width is at most [min(N,B)+min(N,B+1)](h-1), since every group has that bound on the difference between its lower and upper gain estimates. For h=1, the rounded and exact profiles coincide; all bracket endpoints agree. For h>1, the representative values are valid inner witnesses and the envelopes are certified outer bounds. This gives a three-way rule for a scalar requirement: prove it with the appropriate outer endpoint, disprove it with a genuine witness, otherwise refine (h=1 gives exactness for the integer class). Do not assert monotonicity of the realized state counts or bracket widths across arbitrary grids; use intersections of independently valid brackets if desired.

The method does not provide a general FPTAS for paired effects or a polynomial bound on the number of rounded profile keys. Per-state storage is larger than a single exact profile because it carries envelopes and a witness. The observed reduction in state count does not by itself establish peak-memory reduction or full lifecycle savings.

### Verification and measured tradeoff

[verify-profile-envelopes.py](verify-profile-envelopes.py) tests 12 seeded heterogeneous networks of size 8 or 10 with binding capacity, two objectives, noninterval count support, some overlapping pair constraints and some negative rewards. Compare six integer grid steps h=1,2,4,8,16,32 to the prior exact factored profile oracle. All 144 endpoint-bracket comparisons, witness checks, uniform error bounds and h=1 exactness checks passed. The oracle is a prior exact implementation, not external empirical data.

A separate scale sweep uses seed 108, positive integer rewards in [1,100], N=10,12,14,16, exact count N/2 and capacity floor(N/2)+1. For each size compare six grids. At N=16 the exact endpoints are 17 and 60. The following are actual one-run measurements:

| h | Min gain bracket | Max gain bracket | Peak profile states | Elapsed s |
| ---: | --- | --- | ---: | ---: |
| 1 | [17,17] | [60,60] | 4,496 | 0.3786 |
| 2 | [16,17] | [60,60] | 3,549 | 0.2571 |
| 4 | [14,17] | [59,60] | 1,665 | 0.1391 |
| 8 | [10,17] | [59,67] | 1,567 | 0.1200 |
| 16 | [0,17] | [59,88] | 835 | 0.0792 |
| 32 | [0,17] | [57,102] | 213 | 0.0222 |

Grid 4 retains 37.0% of the exact-grid peak state count and certifies the minimum gain at least 14, while grid 16 cannot establish a strictly positive minimum despite every true mechanism having a positive gain. Grid 32 is much smaller but substantially weaker. The exact-grid implementation here carries envelopes too; these timing ratios are not comparisons against an optimized exact-profile algorithm. At N=14, grid 2 is slightly slower than grid 1 in the recorded run, despite fewer states. A nonuniversal computational tradeoff is expected. At N=12 grid 2 certifies both endpoints exactly (11,60) with 386 rather than 516 peak states. No general speedup or memory claim is made.

## 5. Literature positioning

The close established antecedents were checked against accessible source records/abstracts:

- Walter and Piet-Lahanier (1990), [Estimation of parameter bounds from bounded-error data: a survey](https://doi.org/10.1016/0378-4754(90)90002-Z): the bounded-error set-membership interpretation predates this project. The new specialization compiles a finite shared calibration mechanism and carries it through task-directed construction.
- Dechter (1999), [Bucket elimination: A unifying framework for reasoning](https://doi.org/10.1016/S0004-3702(99)00059-4): the conditioning and finite-scope elimination principles are established. The producer and checker use different elimination representations but share the same underlying semantics.
- Ibarra and Kim (1975), [Fast Approximation Algorithms for the Knapsack and Sum of Subset Problems](https://dblp.org/rec/journals/jacm/IbarraK75.html), and Lawler (1979), [Fast Approximation Algorithms for Knapsack Problems](https://doi.org/10.1287/moor.4.4.339): reward scaling has classical precedents. The current result is an absolute paired-gain bracket with true witnesses and envelope propagation across uncertain mechanisms, not a new single-knapsack approximation algorithm or a proven FPTAS.
- [Practically Feasible Proof Logging for Pseudo-Boolean Optimization](https://doi.org/10.4230/LIPIcs.CP.2025.21) and [VeriPB](https://veripb.org/): existing formally verified proof-logging toolchains are stronger than the present independent Python replay. They motivate separating a search solver from a small proof checker. Recent [Proof Logging for Projected Enumeration (and Counting?) Problems in VeriPB](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.43/LIPIcs.CP.2026.43.html) is particularly relevant for certifying projected supports and counts. A full proof-system and performance comparison remains necessary.

This is targeted follow-up, not an exhaustive originality review. The individual set-membership, elimination, hitting-set, scaling and proof-logging ideas have established predecessors. The defensible contribution in this repository is their explicit integration under a fixed physical/economic query contract, plus independently reproduced restricted experiments and limitations.

## 6. Reproduction, scope and next research gates

Run with Python assertions enabled:

    python docs/verify-measurement-certificates.py
    python docs/verify-profile-envelopes.py

Both require standard-library Python and the existing factored-refinement script. Final executed sources match committed Git blobs c78c64cb03567c53317559a8a6e226ea0fb2cd04 and 5588283e2d2173eefceac9530bbdd37bbaf66527 respectively. All implemented assertions passed. The regression runner now lists nineteen programs; only the two new programs were run during this stage. Earlier results remain historical.

Priorities: (1) independently calibrated real sensor data and local mechanism libraries, held-out readings and interventions, documented model invalidation and safe abstention; (2) move independent replay toward versioned, input-bound, formally checked proof logs, especially support exclusion, conflict infeasibility and cost bounds; (3) integrate the paired-profile brackets into the outer conflict oracle with sound resolved/unresolved logic and adaptive grid refinement, including fixed original-width uncertainty; (4) extend to multi-resource and continuous interfaces with exact or independently verified upper/lower certificates; (5) measure actual end-to-end construction, certification, storage and repeated-query resources against strong established baselines. The two new prototypes are complementary but not yet integrated into one approximate certificate-producing solver. No actual device data or empirically supported coverage was acquired, no formal verification or general tractability is established, and no publication-level originality is claimed.

## Critical correction: certificate-domain soundness (December 12–13, 2026)

The original checker blob c78c64cb03567c53317559a8a6e226ea0fb2cd04 admitted two concrete false certificates: a nonbinary original-world witness exploiting negative indexing, and an out-of-domain decision objective index. See [critical review](critical-review.md) for exact instances. The repaired blob 7cc03b131e503b2e197ce1f6b2c97bd5e65de56f validates witness/action domains, query indices, further input and certificate fields, and refuses checking with disabled assertions. [verify-certificate-adversarial.py](verify-certificate-adversarial.py) passed against a local matching transcription of the patched checker section; both valid counterparts were accepted, both original false certificates and five malformed vectors rejected. The original seven-certificate producer/checker run and the original source hash above are historical; the entire patched module and producer were not freshly rerun in this audit. P29's mathematical statement requires valid witnesses; the old implementation failed this requirement. Do not describe the old checker as sound for arbitrary certificates or the revised one as formally verified/hardened. A clean-checkout regression, versioned input-bound schema and formal proof checker remain outstanding.

## Current post-patch validation and envelope domain correction

[Follow-up audit](critical-review-followup.md) records full current producer/checker and adversarial entry-point execution, plus [96 independent full certificate crosschecks](verify-certificate-crosscheck.py). The previous checker-section-only limitation is superseded for these modules. The old profile envelope function accepted fractional h and zero resources, producing false bounds outside P30's stated theorem domain. The patched source 1ba43a74c6995b4a1c6cb9367e7ddf97722129af rejects invalid/inconsistent inputs and disabled assertions. [verify-profile-audit.py](verify-profile-audit.py) passed 2,560 direct exhaustive bracket cases and nine negative tests; the complete patched profile entry point also passed. The current fixed-world checker no longer uses the earlier finite negative sentinel. No arbitrary-input security or empirical coverage proof.

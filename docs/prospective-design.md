# Constructive theory VI: prospective observation-cell certification and learning-preserving representations

[Canonical theory](canonical-theory.md) · [Joint evidence and certification](joint-evidence-and-certification.md) · [Research audit](research-audit.md) · [Executable benchmark](verify-prospective.py)

**Status (2026-12-12):** conditional exact characterization, constructive policy and prospective synthetic benchmark. This extends G1 and G2 and connects to G3–G5. It uses established parametric LP, adjustable robust optimization and information-state principles; publication-level novelty is not asserted. The benchmark is a special analytic case, not a generic cell-enumeration solver.

## 1. The prospective question

Fix an initial maintained system class, a nondisruptive nonadaptive experiment subset E and its joint observation graph. Let y be the realized observation and U_E(y) the set of compatible mechanisms. The information-limited optimal error r_E(y) is defined with the same query contract, hard safety requirements, implementable answer class and system-informed comparators as in the canonical theory. The prospective quantity is

$$
\bar r_E=\sup_{y\in\mathcal Y_E}r_E(y),
$$

where only realizable observations are included. A fixed-data certificate is not a bound on this quantity. The acquisition design must be chosen before observing y; the subsequent policy may depend on y, not on a hidden mechanism label.

We seek an exact finite test over a continuous observation domain, and an explicit decoder achieving the prospective bound. We initially allow only finite acquisition menus, deterministic bounded-error models, finite structural alternatives and finite query families. The experiment may reveal a discrete observable label (e.g. a diagnostic mechanism classification); treat its possible values as separate branches. Correlated continuous observations are retained jointly.

## 2. Proposition 13: exact prospective certification on observation-cell vertices

### Assumptions and query contract

For each structural alternative k let P_k be a nonempty compact polytope in (theta,y) space, specifying the joint possible mechanisms and observations for the selected experiment. Write Y_k=proj_y P_k and Y=union_k Y_k. No product error assumption is needed. Alternative k is compatible with y exactly when y belongs to Y_k.

For each required decision query q, with its known conditions and objective, suppose the full physical action set is

$$
X_{k,\theta,q}=\{a\in K_q:A_{kq}a\le h_{kq}+B_{kq}\theta\},
$$

where K_q is a fixed compact polytope and the normals A_{kq} are fixed within k,q. Assume X is nonempty for all mechanisms in the graph. The objective is g_{kq}^T a+d_{kq}(theta), with g fixed within k,q. The intercept cancels in regret. The observer has no additional recourse after choosing the decision for q.

For each scalar scientific target, allow a continuous or discontinuous piecewise-affine graph specified as a finite union of compact polytopes, with the graph restricted to compatible mechanisms. In the usual deterministic continuous piecewise-affine case this means an affine expression on each of a finite collection of closed polytopic mechanism regions. All pieces must represent actual possible values; a boundary with multiple admissible answers is a correspondence and must be explicitly interpreted that way. Point-estimate loss is absolute error. Required joint linear restrictions on the answers may be added, with fixed coefficients and affine dependence on y. A common nonconvex answer, integer decision, or requirement that the entire vector of point answers come from one actual mechanism is not in this LP class unless separately formulated and proved.

Combine required decisions, point estimates and a nonnegative tolerance variable t into one vector x. For a normalized minimax contract, each soft loss is at most its positive scale times t; hard constraints remain hard, and fixed tolerances can instead be imposed as constants. Let r_E(y) be the minimum t over this polyhedral answer problem, with +infinity when infeasible. Assume all finite optima are attained (true for the feasible LPs with lower-bounded t). Exact query availability is required, not abstention.

### Conditional envelopes

Suppress q when convenient. For each compatible k, compute

$$
m_{ki}(y)=\min_{(\theta,y)\in P_k}[h_k+B_k\theta]_i,
\qquad
L_k(y)=\min_{\substack{(\theta,y)\in P_k\\b\in X_{k,\theta}}} g_k^T b.
$$

The first supplies exact common feasibility, A_k a<=m_k(y). The second supplies the exact worst oracle comparator, so g_k^T a-L_k(y)<=t times its regret scale. The common action cannot use k unless it is observed.

Both are continuous piecewise-affine functions on the relative domain Y_k. To see this, take the epigraph of the minimum of the linear objective on each compact joint polytope fiber: it is the projection of a polyhedron and hence a polyhedron. Its finite lower boundary is the maximum of finitely many affine functions on the domain (using affine-hull coordinates if needed). For the second envelope use the joint polytope of (theta,y,b), which is compact by the hard action domain. A maximum envelope is obtained by negation. Scalar scientific target minima and maxima on each graph piece therefore also have finite piecewise-affine descriptions on their respective observation projections. Absolute error at most epsilon is equivalent to the estimate being no less than the maximum minus epsilon and no greater than the minimum plus epsilon, separately for each compatible piece.

For example, an optimized value under fixed normals, affine RHS and fixed slope is piecewise affine in theta. A paired difference across two interventions is piecewise affine on the common refinement of their optimal-basis regions. Use the *same* theta and original observation graph for both terms. Separate envelopes of the two marginal optimized values do not yield an exact paired effect.

### Exact vertex characterization and policy construction

Construct a finite polyhedral complex C covering Y, by refining the observation domains of every mechanism and target graph piece and all their affine critical regions. Include all lower-dimensional faces. Every domain is a union of cells, and each relevant envelope is affine on every cell contained in its domain. Such a complex exists: intersect the finite collection of defining hyperplanes of the pieces and domains with a compact bounding polytope, using affine hulls for lower-dimensional pieces. Retain only cells lying in Y. Denote its vertex set by V.

Then

$$
\boxed{\bar r_E=\max_{v\in V}r_E(v).}
$$

**Proof.** The inequality from left to right as a lower bound is immediate because each vertex is realizable. If any vertex is infeasible the prospective value is infinite. Otherwise let t*=max_v r_E(v), and choose a vertex-optimal answer vector at every vertex with its tolerance coordinate raised to t*. (For the fixed-tolerance feasibility version simply choose any feasible vertex answer.) For any y, take the unique cell whose relative interior contains y. Each mechanism or graph piece compatible at y contains that entire closed cell, so is compatible at every vertex of the cell. Its associated inequalities have fixed answer coefficients and affine RHS throughout the cell. Thus a convex combination of vertex answers with barycentric weights representing y satisfies every required inequality at y. Hard answer constraints also hold by convexity and affinity. Additional mechanisms compatible only at a boundary vertex are included in the full vertex problem; they may restrict that vertex answer, but cannot invalidate the interpolation. This yields a feasible answer with tolerance t* for all y. A face-compatible triangulation and deterministic vertex choices construct a finite piecewise-affine, measurable observation-dependent policy, with no use of hidden k. QED.

For an arbitrary point on a boundary use the cell containing it in relative interior (or a consistent triangulation). Do not extrapolate an interior-region policy while ignoring additional boundary alternatives. For example, if two mechanisms with observation intervals [0,1] and [1,2] have opposite preferred actions a=0 and a=1, and regret is respectively a and 1-a, the point y=1 has robust regret 1/2 while all other observations have zero. Checking only the endpoints 0 and 2 of the total observation domain misses the obstruction.

The interpolated policy is **prospectively optimal** under the uniform tolerance criterion, but need not be pointwise minimax-optimal at every interior observation. Its resource cost includes the cell complex, vertex answers, location/interpolation procedure and verification. An alternative direct parametric decoder may be more economical. This is an exact construction, not an efficiency theorem.

### Consequences and boundaries

- For a finite experiment menu, evaluate the vertex condition for each subset and minimize its stated acquisition plus any explicitly included representation costs among feasible designs. With a fixed cost assigned only to experiments, this solves the minimum informative experiment problem within the menu, not the full lifecycle design.
- If all acquisition costs are nonnegative, observing extra nondisruptive measurements cannot worsen the best achievable prospective error when they may be ignored and joint semantics are retained. The implementation and certification costs may nevertheless rise.
- A grid or merely the vertices of the unrefined observation polytope is not sufficient. Interior critical-region boundaries can be worst cases.
- Variable objective slopes within a continuous structural alternative, uncertain constraint normals, nonlinear scientific targets without a polyhedral graph, nonconvex recourse and hidden time-varying disturbances are outside this exact reduction. Earlier global separation certificates or other arguments are required.
- If the objective weights are continuously variable, minimization over an adaptive action does not generally preserve convexity in weights. Use a finite query family, a proved monotonicity property (as in the benchmark below), or additional certified partitioning. Do not claim a generic weight-vertex theorem for an optimal adaptive policy.

The result follows from known parametric LP and convex interpolation principles; compare Gál & Nedoma, [Multiparametric Linear Programming](https://doi.org/10.1287/mnsc.18.7.406) (1972); Thomä, Walther & Schiffer, [Designing tractable piecewise affine policies for multi-stage adjustable robust optimization](https://doi.org/10.1007/s10107-023-02053-0) (2024); Wei & Zhang, [Adjustability in robust linear optimization](https://doi.org/10.1007/s10107-023-02049-w) (2024); Vayanos, Georghiou & Yu, [Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160) (online 2025, 2026 issue); and Paradiso et al., [Exact and Approximate Schemes for Robust Optimization Problems with Decision-Dependent Information Discovery](https://doi.org/10.1287/ijoc.2023.0290) (2025 issue). These are close antecedents. Novelty of the particular joint scientific-contract formulation is unverified.

## 3. Continuous prospective physical-economic benchmark

### System and acquisition options

Two continuously operated devices have actions a in [0,1]^2 and shared capacity B in [1,2], with a_1+a_2<=B. The fixed unknown orientation k in {0,1} specifies effectiveness g_0=(3,1) or g_1=(1,3). The outcome map is

$$
Y_{k,B}(a)=(a_1+a_2,\ 4-g_k^T a).
$$

All outcomes are nonnegative on the hard local domain. The objective is p times resource use plus (1-p) times residual emissions, for p in [0,1/2]. This continuous weight family is handled analytically below; the executable checks use p=0,1/4,1/2. A capacity-removal intervention permits a_1+a_2<=2 with the same mechanism. The physical probe at (1,0) is feasible for every mechanism.

Three nondisruptive nonadaptive sensors are available:

| Sensor | Realized observation | Illustrative cost |
|---|---|---:|
| Capacity C | m=B+b | 2 |
| Reference R | r=b+e | 1 |
| Orientation K | exact k | 2 |

The bias b lies in [-1/4,1/4] and reference error e in [-1/16,1/16]. All combinations of B,k,b,e in these declared sets are initially possible; the same b appears in both instruments. The bias is not random and there is no probability model. Sensors do not alter the mechanism, and orientation is independent in the set-product sense of the capacity and errors. All costs are assumed units, not measured engineering costs. The reference alone tells nothing about B or k.

With C and R observed, the compatible bias is

$$
b\in[b_-,b_+]=[-1/4,1/4]\cap[r-1/16,r+1/16].
$$

The compatible physical capacity is

$$
[L,U]=[1,2]\cap[m-b_+,m-b_-].
$$

With C only omit the restriction from r; with no C the capacity interval is [1,2] regardless of a realizable reference observation. If the intersection is empty the observations are inconsistent. The scalar reference-only observation must also lie in its possible range [-5/16,5/16]; the demonstration code uses a constant representative for this case because the posterior physical interval is identical on its entire realizable domain. It is not a general input validator for arbitrary observations.

### Exact conditional decision and response capabilities

Set h=3-4p and l=1-2p, so h>l>=0 throughout the declared weight range. The system-informed maximum reward is h+l(B-1). When orientation is known, allocate 1 unit to the more effective device and L-1 to the other. When orientation is unknown, the worst reward at a common feasible action is

$$
l(a_1+a_2)+(h-l)\min(a_1,a_2).
$$

Since the oracle reward is the same for both orientations, the robust optimum is balanced: (L/2,L/2). This maximizes the displayed minimum by using total capacity L and making the two actions equal. Hence

$$
r_{\rm known}(L,U;p)=l(U-L),
\qquad
r_{\rm unknown}(L,U;p)=l(U-L)+(h-l)(1-L/2).
$$

This is exact, including l=0 (the known-orientation optimizer need not be unique). Both losses are nonincreasing in p on [0,1/2], because U-L and 1-L/2 are nonnegative. Their worst objective is p=0. The explicit physical decision decoder is optimal for every realizable observation and every weight, not merely at the worst observation.

The fixed physical probe emissions effect is -3 or -1. Its exact identified set is a singleton if K was acquired, and {-3,-1} otherwise; an unrestricted scalar midpoint estimate has radius 0 or 1, respectively. The latter midpoint is not a physically possible mechanism effect, so do not claim it constitutes a coherent nominal physical model.

The paired optimized capacity-removal gain is

$$
G(B;p)=l(2-B).
$$

Its exact identified interval is [l(2-U),l(2-L)], and its scalar point-estimation radius is l(U-L)/2. It is independent of k for this specific symmetric benchmark. Its worst radius over p also occurs at p=0. The conditional decision, physical and economic queries are independent outputs with explicit joint identified system family; they do not require a single model whose point predictions equal all interval midpoints.

### Exact observation-cell enumeration

For C alone, m lies in [3/4,9/4], and L,U change affine pieces at m=5/4 and 7/4. Checking just the endpoints 3/4,9/4 would report worst unknown-orientation regret 1; the interior observation m=5/4 has L=1,U=3/2 and regret 3/2. This is a strict example of why refining observation space matters.

For C+R, use the affine forms

$$
L=\max(1,m-1/4,m-r-1/16),\qquad
U=\min(2,m+1/4,m-r+1/16)
$$

on the realizable domain defined by the bounding observation ranges and L<=U. The bounds |r|<=5/16 ensure the compatible bias interval is nonempty. Enumerate intersections of all equality lines between these affine forms, plus bounding lines, discarding infeasible intersections. The exact arrangement refinement contains 18 distinct realizable vertices (including extra harmless intersections). Every relevant loss is affine in (m,r) on each cell for fixed p. The executable checks use all 18 vertices, not a random observation grid. A separate rational grid of 49x21 possible input pairs is a diagnostic, not the mathematical certificate.

Analytically the maximum posterior width is 1 with no C, 1/2 with C only, and 1/8 with C+R. In each case that width can coexist with L=1: with C alone choose m=5/4; with C+R choose (m,r)=(17/16,0). These are realizable, matching the worst-regret lower bounds. More generally if the reference error bound is eta>=0 and bias bound is beta>=0, the maximum width with both instruments is d=min(1,2beta,2eta), attained with r=0 and m=1+min(beta,eta,1/2). Therefore worst regret for p in [0,1/2] is d with known orientation and 1+d with unknown orientation. This general formula uses the same symmetric prior and observation assumptions; it is not a general result for arbitrary systems.

### Prospective results and minimum-cost experiment designs

All maxima below are across **every realizable observation and every p in [0,1/2]**, with the analytic monotonicity argument for the continuous objective domain.

| Sensors | Cost | Worst regret | Physical radius | Economic radius |
|---|---:|---:|---:|---:|
| None | 0 | 2 | 1 | 1/2 |
| C | 2 | 3/2 | 1 | 1/4 |
| R | 1 | 2 | 1 | 1/2 |
| K | 2 | 1 | 0 | 1/2 |
| C+R | 3 | 9/8 | 1 | 1/16 |
| C+K | 4 | 1/2 | 0 | 1/4 |
| R+K | 3 | 1 | 0 | 1/2 |
| C+R+K | 5 | 1/8 | 0 | 1/16 |

All eight subsets are evaluated, so the following exact optima are conditional on the finite menu and illustrative acquisition costs (representation/certification costs not included).

| Contract: (regret, physical radius, economic radius) | Minimum-cost sensors | Cost |
|---|---|---:|
| Decision only, regret <=1 (other limits no tighter than prior) | K | 2 |
| Decision and gain (9/8,1,1/16) | C+R | 3 |
| Moderate joint (1/2,0,1/4) | C+K | 4 |
| Tight joint (1/8,0,1/16) | C+R+K | 5 |

The reference sensor has zero information value by itself for these queries, but strictly reduces the worst regret and economic radius when combined with C. Thus the acquisition benefit is not generally additive or diminishing-returns/submodular. For example, the regret reduction from adding R to the empty set is zero; its reduction from adding R to C is 3/8. This is a precise counterexample to assuming greedy information selection has a generic submodular guarantee.

The worst posterior with both instruments is not a favorable realized calibration: the exact certificate covers the entire observation graph. Exact physical identification of k does not require identifying B; exact economic gain generally does not require k; low regret requires both at sufficiently tight tolerances. The minimum evidence depends on the declared scientific contract.

## 4. Explicit current-query representation versus future-learning sufficiency

For this benchmark define the reduced observation summary

$$
\sigma(h)=(L(h),U(h),K(h)),
$$

where K(h) is the compatible orientation set (singleton if observed, both otherwise). It preserves the entire current physical mechanism family K(h) x [L,U] for the declared actions and interventions. Its decoder consists of the formulas above. It retains exact physical probe effects, common feasibility, oracle value/gain bounds and optimal robust actions. No general projection machinery is needed for this special family.

For exact full identified gain intervals at p=0, the answer [2-U,2-L] determines both L,U. Thus any exact encoding preserving that interval must distinguish histories with different endpoint pairs. The current decision policy alone needs only L and orientation information; U is needed to certify worst regret and gain precision. In the two-sensor continuous domain, the exact **linear** observation encoding that preserves the full gain interval needs rank 2: in the open region 3/16<r<5/16 with both capacity bounds unclipped, L=m-1/4 and U=m-r+1/16 have independent gradients (1,0),(1,-1). A kernel direction preserving both must be zero. This is a local necessity for global exact linear encoding, not a minimum bit-size result. Elsewhere the two bounds may depend only on m-r; a single global linear rank need not describe local information complexity.

However, current-query sufficiency does not imply sufficiency for future learning. Consider two histories with C and R already measured:

$$
h_0:(m,r)=(3/2,0),\qquad h_1:(m,r)=(49/32,1/32).
$$

They have the same current physical interval [23/16,25/16] and orientation set. Suppose a future exact calibration reveals b=0, a realizable observation for both histories. The updated physical capacity is B=m, hence respectively 3/2 and 49/32. A decoder retaining only (L,U,K) cannot implement both updates correctly. Retaining m or the joint compatible (B,b) set restores the needed relation for this future observation. The exactness of a representation is relative to its intended future experiment contract as well as current physical/economic queries.

### Proposition 14: exact continuation-compatible summaries (finite deterministic set-valued reference)

Let h range over admissible observable histories of a finite-horizon nondisruptive or explicitly modeled sequential experiment process. Let S(h) be a required current scientific signature (e.g. exact joint identified responses, feasible action set, or another declared sufficient object). Let E(h) be the allowed next experiment menu, O(h,e) the set of possible next observations, and h·(e,y) the updated history. All relevant physical consequences, costs and timing that must be preserved should be included in the signature or transition semantics. A representation sigma is an exact **learning-preserving** summary for this contract if it retains S and can reproduce the allowed experiments, possible observations and next summary from its current summary and the observed e,y.

Such an update and observation interface exists iff for any two histories with the same sigma:

1. S(h)=S(h') and E(h)=E(h');
2. O(h,e)=O(h',e) for every allowed e;
3. sigma(h·(e,y))=sigma(h'·(e,y)) for every jointly possible y and allowed e.

Necessity is immediate from a common exact interface. Sufficiency follows by defining its outputs on any representative of a summary fiber; the conditions make them well-defined. Repeated application preserves the declared exact signature and admissible observation histories by induction. This is an exact representational congruence, not necessary for a weaker guarantee allowing bounded approximation or only a restricted experiment policy. For stochastic objectives one must preserve the appropriate conditional laws and relevant latent dependencies, not only possible observation support.

For a finite history tree with fixed remaining horizon, the coarsest exact partition for this contract is constructed backward: group terminal histories by their required signature; at earlier levels group histories by the signature, allowed experiment menu, possible observations and successor partition label for each (e,y). Induction shows every exact learning-preserving encoding refines this partition. It is a finite reference construction, potentially exponential, and closely related to automaton minimization and information-state sufficiency. Compare the earlier [gap-closure theory](gap-closure-theory.md) and [canonical theory](canonical-theory.md); no novelty is asserted for this basic equivalence. The substantive research problem is extending it to continuous, approximate and physically coupled histories with useful complexity guarantees.

## 5. Verification and limitations

Run:

    python docs/verify-prospective.py

The script requires only the Python standard library. It enumerates all eight experiment subsets, exact observation-refinement vertices, three objective weights and both possible orientations as appropriate. It tests the analytical regret identities, common physical feasibility, the interior worst-observation counterexample, the joint-observation inconsistency example, four least-cost contracts, and the equal-summary/different-future-update counterexample. A rational grid is used as a separate diagnostic. All assertions passed locally; Git blob SHA-1 09de6f8be8a90fa4d21dfdd1db3339bda4dbc2ad matches the committed source. The continuous objective guarantee follows from the monotonicity proof, not from testing only three weights.

This work advances the project from fixed-data certificates to exact prospective multi-query selection with an explicit policy in a continuous class. The general Proposition 13 construction is proved, but the script implements the analytical special case, not a general parametric LP complex generator. Proposition 14 is a formal exact continuation criterion with an illustrative regression example, not a general dynamic minimization implementation. The model is synthetic, the observation bounds and costs are assumptions, and no empirical validation, measured resource saving, general scalability or publication-level novelty is established.

## 6. Next research gates

- G1/G3: implement general observation-cell envelope construction for polytopic graphs with different mechanism domains, including boundary-only alternatives; certify the outer witness-based minimax problem when variable normals/slopes invalidate exact piecewise-affinity.
- G2/G4: construct explicit projected uncertainty storage with future-update interfaces, and implement finite-horizon partition refinement on noisy action-dependent histories. Compare current-query, policy-only and continuation-compatible compression.
- G5: retain joint paired optimized response regions for multiple interventions with differing active constraints; extend beyond the special symmetric gain formula.
- G6/G7: connect local interface errors and observation compression to actual construction, storage, deployment and certificate costs. Compare full robust solver, direct parametric policy and reduced decoder under identical query contracts.
- G8: establish physical coverage and observation error bounds from independent evidence; prospective mathematical guarantees remain conditional until that is done.

This stage gives a precise new connection: the required observation refinement, scientific query contract, executable policy, and future-learning interface jointly determine the sufficient representation. They cannot be chosen independently.

## Sequential implementation extension

[Constructive theory VII](sequential-representation.md) implements Proposition 14's exact finite continuation partition, combines it with adaptive experiment selection and an irreversible commitment deadline (Proposition 15), and establishes sound conservative sequential outer updates (Proposition 16). The new synthetic benchmark distinguishes preservation of current physical sets from preservation of latent calibration dependencies. It is a finite reference, not a continuous dynamic solver.

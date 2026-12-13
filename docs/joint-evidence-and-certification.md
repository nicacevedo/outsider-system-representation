# Constructive theory V: joint evidence, exact behavioral reduction and rigorous LP bounds

[Canonical theory](canonical-theory.md) · [Behavior and certificates](behavior-and-certificates.md) · [Research audit](research-audit.md) · [Verification](verify-joint.py)

**Status (2026-12-12):** restricted mathematical extensions, exact small-instance algorithms and an integrated synthetic benchmark. This is progress on G1–G3, not a general implementation or empirical validation. The set-membership, multiparametric LP and safe numerical bounding ingredients have established precedents.

## 1. Joint evidence and the exact prospective information radius

Let a compact prior $\Theta_0$ and a nonempty compact joint error set $N$ be independently justified. The observation model is $y=H\theta+\nu$, $\nu\in N$. Errors need not be statistically independent or even stochastic. Define $\Theta(y)=\{\theta\in\Theta_0:y-H\theta\in N\}$. For a scalar target $g^\top\theta$, unrestricted scalar answers and absolute error, the fixed-data radius is half the identified interval width.

### Proposition 11 (joint-error information radius)

The maximum width over realizable observations is exactly

$$
W_g(H,N)=\max_{\theta,\theta'\in\Theta_0}
\{g^\top(\theta-\theta'):H(\theta-\theta')\in N-N\}.
$$

**Proof.** If two parameters admit one observation, $H\theta+\nu=H\theta'+\nu'$, so $H(\theta-\theta')=\nu'-\nu$. Conversely a representation of the difference in $N-N$ yields such a common observation. Compactness gives attainment; for any realizable observation the optimal scalar answer is its interval midpoint. Hence the worst achievable point-estimation radius is $W_g/2$. QED.

If both sets are polytopes, one LP in $\theta,\theta',\nu,\nu'$ computes the exact prospective radius. An extended formulation of $N$ can retain latent shared biases and physical relationships. For a subset of sensors project the joint error set onto those sensor coordinates; do not reconstruct a Cartesian product of marginal ranges unless the resulting outer relaxation is intentionally accepted and charged as conservatism. The earlier box-error theorem follows from $N-N=[-2b,2b]$.

More generally, let $P=\{(\theta,y):y\text{ possible under }\theta\}$ be a compact joint observation graph. The same result is the maximum of $g^\top(\theta-\theta')$ subject to $(\theta,y),(\theta',y)\in P$. This does not require additive errors independent of the parameter, and it is an LP for a polytopic observation graph. For a finite set of structural alternatives, consider pairs of graphs with a shared observed $y$. A scalar target nonlinear in parameters requires further global optimization; a constrained coherent joint answer can require a larger radius than marginal half-widths.

### Correlated experiments and conflicts

For fixed worlds $s$ let $O_s$ be the set of admissible **joint** observations across all experiments. Assume experiments are nondisruptive and selecting a subset $E$ reveals the projection $P_E O_s$. A design is sufficient for a fixed finite query contract iff, for each minimal unacceptable-answer conflict $H$,

$$
\bigcap_{s\in H}P_E O_s=\varnothing.
$$

The proof is the same common-observation argument as Proposition 1. However, the earlier *per-experiment* covering equivalence relies on product observation sets. Here resolving a conflict may require a combination of experiments: two worlds with joint observations $\{(0,0),(1,1)\}$ and $\{(0,1),(1,0)\}$ have identical single-coordinate observation sets, but disjoint joint sets. No individual experiment covers that conflict, while their combination does. One exact finite formulation enumerates minimal resolving experiment subsets for each conflict and requires selecting at least one whole subset per conflict. This can be represented with binary auxiliary variables, but enumerating the subsets may be exponential. Experiment action effects and order-dependent errors require a richer acquisition model.

This is an explicit boundary of the earlier simple set-cover formulation and a reason to preserve joint evidence semantics. See [constructive information](constructive-information.md). No new claim of priority over decision region determination, set-membership or experimental-design theory is made.

## 2. Computing the fixed-normal behavioral quotient

The earlier Proposition 9 characterized the minimum rank through gradients of tight support functions. A constructive reference algorithm for small rational instances is now implemented.

For each fixed normal $A_i$, enumerate the vertices of the dual polyhedron $\{\lambda\ge0:A^\top\lambda=A_i^\top\}$. Its extreme points have linearly independent positive-support columns of $A^\top$, hence at most $n$ nonzero entries for an $n$-dimensional action. Enumerate such supports and solve the resulting linear systems exactly, retaining nonnegative solutions. For a zero direction include the zero dual solution directly (the provided routine is restricted to nonzero normals). Each dual vertex produces an affine form $\alpha+\gamma^\top\theta$. The tight support is their pointwise minimum.

For each distinct form, intersect the prior with all inequalities asserting it is no larger than the other forms. Keep its gradient only when the resulting region has full affine dimension in the prior. The exact rational reference implementation enumerates vertices of bounded polytopes and checks their affine rank; it avoids deciding activity from an arbitrary floating-point sample. Duplicate forms and degenerate dual bases do not affect the resulting span. Take the row span of the retained gradients across all conditions. Add required outcome and observation directions under the assumptions of Proposition 9. This determines the minimum exact linear coordinate dimension, not minimal representation storage or evaluation cost.

A lower-dimensional posterior can yield further reduction. In that case apply the theorem in coordinates of its affine hull, not by testing full-dimensional cells in the original ambient space. Future evidence updates can use the quotient only if the required observation maps and joint error compatibility factor through it, or an additional evidence-update object is retained. An evidence-conditioned quotient is not necessarily sufficient after an intervention or an assumption expansion.

This is an exact **small-instance reference algorithm**. It is exponential in the worst case; it does not yet output an optimized explicit projected polytope, nor implement general multiparametric programming or uncertain-normal behavioral minimality. Relevant prior work includes Gál & Nedoma (1972), [Multiparametric Linear Programming](https://doi.org/10.1287/mnsc.18.7.406), Hladík (2010), [Multiparametric linear programming: Support set and optimal partition invariancy](https://doi.org/10.1016/j.ejor.2009.04.019), and [A Note on Redundancy and Linear Parametric Programming](https://doi.org/10.1057/jors.1975.152). The algorithm is a direct constructive use of established multiparametric LP machinery for the project's rank question.

## 3. Rigorous numerical bounding without trusting a solver's optimality flag

The earlier relaxation inequalities are mathematical upper bounds on exact LP optima, not by themselves rigorously computed numerical upper bounds. The following standard dual-residual procedure closes that implementation gap for bounded rational LPs.

For

$$
v=\max\{c^\top x:Ax\le b,\ l\le x\le u\},
$$

any vector $\lambda\ge0$ gives

$$
v\le \lambda^\top b+\sum_j\max\{r_jl_j,r_ju_j\},
\qquad r=c-A^\top\lambda.
$$

**Proof.** For any feasible $x$, $c^\top x=\lambda^\top Ax+r^\top x\le\lambda^\top b+\max_{l\le t\le u}r^\top t$. The box maximum separates. No dual equality or optimality assertion is necessary. QED.

A floating-point LP solver may propose multipliers. Convert them to nonnegative rational numbers, then recompute the residual and the complete upper bound in exact rational arithmetic using the *original rational model*, not the floating-point rounded model. Valid bounds on all variables are essential. A numerical infeasibility report cannot justify dropping a box; use a verified infeasibility certificate or retain it/report unresolved. This reference implementation stops on a failed numerical solve rather than silently discarding pieces.

A lower bound on a maximum can be established by a rational feasible witness. For a minimax-regret optimum, a witness for one candidate action is not generally a lower bound on the best robust action. An independent lower bound on the outer optimum follows from optimizing a finite set of witnessed regret constraints over the full common feasible action set (or, in the particular benchmark below, proving the candidate simultaneously minimizes cost in every world over that set). A certified upper bound for the candidate and a lower bound for the outer optimum yield an end-to-end gap.

This technique is established rigorous LP bounding, notably Neumaier & Shcherbina (2004), [Safe bounds in linear and mixed-integer linear programming](https://doi.org/10.1007/s10107-003-0433-3). We adopt it to make the existing regret-relaxation theory computationally credible; no novelty is claimed for the bound itself.

## 4. Integrated continuous physical-economic benchmark

### 4.1 Maintained mechanisms and conditions

Two continuously operated devices have actions $a=(a_1,a_2)\in K=[0,1]^2$. Unknown normalized coefficients are

$$
u\in[1,3/2],\quad z\in[0,1/2],\quad v\in[7/4,2].
$$

Their physical outcomes (resource use and residual emissions) are

$$
Y_\theta(a)=(a_1+2a_2,\ 8-3a_1-(3+z)a_2).
$$

All outcomes are nonnegative on the hard action domain. Three conditions/interventions are declared:

- Baseline $c=0$: $a_1+a_2\le u$ and $a_1+a_2\le v$.
- Removal $c=1$: remove the $u$ constraint, retaining $a_1+a_2\le v$.
- Coupling change $c=2$: replace the $u$ constraint by $a_1+(1+z)a_2\le u$, retaining $a_1+a_2\le v$ (redundant in this condition).

The structural parameters persist across conditions; the intervention map is stipulated, not inferred from observational data. The objective for the three tested weights $p\in\{1/5,2/5,3/5\}$ is $J_\theta(a;p)=pY_1+(1-p)Y_2=8(1-p)-r_1 a_1-(r_{20}+r_{21}z)a_2$ with $r_1=3-4p,\ r_{20}=3-5p,\ r_{21}=1-p$. The terms represent normalized consequences, not measured prices.

### 4.2 Heterogeneous, correlated observations

Two idealized instruments measure $y_u=u+b$ and $y_z=z+b$ with a shared unknown bias $|b|\le1/8$. There are no additional independent measurement errors in this example; the shared bias persists. Take the realized observations $(5/4,1/4)$. Then

$$
u=1+z,\quad z\in[1/8,3/8],\quad v\in[7/4,2].
$$

The difference $u-z$ is exactly identified, while $u,z$ individually remain uncertain. The exact enumeration of the extended evidence polytope has four vertices. A rectangular outer approximation replaces the relation with $u\in[9/8,11/8]$ and $z\in[1/8,3/8]$, with the same marginals. It permits $u-z$ in $[3/4,5/4]$, even though the evidence identifies 1. A separate reference calibration at observed zero with error bound $1/32$ restricts the shared bias to $[-1/32,1/32]$, giving $z\in[7/32,9/32]$ and still $u=1+z$. The fixed-data radius of the full-device-2 emissions effect $-(3+z)$ falls from $1/8$ to $1/32$. The capacity $v$ remains unmeasured.

The prospective information width for $u-z$ is zero for the shared-bias model at every realizable observation, by Proposition 11. If only marginal bias bounds were justified, zero width would not follow. Observing $(7/4,1/4)$ instead is inconsistent with the stated prior and bias bounds; exact vertex enumeration detects an empty evidence set. An inconsistency may arise from an omitted mechanism or an invalid observation model; it does not identify which assumption failed.

### 4.3 Behavioral quotient versus intervention scope

On the full-dimensional prior, the baseline literal RHS rank is two ($u,v$), but $v$ is redundant and the exact feasible-behavior rank is one ($u$). Including the physical outcome maps makes the minimum linear rank two ($u,z$). The removal condition makes $v$ relevant; the joint baseline/removal feasible-behavior rank is two, and action–outcome rank is three. The script determines the active gradients exactly by dual-support and region enumeration, and verifies a separate switching-constraint example with both limits in $[1,2]$ where neither is globally redundant.

The posterior relation $u=1+z$ additionally reduces the baseline action–outcome uncertainty to one independent coordinate; the baseline/removal contract still needs $v$. This is a property of the realized evidence, not a license to omit the $v$ mechanism from the intended intervention representation. The varying-normal condition $c=2$ is not covered by the fixed-normal minimal-rank theorem; its constraint is retained explicitly.

### 4.4 Decision under uncertain coupling

Use condition $c=2$. For the joint posterior with $z\in[L,U]$ and $u=1+z$, common feasibility reduces to $a_1+(1+L)a_2\le1+L$: the original inequality can be written $a_1+a_2-1\le z(1-a_2)$, whose hardest case is $L$ on the hard action domain. For the rectangular outer class the common constraint is $a_1+(1+U)a_2\le1+L$.

For the three tested objective weights, $r_1>0$, $r_{20}+r_{21}z>0$ on the posterior, and $r_1(1+L)\ge r_{20}+r_{21}U$ (also implies the analogous inequality with $U$). Therefore prioritizing device 1 maximizes reward over the common feasible set for **each** plausible mechanism, not just for a nominal objective. Consequently

$$
a^*_{\rm joint}=(1,L/(1+L)),\qquad
a^*_{\rm box}=(1,L/(1+U))
$$

are minimax-regret optimal within the respective classes. The same priority argument also applies to each individual world's feasible set, so its oracle uses $b=(1,(u-1)/(1+z))$. The exact regret is the maximum of $(r_{20}+r_{21}z)((u-1)/(1+z)-a_2^*)$ over the maintained class. For joint evidence it is attained at $U$ by monotonicity of the positive factors. For the rectangular family we use endpoint witnesses as rigorous lower bounds and a partitioned relaxation as an upper bound, without requiring a proof that endpoints suffice.

In the LP relaxation retain the correlation $u-z=1$ where justified. Partition $z$ into 16 intervals, introduce $t=zb_2$ with its four McCormick inequalities, and retain $b_1+b_2+t\le u$. The maximum of the exact rational dual-residual bounds over **all** boxes is a certified upper bound on worst regret. A comparator witness evaluated at the proved optimal common action is a lower bound on optimal regret because that action minimizes every world's cost on the common feasible set. Thus the following brackets certify the robust optimum; they are not simply floating-point estimates. Display decimals are rounded summaries; consult the exact code/bounds rather than treating displayed rounding as directed rounding.

| Evidence/class | Weight | Common optimal action | Lower | Upper |
| --- | ---: | --- | ---: | ---: |
| Joint | 1/5 | $(1,1/9)$ | 0.371717172 | 0.371717172 |
| Joint | 2/5 | $(1,1/9)$ | 0.197979798 | 0.197979798 |
| Joint | 3/5 | $(1,1/9)$ | 0.024242424 | 0.024242424 |
| Rectangular outer | 1/5 | $(1,1/11)$ | 0.509090909 | 0.509090909 |
| Rectangular outer | 2/5 | $(1,1/11)$ | 0.260606061 | 0.260606061 |
| Rectangular outer | 3/5 | $(1,1/11)$ | 0.027272727 | 0.027685950 |
| Joint + calibration | 1/5 | $(1,7/39)$ | 0.089055660 | 0.089055660 |
| Joint + calibration | 2/5 | $(1,7/39)$ | 0.046779237 | 0.046779237 |
| Joint + calibration | 3/5 | $(1,7/39)$ | 0.004502814 | 0.004502814 |

Eight brackets coincide exactly as rational numbers in the executed run. The remaining width is about 0.000413223. Bounds are conditional on the maintained model and exact rational input; all nine instances were tested with the same partition count, not optimized for minimum computational cost.

**Separate uncertainty enlargement from actual decision loss.** At $p=1/5$ the box-safe action, when independently evaluated over the *original joint family*, has worst regret larger than the joint-optimal regret by exactly $23/495\approx0.046464646$. Its regret on the larger box class (0.509090909) is not the same as its actual worst regret on the evidence-consistent family (0.418181818). The difference between these latter two numbers is additional conservatism from evaluating against the enlarged class. This is a concrete instance of the earlier decomposition.

### 4.5 Paired optimized economic responses

At baseline and removal conditions the feasible capacities are $u$ and $v$, respectively, both in $[1,2]$. Both marginal rewards are positive on the posterior; the more valuable device receives one unit, and the other receives the remaining capacity. The system-informed optimized value improvement is therefore

$$
G_\theta(p)=J_\theta^*(p,0)-J_\theta^*(p,1)
=(v-u)\min(r_1,r_{20}+r_{21}z).
$$

Use the **same** $\theta$ in both terms. On the joint posterior $u=1+z$. Bounds are computed exactly over the endpoints of $v$ and over the endpoints, switching point and any interior stationary point of the resulting piecewise quadratic function of $z$. At $p=1/5$ the identity of the prioritized device changes at $z=1/4$ inside both posterior ranges; smooth local sensitivity alone is insufficient.

| Weight | Joint identified gain interval | After bias calibration |
| --- | --- | --- |
| 1/5 | $[33/40,147/80]$ | $[33/32,435/256]$ |
| 2/5 | $[147/320,301/320]$ | $[561/1024,905/1024]$ |
| 3/5 | $[1/32,3/32]$ | $[119/2560,207/2560]$ |

The calibrated intervals are narrower but not singletons: bias calibration does not identify the previously redundant capacity $v$. All lower bounds are positive, so the direction of the capacity removal benefit is identified for these three weights despite uncertain magnitude. A baseline-only structural quotient discarding $v$ cannot produce the full intervention response. This connects the evidence, behavioral rank and economic response findings within one common example.

## 5. Reproduction and validation scope

Run from the repository root:

    python -m pip install scipy sympy
    python docs/verify-joint.py

The script was run successfully with Python, SciPy 1.17.0 and SymPy 1.14.0. Its Git blob SHA-1 is 1e1e2a0502090ecac0c76c8deb567df98cd74c04, matching the locally executed file. It checks evidence-polytope consistency, exact behavioral rank (including switching constraints), nine rigorous decision brackets (144 LP dual proposals), actual joint-class loss from rectangularization, and six paired response intervals. It uses SciPy for dual proposals only in the regret calculation; exact rational arithmetic verifies the upper bounds. This does not certify the SciPy software in general. The behavioral enumeration is exact but assumes bounded nonempty primal sets and nonzero fixed normals and currently accepts a full-dimensional box prior. No general adaptive partitioning, large-scale projection, generic outer minimax solver, automatic uncertainty estimation or real-system evidence is implemented.

The example uses synthetic normalized mechanisms, fixed observations, specified error bounds and three objective weights. It does not evaluate all possible measurement histories for the entire decision/response contract or measure acquisition costs or empirical coverage. Proposition 11 is prospective for scalar targets, but the numerical decision and response results are **conditional on the displayed realized observations**. Do not interpret them as a prospective experiment optimization result.

## 6. Next research gates

- G1: extend joint observation graphs to non-product bounded errors with unknown bias, alternative mechanisms and prospective decision/response sufficiency; compare exact projection with low-cost outer approximations and quantify actual information loss. Independent physical evidence must justify the joint error model.
- G2: implement affine-hull reduction for posterior polytopes, an explicit quotient decoder and joint projected-set storage; compare critical-region enumeration, redundant-row detection and extended formulations using actual memory/runtime. Develop a behavior-preserving criterion for varying normals rather than assuming the fixed-normal theorem extends.
- G3: implement general common-action outer minimax optimization with witness-based lower bounds and verified candidate upper bounds, adaptive partition selection and exact/verified infeasibility handling. Test degeneracy where Slater repair fails.
- G5: integrate paired reoptimized value effects and observable outcome correspondences for uncertain matrices; retain the distinction between economic signals of the full system and those of a reduced action domain.
- G4/G6: later connect action-dependent sequential information and local subsystem interfaces, preserving joint latent mechanisms and timing.

The benchmark closes a concrete methodological loop from joint evidence to behavioral relevance, robust physical implementation, rigorous numerical regret and paired economic responses. It does not establish an algorithmic speedup or publication-level novelty; the closest existing set-membership, parametric LP and verified optimization literature should be compared before claims of originality.

## 7. Witness exchange: from a candidate certificate to an outer minimax certificate

The single-mechanism decision example has a special common action minimizing every plausible mechanism's cost on the common feasible set. The following extension removes this shortcut.

### Proposition 12 (certified witness-exchange bracket)

Let $A_\cap$ be a nonempty compact common feasible action polytope, and let $P$ be a compact joint mechanism–comparator graph. For a fixed linear outcome objective with slope $g_\theta$ (minimization convention), assume the slope is continuous on the compact mechanism domain (as in the affine benchmark), so the regret maximum is finite and attained. More generally use a finite supremum and sufficient conditions for the minimization below. Define

$$
r_*=\min_{a\in A_\cap}\max_{(\theta,b)\in P} g_\theta^\top(a-b).
$$

For any finite set $W\subseteq P$ of physically verified witness pairs, the LP

$$
L_W=\min_{a\in A_\cap,t\ge0}\{t:t\ge g_\theta^\top(a-b)\ \forall(\theta,b)\in W\}
$$

gives a lower bound on $r_*$, because the full regret is nonnegative and includes every witnessed constraint. For any independently verified common feasible action $\hat a$, a valid global upper bound $U(\hat a)$ on its regret gives

$$
L_W\le r_*\le R(\hat a)\le U(\hat a).
$$

Retaining the best upper bound and adding verified witnesses gives nested bounds (using exact master optima). Stop only when the upper–lower gap meets the declared tolerance. If a witness search cannot improve the master but the global gap is too large, refine the separation, improve the witness search, or report unresolved. A grid alone never supplies the global upper bound.

For the affine uncertain-matrix class, partitioned McCormick LPs and the exact residual bounds of Section 3 yield upper certificates; exact feasible comparator vertices at chosen parameters yield witnesses. For a small rational master, exact vertex enumeration gives $L_W$ and a feasible candidate. A larger solver can use verified primal feasibility and certified lower bounds instead. This is the usual exchange/cutting-plane principle for semi-infinite optimization, not a new general algorithm. The contribution is implementing both sides of the certificate in the specific outsider-system setting. No generic finite iteration or scalability bound is established by this example.

### 7.1 Competing physical mechanisms

Extend condition $c=2$ of the benchmark with an unknown fixed structural alternative $k=0,1$. Both retain the same evidence-supported constraint $a_1+(1+z)a_2\le1+z$, $z\in[1/8,3/8]$ and $a\in[0,1]^2$. The alternative $k=0$ retains emissions $8-3a_1-(3+z)a_2$; $k=1$ has emissions $8-a_1-(5+z)a_2$. The resource-use feature remains $a_1+2a_2$. Neither displayed observation distinguishes the alternatives. Both outcome maps are physically nonnegative on the hard action domain. At $p=1/5$ their reward slopes are

$$
r_0(z)=(11/5,\ 2+4z/5),\qquad
r_1(z)=(3/5,\ 18/5+4z/5).
$$

The common action domain is $a_1+(9/8)a_2\le9/8$ with the same local bounds. For $k=0$ at $z=3/8$ the preferred common action is $(1,1/9)$, whereas for $k=1$ it is $(0,1)$. Both optima are unique by strict reward-ratio inequalities. There is no action minimizing both costs over that common feasible set. Thus the earlier simultaneous-optimality shortcut does not solve this problem.

### 7.2 Reproducible two-sided optimization

[verify-exchange.py](verify-exchange.py) enumerates exact rational oracle vertices at 33 sample parameters for each of the two alternatives, solely to generate valid witness constraints. The upper bound is computed separately over all 16 parameter boxes and both mechanisms, with no grid-based certification. Each outer master is solved by exact rational vertex enumeration in $(a_1,a_2,t)$. The three iterations were:

| Iteration | Witness rows in master | Candidate action | Lower bound | Best upper bound |
| ---: | ---: | --- | ---: | ---: |
| 1 | 0 | $(0,0)$ | 0 | 3.9 |
| 2 | 1 | $(0,1)$ | 0 | 0.527272727 |
| 3 | 2 | $(261/1496,158/187)$ | 0.500133690 | 0.500133690 |

At iteration 3 the bounds coincide **exactly** as rational numbers, not merely to displayed precision. The certified result is

$$
r_*=\frac{3741}{7480},\qquad
a^*=(261/1496,\ 158/187).
$$

The two-sided certificate demonstrates that the robust compromise does not need to coincide with either mechanism's preferred common action. The 66 sampled exact oracle computations provide legitimate lower witnesses; 96 partitioned LP dual proposals supply independently checked rational upper bounds. The program uses the previously committed rational LP bound and vertex enumeration helpers, and has an explicit unresolved exit if its sampled witness search is inadequate. It was executed successfully; its Git blob SHA-1 is 55d55269d35440f6ced14fe387c45e11981e2b57.

Run:

    python docs/verify-joint.py
    python docs/verify-exchange.py

This is a full outer minimax proof for one nontrivial continuous two-alternative example, not a general-purpose solver: the common feasible set and LP relaxation are coded for the reference system, exact enumeration is small-scale, and sampled separation can stall. Generalization should implement certified primal/dual bounds for the master, automatic common-feasibility constraints, adaptive uncertainty partitions, and a witness search with convergence conditions. A useful benchmark should compare direct robust formulations and established exchange/global-optimization methods; this work does not establish superiority.

## Prospective and sequential extension

[Constructive theory VI](prospective-design.md) distinguishes the fixed-observation examples above from prospective guarantees over all realizable observations. It provides an exact observation-cell vertex test in a fixed-slope, fixed-normal class and a counterexample showing that exact current physical posterior projection may be insufficient for future evidence updates. Variable-matrix and variable-slope prospective design still requires additional verification.

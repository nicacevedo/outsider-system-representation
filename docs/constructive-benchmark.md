# Worked benchmark: information, representation, economic signals and intervention design

[Overview](overview.md) · [Constructive information](constructive-information.md) · [Constructive representation](constructive-representation.md) · [Research agenda](research-agenda.md)

**Status:** fully specified analytical toy benchmark with numerical cross-checks, not an empirical physical system. Its purpose is to isolate epistemic limitations from representation error. The equations and all claims are conditional on the stated system class, bounds, and measurement semantics.

## 1. Physical–economic system

A normalized mitigation device has continuous action $a\in[0,b]$, known capacity $0\leq b\leq1$, and retained outcomes

$$
Y_\theta(a)=(1+a,\ 1-\theta a).
$$

The first component is resource use, the second residual emissions. The unknown fixed effectiveness $\theta\in[-0.2,0.8]$ may be negative (an emissions-increasing intervention) or positive. Both outcomes remain nonnegative on the allowed domain. This is a deliberately simple model, not an assertion about any particular equipment. Physical/economic units have been normalized.

The only initial observation is $Y_\theta(0)=(1,1)$, which is compatible with every $\theta$. The observer knows the objective weight $p\in[0,1]$ before operating:

$$
J_\theta(a;p)=p(1+a)+(1-p)(1-\theta a)=1+d_\theta(p)a,
\qquad d_\theta(p)=p-(1-p)\theta.
$$

Changing $p$ changes valuation, not device behavior. Changing $b$ changes a physical feasibility condition, not the structural effectiveness. The oracle optimal value is

$$
v_\theta(p,b)=1+b\min(0,d_\theta(p)).
$$

The oracle chooses $a=0$ for positive slope, $a=b$ for negative slope, and any feasible action if the slope is zero. For a plausible interval $[\ell,u]$ the common action set remains $[0,b]$.

## 2. Closed-form information-limited regret and decision

Define

$$
A=[p-(1-p)\ell]_+,\qquad B=[(1-p)u-p]_+.
$$

The worst-case regret at $a$ is

$$
R(a;p,b)=\max\{Aa,B(b-a)\}.
$$

This follows by evaluating the two extreme slopes, or by the exact vertex theorem in the companion note. If $A+B>0$,

$$
a^\star=\frac{bB}{A+B},
\qquad
r_*(p,b)=\frac{bAB}{A+B}.
$$

If both are zero, every feasible action attains zero regret. If just one is zero, an endpoint is uniformly optimal. The observer's optimum need not be the unique optimum of any particular plausible physical model. Under this linear model, a zero-slope nominal model could support the intermediate action through a tie-break, but its flat nominal objective would misstate the uncertainty and physical responses.

### Numerical baseline

At $p=0.25,b=1,\ell=-0.2,u=0.8$, $A=0.4,B=0.35$, so

$$
a^\star=7/15\approx0.4666667,
\qquad r_*=14/75\approx0.1866667.
$$

The two nominal endpoint decisions have worst regrets 0.35 and 0.4. A more detailed nominal model choosing a single endpoint does not remove the information limit. Even a perfectly optimized nominal model can be poor relative to the robust benchmark.

For $p\in[0.2,0.4]$, the pointwise regret floor varies with the objective. At $p=0.2,0.25,0.3,0.4$ it is respectively 0.198, 0.1866667, 0.1634286, and 0.0693333. In fact on this range $A=0.2+0.8p$, $B=0.8-1.8p$, and $A+B=1-p$. Differentiation shows the regret floor is decreasing on this interval: the derivative numerator of $AB/(1-p)$ is $0.44-2.88p+1.44p^2$, negative there. Thus the worst pointwise floor is 0.198.

If the representation stores one action for the entire weight interval rather than a query-adaptive decision, the exact worst endpoint slopes are 0.52 and -0.44. The best constant action is $0.44/(0.52+0.44)=11/24$, with worst regret $0.52(11/24)=143/600\approx0.2383333$. The difference from 0.198 is a representation/decoder restriction, not additional epistemic uncertainty.

## 3. Scientific queries beyond regret

For a fixed action $a$, the paired physical effect relative to no mitigation is

$$
\Delta Y_{\theta,2}(a)=-\theta a\in[-ua,-\ell a].
$$

At $a=1$ under initial evidence the effect interval is $[-0.8,0.2]$. Its direction is unidentified; the best unrestricted scalar point estimate has worst absolute error $0.5$. Reporting a nominal reduction as a confirmed result would be invalid.

The marginal value of additional capacity, for the reoptimized objective, is

$$
-\partial_b v_\theta(p,b)=[(1-p)\theta-p]_+.
$$

At $p=0.25$ its identified range is $[0,0.35]$. The sign is nonnegative because enlarging the action set cannot increase a minimized cost; strict positive value is not identified. For a capacity change $b_0\to b_1$, the paired value change is $(b_1-b_0)\min(0,d_\theta)$, not a difference of unrelated extreme values.

This already shows three different information requirements:
- decision regret;
- a numerical estimate of the physical response;
- a justified marginal economic signal.

The first can be zero even when the second and third remain uncertain.

## 4. An optimally designed additional observation

An experiment selects safe test action $e\in[0,1]$ and observes

$$
y=1-\theta e+\nu,\qquad |\nu|\leq0.1.
$$

The underlying $\theta$ is fixed. The observer can choose $e$ and knows its value. Assume the additive resource cost of the experiment is strictly increasing in $e$ (for example $ce$, $c>0$). Any effects of the experiment on the future mechanism are excluded by assumption. At $e>0$,

$$
[\ell(y),u(y)]=[-0.2,0.8]\cap
\left[\frac{1-y-0.1}{e},\frac{1-y+0.1}{e}\right].
$$

An empty intersection is an inconsistency, not a valid certificate. Testing at $e=0$ cannot narrow the interval.

### 4.1 Exact experiment cost for a family of decisions

Require worst regret at most 0.05 for every $p\in[0.2,0.4]$, $b=1$, and every realizable measurement result. For any posterior interval of width $d$,

$$
r_*(p,1)\leq\frac{(1-p)d}{4}.
$$

Proof: if $A$ or $B$ is zero the regret is zero. Otherwise $A+B=(1-p)d$ and $AB/(A+B)\leq(A+B)/4$.

Every posterior interval has width at most $0.2/e$. Therefore for the specified objective family

$$
r_*\leq\frac{0.04}{e}.
$$

The choice $e=0.8$ guarantees the required tolerance. To prove minimality, at $p=0.2$ the slope changes sign at $\theta=p/(1-p)=0.25$. Select the possible observation $y=1-0.25e$. Its posterior includes the symmetric interval $[0.25-h,0.25+h]$ where $h=\min(0.1/e,0.45)$ (at $e=0$ use $h=0.45$). The regret over this subinterval alone is $0.4h$, strictly greater than 0.05 for $e<0.8$. Thus no smaller test intensity suffices.

**Exact minimum test intensity for the decision family: $e_{\rm decision}=0.8$.**

### 4.2 Exact experiment cost for a physical-response query

Additionally require a point estimate of the full-action emissions effect $-\theta$ to have worst absolute error at most 0.1 for every realizable observation. The maximum posterior width is exactly $\min(1,0.2/e)$ for $e>0$: the upper bound is attained by centering the observation at the midpoint of the prior. Thus the worst scalar estimation radius is $\min(0.5,0.1/e)$.

The requirement holds iff $e\geq1$ on the allowed experimental domain.

**Exact minimum test intensity for the joint decision and physical-response requirements: $e_{\rm joint}=1$.**

The increase is not a numerical solver artifact. Broader scientific capability genuinely requires more evidence. If an additional query requires certifying the strict sign of $\theta$ for all realizable observations, neither intensity suffices: posterior intervals around zero can contain opposite signs. A practical indifference band, narrower domain, more informative experiments or honest abstention are needed.

### 4.3 One realized measurement

With $e=1$ and $y=0.4$, the posterior interval is $[0.5,0.7]$. At $p=0.25$, the action $a=1$ is uniformly optimal, so decision regret is zero. The emissions effect remains in $[-0.7,-0.5]$, and the marginal capacity value is in $[0.125,0.275]$. This distinguishes exact decision identification, finite physical uncertainty, and economically relevant marginal uncertainty.

## 5. A finite three-system diagnostic for conflict-cover theory

Consider three structural alternatives and the acceptable actions $C_1=\{a,b\}$, $C_2=\{b,c\}$, $C_3=\{a,c\}$. There is one minimal conflict, $\{1,2,3\}$, even though all pairs intersect. Let three noiseless experiments have observation patterns across the alternatives:

| Experiment | $S_1$ | $S_2$ | $S_3$ | Cost |
| --- | ---: | ---: | ---: | ---: |
| $e_1$ | 0 | 0 | 1 | 1 |
| $e_2$ | 0 | 1 | 0 | 2 |
| $e_3$ | 0 | 1 | 2 | 4 |

Any one experiment resolves the triple conflict. The minimum decision-informative design is $e_1$ at cost 1: if the outcome is 0, choose $b$; if it is 1, choose $a$ or $c$. Full system identification costs 3 via $e_1,e_2$, or 4 via $e_3$. If a further scalar query has system targets 0,1,2 with tolerance strictly below 0.5, every pair conflicts and the minimum cost rises to 3.

This is a deterministic abstract decision example, not a physical dataset. It verifies the exact distinction between decision-specific, broader query-specific and full structural information.

## 6. Reproducibility and checks

The derivations above are analytical. During preparation, the scalar minimax actions and whole-cell optimum were cross-checked using SciPy linear programming; a numerical sweep over weights and realizable observations agreed with the prospective regret bounds (up to discretization error). The [verification script](verify-constructive.py) reproduces these checks and the finite conflict example. Numerical sweeps are not proofs; the exact arguments are in Sections 2–5. No real-system data or empirical validation are claimed.

## 7. Research implications and next experiment

This example closes one conceptual gap: the optimal evidence intensity changes depending on which capabilities the representation must preserve, even with a perfectly specified parametric model and an exact solver. It also supplies a baseline for measuring the cost of compressing an objective domain into a finite action library.

The substantive next benchmark should generalize to multiple coupled devices, unknown structural alternatives and bounded observation noise; preserve a physical mechanism library independently of the action decoder; evaluate common feasible lifting; and vary objective, physical constraints and interventions. Use exact LP/vertex bounds for the first setting and intentionally test violations of the maintained uncertainty class. The present benchmark is too small to establish scalability, empirical validity or novelty relative to existing robust optimization and experimental design literature.

## 8. Diagnostic of structural quotient versus intervention information

Consider three unknown dimensionless parameters $\theta\in[0,1]^3$. Normal operation has a retained response $Y_\theta(a)=a(\theta_1+\theta_2)$ for $a\in[0,1]$, independent of $\theta_3$. The minimal exact linear mechanism coordinate for this query family is $r=\theta_1+\theta_2$, with row span dimension one. If the measurement is $y=\theta_1+\theta_2=1$ without noise, the retained response is exactly identified for all normal actions, although the individual parameters are not.

Now allow a mechanism intervention that disables the second contribution, so that $Y^{i}_\theta(a)=a\theta_1$. The required response span grows from $\operatorname{span}\{(1,1,0)\}$ to $\operatorname{span}\{(1,1,0),(1,0,0)\}$. The existing measurement does not identify the enlarged quotient. In fact $\theta_1\in[0,1]$ and at $a=1$ the intervention response has worst-case scalar estimation error $1/2$. A physically valid additional experiment measuring $\theta_1$ would identify both relevant coordinates, while $\theta_3$ remains irrelevant under the stated query family.

Thus (i) the minimum mechanism dimension changes with intended interventions; (ii) more internal parameters do not necessarily mean more required information; (iii) preserving the normal-operation response exactly does not establish counterfactual fidelity. This example concerns an idealized affine system, not identification of arbitrary nonlinear mechanisms.

## 9. Verification run

The verification script was executed during development using NumPy and SciPy/HiGHS. It completed successfully: 84 scalar LP comparisons, one whole-cell LP comparison, three closed-form assertions (including the cell and realized posterior), enumeration of all eight experiment subsets in the three-world example, and grid checks at five test intensities. The grid worst regrets were 0.19800000, 0.07999982, 0.05333333, 0.05000000 and 0.03999984, respectively. The analytical guarantees do not rely on the grid. The script is a reproducibility aid for this example, not a validated general solver.

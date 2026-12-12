# Constructive theory II: objective-family sufficiency, representation and certification

[Overview](overview.md) · [Constructive information](constructive-information.md) · [Framework](framework.md) · [Worked benchmark](constructive-benchmark.md)

**Status:** restricted, constructive mathematical results and methodology. Proofs rely on the stated assumptions. The results use established minimax regret, convex geometry and parametric optimization tools; novelty of the synthesis remains unverified.

## 1. A tractable physical–economic system class

Choose a finite set of structural alternatives $k\in K$. Conditional on each alternative let the unknown physical/economic parameter $\theta\in\Theta_k(I)$ lie in a nonempty compact polytope determined by evidence. Discard an empty alternative only if its evidence restrictions are justified; an entirely empty library signals inconsistency. Let $c$ specify known external conditions or an explicitly defined intervention. Begin with a finite set of $c$; continuous conditions require additional arguments.

For each $k,c$ assume a nonempty compact polytope $X_k(c)$ of physical actions in a common space $\mathbb R^n$, independent of $\theta$ within structural alternative $k$. Let the vector of retained outcomes be

$$
Y_{k,\theta}(a;c)=F_{k,\theta,c}a+d_{k,\theta,c},
$$

where $F,d$ are affine in $\theta$. Features may include input resources, emissions, economic costs and outputs with stated units; the valuation weights $w\in W(c)$ form a nonempty compact polytope. Scaling must be defined for meaningful error tolerances. The objective is

$$
J_{k,\theta}(a;w,c)=w^\top Y_{k,\theta}(a;c).
$$

The observer sees $w,c$ before choosing $a$ but does not observe $k,\theta$. The same action is feasible for every plausible system only if $a\in X_\cap(c)=\cap_k X_k(c)$. If this intersection is empty, strict common feasibility is impossible under the specified interface. Dynamic policies with recourse are a later extension, not assumed to reduce to this static intersection.

This class separates a change in analyst objective from a change in technology or institution. A policy intervention may alter $X_k,F,d,\Theta_k$ or the observation interface; the relation across baseline and intervention parameters must be explicitly modeled. It is not justified merely by changing weights.

## 2. Exact information-limited regret floor

Fix $c$ and suppress it. Let $v_{k,\theta}(w)=\min_{b\in X_k} w^\top Y_{k,\theta}(b)$ denote the system-informed oracle value. The oracle may choose a different action for each system; it has no extra future observations in this static setting.

For a common feasible action define

$$
R(a,w)=\max_{k,\theta\in\Theta_k}\big[J_{k,\theta}(a;w)-v_{k,\theta}(w)\big].
$$

Then

$$
R(a,w)=\max_{k,\theta,b\in X_k}w^\top F_{k,\theta}(a-b).
$$

The additive offsets cancel in within-system regret, but must be retained for absolute costs and cross-intervention differences.

### Proposition 3 (exact vertex reduction)

For fixed $a$, and any compact weight polytope $C\subseteq W$, the uniform regret is

$$
\sup_{w\in C}R(a,w)
=
\max_{k,\theta\in\operatorname{vert}\Theta_k,\,w\in\operatorname{vert}C}
\left[J_{k,\theta}(a;w)-v_{k,\theta}(w)\right].
$$

**Proof.** For any fixed comparator $b\in X_k$ and $a$, the objective difference is affine separately in $\theta$ and $w$. Since $X_k$ does not depend on $\theta$ or $w$, maximizing first over one polytope and then the other is attained at their vertices. Maximize over $b$ (equivalently solve its oracle optimization problem) and the finite structural alternatives. QED.

For each $k,\theta,w$ vertex combination compute the oracle value by an LP. The minimum uniform regret for a single action on cell $C$ is another LP:

$$
\begin{aligned}
r_C=\min_{a,t}\quad&t\\
\text{s.t.}\quad &a\in X_\cap,\\
&w^\top(F_{k,\theta}a+d_{k,\theta})-v_{k,\theta}(w)\leq t
\quad \forall k,\theta\in\operatorname{vert}\Theta_k,w\in\operatorname{vert}C.
\end{aligned}
$$

Taking $C=\{w\}$ gives the exact information-limited robust decision floor $r_*(w)$. A necessary and sufficient condition for a common action with regret at most $\epsilon$ at this fixed query is $r_*(w)\leq\epsilon$ (compactness gives attainment). If $X_\cap$ is empty, set $r_* =+\infty$.

This is an exact baseline relative to the maintained uncertainty set. It may be expensive: vertex enumeration can be exponential and interval-cost minimax regret LPs can be NP-hard. See Averbakh & Lebedev, [On the complexity of minmax regret linear programming](https://www.sciencedirect.com/science/article/abs/pii/S0377221703005459). Do not claim the formulation is polynomial in a compact inequality description.

**Critical boundary:** if $X_{k,\theta}$ itself changes with the continuous unknown parameter, the comparator depends on $\theta$ and the argument fails. Example: $a=0$ always feasible, comparator $b\in[0,\theta]$, $\theta\in[0,1]$, cost $-(1-\theta)b$. Regret is $\theta(1-\theta)$, zero at both vertices and maximal at the interior $\theta=1/2$. Thus feasibility parameterization must be handled by verified global bounds or explicit additional structure, not naive vertex testing.

## 3. A reusable representation of robust decisions across objectives

Let a representation use a finite polyhedral cover $C_1,\dots,C_L$ of $W$, and store common feasible actions $a_1,\dots,a_L$. On observing $w$, choose an index of a containing cell by a deterministic rule and execute $a_j$. This is a certified **decision decoder** baseline, not a complete physical model. The cells may be shared across conditions; each relevant condition must retain appropriate action and intervention semantics.

For a fixed cover and exact LPs, the smallest uniform regret attainable by a constant action on each cell is $\max_j r_{C_j}$ if every cell's action must be valid throughout that cell. Overlaps are harmless if all cells are certified; if only some are certified, define assignment accordingly and report coverage.

### Proposition 4 (controlled compression of the objective domain)

Assume

$$
D=\sup_{k,\theta,a\in X_\cap,b\in X_k}
\|Y_{k,\theta}(a)-Y_{k,\theta}(b)\|_*<\infty,
$$

where the dual norm is matched to the norm used on weights. Both $R(a,w)$ for every common feasible $a$ and $r_*(w)=\min_{a\in X_\cap}R(a,w)$ are $D$-Lipschitz in $w$: a supremum of functions with a common Lipschitz constant preserves that constant, as does an infimum of functions with the same bound.

If a cell $C$ contains a center $w_0$ and $\sup_{w\in C}\|w-w_0\|\leq h$, choose a pointwise minimax action $a_0$ at $w_0$. Then

$$
R(a_0,w)\leq r_*(w)+2Dh\quad \forall w\in C,
$$

and

$$
\sup_{w\in C}r_*(w)\leq r_C
\leq \sup_{w\in C}r_*(w)+Dh.
$$

**Proof:** Lipschitz bounds yield $R(a_0,w)\leq r_*(w_0)+Dh\leq r_*(w)+2Dh$. The lower cell bound is weak minimax; the upper follows from feasibility of $a_0$ and $r_*(w_0)\leq\sup_C r_*$. QED.

Thus a finite partition with small enough radius can approximate the information-limited regret frontier to a certified additive tolerance, even without differentiability or unique optimal decisions. If the weights range over a high-dimensional space, the number of cells may be enormous. This is a constructive sufficiency bound, not an efficient universal compression theorem.

### Minimum certified library for a prescribed partition

Suppose a library of actions/policies $a_j$ with costs $c_j$ is given. Let $A_{j\ell}=1$ when action $a_j$ is common feasible and $\sup_{w\in C_\ell}R(a_j,w)\leq\epsilon_\ell$. Exact vertex checks give these indicators. Selecting minimum-cost stored candidates is a weighted cover of required cells. If certification or shared model costs are nonadditive, use an explicit cost functional and interaction constraints. This exact finite library selector is a useful baseline, not a substitute for retaining physical response maps. The information conflict cover (companion note) and the decision-library cover solve different problems.

## 4. A structural representation must preserve more than the policy library

Let a candidate physical model retain outcome maps $\widehat Y_m$, a model feasible set $\widehat X_m$, abstraction maps and an executable lifting $L_m$. For each system and query, require:

- **Completeness:** each truly attainable relevant outcome is approximated by a modeled one within $\delta_c$.
- **Soundness:** each returned modeled action can be lifted to a common feasible physical action with outcome discrepancy at most $\delta_s$.
- **Response fidelity:** for baseline/intervention pairs, preserve paired outcome differences, economically meaningful sensitivities and physical invariants separately.
- **Information fidelity:** no model action depends on information unavailable at implementation.

For an $L$-Lipschitz evaluation functional and an $\eta$-optimal modeled action, the standard bound is

$$
R_S\leq L(\delta_c+\delta_s)+\eta.
$$

To measure what modeling adds, compare the certified regret of its decoder with $r_*(w)$, not merely with zero. The additional regret is nonnegative for common feasible actions and may be caused by architectural restrictions, compression, numerical tolerances or lifting. This bound is conservative: exact vertex evaluation can give a sharper decision-specific certificate without requiring that every output be close.

A model may attain the decision floor while representing incorrect physical sensitivities. Therefore no decision-only certificate is a sufficient certificate for the full scientific query contract.

## 5. Exact physical and counterfactual response bounds

For fixed $a,c$ and a scalar physical feature $g^\top Y_{k,\theta}(a;c)$, the identified extrema are obtained by two LPs per alternative (or vertex evaluation). For a paired fixed-action intervention $(a_0,c_0)\to(a_1,c_1)$ with shared parameter $\theta$ and explicitly matched structural alternative, use

$$
\Delta_{k,\theta}=g^\top[Y_{k,\theta}(a_1;c_1)-Y_{k,\theta}(a_0;c_0)].
$$

This is affine in $\theta$ under the maintained assumptions. The exact interval follows from min/max over the same plausible parameter and structural alternative. If the intervention creates new unknown parameters, include their jointly admissible relation rather than assume they are shared.

The effect on **optimized** outcomes is different. Even when each value function is a pointwise minimum of affine functions of $\theta$, the difference of two such minima is not generally convex or concave. Vertex testing is not sufficient. For fixed $w,c$, each comparator polytope has finitely many vertices, so $v_{k,\theta}(w;c)=\min_j l_{kjc}(\theta)$ for affine $l_{kjc}$. To compute a paired optimized-value difference, enumerate pairs of active oracle vertices across the two conditions, restrict $\Theta_k$ by the inequalities establishing those vertices are optimal, and optimize the resulting affine difference by LP on each nonempty region. This is exact but potentially exponential. Optimal physical quantities with nonunique solutions require a declared tie-break or bounds over the entire optimum correspondence. Simultaneously varying $w$ can introduce bilinear region restrictions; do not extend this LP result without further argument.

### Marginal signals

For fixed $\theta$ and $c$, $v_{k,\theta}(w)=\min_b w^\top Y_{k,\theta}(b)$ is concave in $w$. Its directional derivative in direction $d$ is the minimum $d^\top Y$ over the active optimal outcomes (Danskin/envelope theorem for compact action sets and affine dependence). When the optimal outcome is unique, the gradient is that outcome. At a regime boundary the superdifferential is the convex hull of active outcomes. The physically achievable outcomes themselves need not be convex for a more general system.

For constraint RHS perturbations, shadow values are meaningful only under the appropriate sensitivity and normalization conditions. Market prices require institutional assumptions. Preserve finite changes and economically meaningful directions separately; certify a positive direction only if the lower effect bound exceeds a stated indifference band.

## 6. A constructive outer model-selection procedure

For each candidate $m$ and each query family, compute or bound:

1. common feasibility of its lifted actions;
2. decision regret against system-informed oracles;
3. physical outcome and paired response discrepancy;
4. uncertainty-region soundness and width;
5. validity of the observation and intervention interface;
6. cost of construction, evaluation, storage and certification.

For an exact finite candidate set, solve minimum cost among candidates meeting all constraints. With a continuous query domain, use exact vertex checks where applicable; otherwise use verified query nets, active-region enumeration or global bounds. A counterexample is a lower bound on worst error, not an upper certificate. Report certified adequate, certified inadequate or unresolved.

The information radius and regret floors are independent of the preferred candidate. A candidate cannot make them smaller by ignoring evidence, narrowing the evaluation uncertainty set or changing the benchmark information. The gap between the best information-limited answer and the best structured representation is a research quantity in its own right.

## 7. Priority extensions and known limitations

| Extension | Required new argument |
| --- | --- |
| Unknown feasibility matrices | Robust feasibility and regret separation with parameter-dependent comparator sets |
| Dynamic observation and recourse | Common nonanticipative policies, adapted distances, implementable abstraction interfaces |
| Integer and hybrid mechanisms | Nonconvex set approximation, certified discrete feasibility and regime-specific responses |
| Continuous structural alternatives | Coverage, discrepancy assumptions and global separation |
| Nonlinear objectives and risk | Function-class distance, tail and chance constraint control |
| Coupled modules | Propagation bounds or direct system-level verification |
| Unobserved interventions | Causal semantics and additional evidence or partial identification |

The polyhedral theory is a defensible first step, not a solution for arbitrary physical/economic systems. Its exact results and counterexamples establish which generalizations need genuine additional assumptions.

## 8. Selected related literature

- Inuiguchi & Sakawa (1995), [Minimax regret solution to linear programming problems with an interval objective function](https://www.sciencedirect.com/science/article/pii/037722179400092Q): precedent for interval objective coefficients.
- Averbakh & Lebedev, [On the complexity of minmax regret linear programming](https://www.sciencedirect.com/science/article/abs/pii/S0377221703005459): discrete scenarios and compact interval descriptions have different complexity.
- Bertsimas & Caramanis (2010), [Finite Adaptability in Multistage Linear Optimization](https://dspace.mit.edu/entities/publication/7028b0da-1208-4fe5-b075-1b47788eea30): finite policy libraries in multistage uncertainty, distinct from a revealed analyst objective.
- [A Survey of Exact and Approximation Algorithms for Linear-Parametric Optimization Problems](https://arxiv.org/abs/2501.11544) (preprint record): explicit parametric solutions and approximation algorithms across weight spaces.
- Bonnans & Shapiro (2000), *Perturbation Analysis of Optimization Problems*; Rockafellar & Wets (1998), *Variational Analysis*: sensitivity and solution correspondences.
- Royset (2020), [Stability and Error Analysis for Optimization and Generalized Equations](https://doi.org/10.1137/19M1251424): approximation and stability in more general settings.

These results significantly overlap established minimax regret and parametric optimization. The research target is the combined, evidence-limited, physical–economic representation problem, including independently evaluated response and implementation certificates. An application-specific novelty assessment remains necessary.

## 9. Exact structural quotient: which unknown physical coordinates must be retained?

The policy-library construction alone does not meet the original requirement for a reusable physical–economic representation. The following restricted result addresses structural compression directly.

For one structural alternative, let $\theta\in\Theta_0\subset\mathbb R^p$ and suppose every relevant retained physical feature, for every admissible action, condition and intervention, is affine in $\theta$:

$$
Y_\theta(a;c)=Y_0(a;c)+G(a,c)\theta.
$$

Assume the admissible action sets and observation/implementation semantics are independent of $\theta$ in this class, or that every other parameter-dependent quantity required by the query contract is included in the rows of $G$ (this can require separate treatment for feasibility and observation laws). Let

$$
V=\operatorname{span}\{G(a,c)^\top e_j:\ (a,c)\text{ in the declared domain},\ j\text{ retained coordinate}\}.
$$

Choose a full row rank matrix $B$ whose rows span $V$. Write $r=B\theta$. Since every row of $G(a,c)$ belongs to the row span of $B$, there exists $\widetilde G(a,c)$ with $G(a,c)=\widetilde G(a,c)B$. Consequently,

$$
Y_\theta(a;c)=Y_0(a;c)+\widetilde G(a,c)r.
$$

### Proposition 5 (exact query-relative linear structural quotient)

Under the assumptions, for a fixed evidence-consistent set $\Theta(I)$, the joint projected uncertainty set

$$
R(I)=B\Theta(I)=\{B\theta:\theta\in\Theta(I)\}
$$

and the reduced maps above preserve all action-indexed retained outcomes jointly over the declared domain. In particular they preserve oracle objective values, regret for common actions, paired fixed-action counterfactual effects, and identified sets for queries determined solely by these outcome maps and the retained action/observation semantics. For optimized responses preserve the same optimizer correspondence or tie-break. They do not automatically preserve mechanism queries outside the declared rows, unretained latent variables, or the informativeness of future experiments.

**Proof.** Every $\theta$ maps to an $r$ giving identical retained outputs for all actions and conditions. Conversely every $r\in R(I)$ has at least one preimage in $\Theta(I)$, giving the same entire retained response operator. Thus the joint set of possible response operators is identical, not just the marginal ranges. Derived queries depending only on those operators and the common semantics are preserved. QED.

If $\Theta_0$ has nonempty interior, any linear encoding $B'\theta$ that preserves every retained feature for every admissible $\theta$ must satisfy $V\subseteq\operatorname{rowspan}(B')$. Otherwise there is a direction in $\ker B'$ that changes some retained feature, and two sufficiently close interior parameters have identical encodings but different responses. Therefore $\operatorname{rank}B'\geq\dim V$. The constructed $B$ achieves this minimum **among linear encodings of the mechanism coordinates for exact outcome-map preservation**. This is not a lower bound on general nonlinear representation size, bit complexity, model runtime, or the dimension required for only a narrower family of optimal-value queries. For lower-dimensional prior sets work on their affine hull.

In the bilinear feature class $Y_\theta(a;c)=F_{\theta,c}a+d_{\theta,c}$, for finite conditions and polytopal action sets, the row span can be computed using the action vertices or any affine spanning set of each action polytope: $G(a,c)$ is affine in $a$. Nonlinear and continuously indexed interventions may require other span or approximation methods.

### What the outsider actually stores

The observer does not know the true $r=B\theta^\dagger$. The representation stores a **joint projected feasible set** $R(I)$ (or a sound approximation) and the maps $\widetilde G$. Merely storing marginal intervals for the entries of $r$ may introduce impossible combinations and distort economic trade-offs and paired counterfactuals. Projection of a polytope may also be expensive to compute or represent; retaining an extended formulation can be cheaper. Count this cost in the outer problem.

For a mechanism family $k\in K$ construct its own quotient $B_k$ if useful and retain the structural labels and joint maps. Do not merge two alternative structures merely because their projected parameter sets have the same coordinates.

### Information requirement versus representation requirement

If noiseless observations are $y=H\theta$, exact identification of the entire relevant quotient over a full-dimensional prior is equivalent to

$$
V\subseteq\operatorname{rowspan}(H).
$$

This follows by applying the linear-target condition in the [constructive information note](constructive-information.md) to each row of $B$. Thus three different ranks have distinct meanings: $p$ is the number of candidate mechanism parameters; $\dim V$ is the minimum linear coordinate dimension for the declared response maps; and $\operatorname{rank}H$ describes the measurement operator, which may not observe the relevant directions even if its rank is large. Rank equality alone does not establish informativity.

For noisy measurements, use prospective information-width LPs for relevant linear queries; a bounded quotient uncertainty set may support good decisions without point-identifying the quotient. If future measurement design is part of the query family, add relevant experiment prediction/observation maps to the retained span or explicitly retain an evidence-update mechanism. A projection sufficient for current scientific questions need not be sufficient for future learning.

### Approximate structural quotient

For a proposed linear projection $P$ with rows spanning a subspace of $V$, take a known center $\theta_0$ and reconstruct $\widehat\theta=\theta_0+P^\dagger P(\theta-\theta_0)$ using the Moore–Penrose inverse. A sufficient uniform physical feature error bound, in matched norms, is

$$
\sup_{\theta\in\Theta(I),a,c}\|G(a,c)(I-P^\dagger P)(\theta-\theta_0)\|.
$$

For polyhedral $\Theta(I)$ and action domains, finite $c$, and a fixed $P$, a polyhedral norm (e.g. scaled infinity norm) admits exact vertex maximization because the residual is affine separately in $\theta$ and $a$. This gives a computable approximation test for candidate projections. The reconstructed parameter need not be physically admissible; enforce structural feasibility separately or use a joint projected set and an admissible decoder. The outer selection of $P$, approximate equations, computation and certificate is generally nonconvex.

This result is a linear-algebraic specialization of behavioral equivalence, query-induced sufficiency and system reduction, not a claim of a novel rank theorem. It is valuable because it provides a direct, exact model-construction operation—not merely a decision selector—and makes the interaction of the evidence and objective/intervention families explicit.

## 10. December 12 behavioral extension

The literal affine-map quotient in Proposition 5 is not necessarily a minimum feasible-behavior quotient. [Constructive theory IV](behavior-and-certificates.md) gives an exact minimum linear rank for the latter in the fixed-normal polyhedral class, using gradients of canonical tight support values. Additional full-dimensionality assumptions are needed for the corresponding outcome-map necessity result. See [canonical theory](canonical-theory.md) for the current overall specification.

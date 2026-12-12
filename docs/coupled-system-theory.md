# Constructive theory III: uncertain feasibility and certified regret for coupled systems

[Overview](overview.md) · [Constructive information](constructive-information.md) · [Constructive representation](constructive-representation.md) · [Coupled benchmark](coupled-benchmark.md)

**Status:** conditional mathematical results and constructive algorithms, December 11, 2026. This extends the fixed-feasible-set theory to uncertain physical capacity and coupling constraints. Results use robust optimization, LP duality, support functions and McCormick envelopes; no priority or publication-level novelty is claimed. All guarantees refer to the maintained uncertainty class, not arbitrary omitted mechanisms.

## 1. The model and the independent assessment object

Let $k$ index finitely many plausible structural alternatives, $\theta\in\Theta_k(I)$ be a nonempty compact polytope of unknown mechanism parameters consistent with evidence, and $c$ index finitely many declared conditions/interventions. Within each alternative consider

$$
X_{k,\theta}(c)=\{a\in\mathbb R^n:A_k(c)a\leq h_k(c)+B_k(c)\theta\},
$$

$$
Y_{k,\theta}(a;c)=F_{k,\theta,c}a+d_{k,\theta,c},
\qquad J_{k,\theta}(a;w,c)=w^\top Y_{k,\theta}(a;c).
$$

$F,d$ are affine in $\theta$. Assume all $X_{k,\theta}$ are nonempty and uniformly bounded, and $w$ lies in a compact weight polytope $W$. The constraints may include local equipment limits, a shared network bottleneck, mass/energy balances (as pairs of inequalities), and service constraints. The matrix $A_k$ can change across structural alternatives or interventions, but initially not continuously with $\theta$. The observer knows $w,c$ before acting and cannot observe $k,\theta$ unless evidence establishes them. There is no hidden recourse.

The independent assessment object is the joint family of capability relations

$$
\mathfrak G(I)=\{(\{(a,Y_{k,\theta}(a;c)):a\in X_{k,\theta}(c)\})_{c\in C}:k,\theta\}.
$$

The same $k,\theta$ appears in all related conditions; structural changes must have an explicit intervention map. An outer representation may use a coarser physical model or restricted action decoder, but assessment retains the full independently justified uncertainty class. An empty evidence set is inconsistent, not a certificate.

## 2. Common feasibility is an exact robust constraint

Suppress $c$. A common feasible action obeys

$$
A_k a\leq \underline h_k,\qquad
(\underline h_k)_i=(h_k)_i+\min_{\theta\in\Theta_k}(B_k)_{i,:}\theta,\quad\forall k.
$$

Every component is obtained by an LP. This equivalence follows by taking the minimum of each right-hand side over the admissible parameter set. The row minima may occur at different parameters: the resulting constraints are nevertheless exactly equivalent to universal feasibility. Do not use these row minima to fabricate a plausible system for counterfactual prediction. They define an intersection of feasible actions, not necessarily the feasible region of any actual mechanism.

If the intersection is empty, a strict static common-action solution is impossible. Additional evidence or a genuine information-respecting recourse policy may restore feasibility; nominal constraint repair using inaccessible parameters does not.

For continuously uncertain constraint matrices $A_{k,\theta}$ affine in $\theta$, common feasibility is also exactly checked by the vertices of $\Theta_k$, because for fixed $a$ each inequality is affine in $\theta$. However, the comparator's feasible set now depends bilinearly on uncertainty and its action, so subsequent RHS-only results do not automatically extend.

## 3. Proposition 6: exact regret with uncertain capacities and fixed outcome slopes

For this proposition fix a structural alternative $k$, condition $c$ and objective $w$. Suppose $F_{k,\theta,c}=F_{k,c}$ is independent of $\theta$ within the alternative; offsets may depend on $\theta$. Define $g_{k,w}=F_{k,c}^\top w$. The within-system regret cancels the offset:

$$
R_{k,\theta}(a,w)=g_{k,w}^\top a-\min_{b\in X_{k,\theta}}g_{k,w}^\top b.
$$

Define the joint comparator polytope

$$
P_k=\{(\theta,b):\theta\in\Theta_k,\ A_kb\leq h_k+B_k\theta\}.
$$

Then for common feasible $a$,

$$
\sup_{\theta\in\Theta_k}R_{k,\theta}(a,w)
=g_{k,w}^\top a-\min_{(\theta,b)\in P_k}g_{k,w}^\top b.
$$

**Proof.** Maximizing regret over $\theta$ is equivalent to minimizing the comparator cost over all jointly feasible $(\theta,b)$, since the cost of $a$ apart from the canceled offset is independent of $\theta$. The joint constraints are linear. Compactness follows from the prior and uniform action bounds. QED.

For every vertex $w_j$ of a compact objective cell $C\subseteq W$, compute the joint comparator value $L_{kj}$ by LP. The minimum uniform regret for a constant common action is exactly

$$
\begin{aligned}
\min_{a,t}\ &t\\
\mathrm{s.t.}\ & A_k a\leq\underline h_k\quad\forall k,\\
&g_{k,w_j}^\top a-L_{kj}\leq t\quad\forall k,j.
\end{aligned}
$$

**Why only weight vertices?** For fixed $a$, regret is a supremum of linear functions of $w$, hence convex in $w$; the maximum over a polytope equals the maximum at its vertices. This holds even when the feasible comparator depends on $\theta$; it must not depend on $w$ except through the objective. The constant-action-on-cell restriction is explicit. With a weight-adaptive decoder, solve at the observed weight or use certified cells.

This result permits continuous uncertainty in physical capacity, unlike the previous fixed-set theorem. It does not require vertex testing of $\theta$. The joint LP can find adverse parameters in the interior of the original uncertainty polytope because its vertices are in the joint space of mechanism and comparator action.

**Example:** $a\in[0,\theta]$, $\theta\in[0,1]$, objective $-a$. The only common action is 0 and the worst regret is 1. The joint LP chooses the feasible comparator $b=1,\theta=1$.

### Independent versus correlated cost and capacity uncertainty

If $\theta=(u,v)$, $\Theta=U\times V$, outcome slope depends affinely on $u$, and feasible RHS depends only on $v$, one can enumerate the vertices of $U$ and solve a joint $(v,b)$ LP at each, because the comparator feasibility is independent of $u$. This extends the preceding result. If cost and capacity uncertainties are correlated, treating them as independent enlarges the ambiguity set and can give a conservative but physically artificial certificate. Do not call it exact.

## 4. Proposition 7: correlated cost and capacity, a convergent LP certificate

Let $F_{\theta}$ depend affinely on the same $\theta$ that controls the RHS. For fixed $w$ write $g(\theta)=g_0+G\theta$. For common feasible $a$, the worst regret is

$$
R(a,w)=\max_{(\theta,b)\in P}(g_0+G\theta)^\top(a-b).
$$

This is a bilinear maximization over a compact polytope. Naive vertex testing of $\theta$ can fail: the earlier example $X_\theta=[0,\theta]$, $J_\theta(a)=-(1-\theta)a$ has worst regret $1/4$ at $\theta=1/2$ for the common action zero.

Use known coordinate bounds $\theta_i\in[l_i,u_i]$ and $b_j\in[L_j,U_j]$. Partition the parameter bounding box into finitely many boxes $D$ covering $\Theta$. For each nonempty piece $\Theta\cap D$ introduce $z_{ij}$ for $\theta_i b_j$ and the four McCormick inequalities (bounds for the current piece):

$$
\begin{aligned}
z_{ij}&\geq l_i b_j+L_j\theta_i-l_iL_j,\\
z_{ij}&\geq u_i b_j+U_j\theta_i-u_iU_j,\\
z_{ij}&\leq u_i b_j+L_j\theta_i-u_iL_j,\\
z_{ij}&\leq l_i b_j+U_j\theta_i-l_iU_j.
\end{aligned}
$$

Keep the **original linear joint feasibility constraints** on $\theta,b$. The relaxed objective is affine in $(\theta,b,z)$ for fixed $a$:

$$
g_0^\top(a-b)+a^\top G\theta-\sum_{ji}G_{ji}z_{ij}.
$$

Let $\overline R_D(a,w)$ be the LP maximum on the relaxed piece. Every original feasible point has an exact lift, so the relaxation is an upper bound. Every relaxed point projects to a feasible original $(\theta,b)$ because only the objective products were relaxed.

For any point in the box the McCormick inequalities imply

$$
|z_{ij}-\theta_i b_j|\leq (u_i-l_i)(U_j-L_j)/4.
$$

To see this, scale the box to $[0,1]^2$: the upper envelope is $\min(x,y)$, lower $\max(0,x+y-1)$; each differs from $xy$ by at most $1/4$. Degenerate intervals have zero error. Therefore

$$
R_D(a,w)\leq \overline R_D(a,w)
\leq R_D(a,w)+\xi_D(w),\qquad
\xi_D(w)=\tfrac14\sum_{ji}|G_{ji}|(u_i-l_i)(U_j-L_j).
$$

Taking maxima across nonempty pieces yields the uniform, action-independent bound

$$
R(a,w)\leq\overline R(a,w)\leq R(a,w)+\max_D\xi_D(w).
$$

As the maximum parameter-box widths go to zero, the gap goes to zero. This is a constructive approximation certificate even with correlated capacity and cost uncertainty. It is not an assertion of polynomial-time complexity; the number of boxes may grow exponentially.

### Outer optimization and an end-to-end bound

For a finite structural library and a compact weight cell, apply the construction at every structural alternative and weight vertex. The relaxed regret is the maximum of affine functions of $a$ indexed by the finitely many vertices of the relaxed polytopes. Its minimization over common feasible actions is a finite LP (or an equivalent LP with dual variables; an exchange algorithm can generate violated constraints).

Let $r_C$ be the exact best constant-action worst regret, $\bar r_C$ the relaxed optimum, and $\bar a$ a relaxed optimal action. If the uniform maximum relaxation gap is $\xi$,

$$
r_C\leq\bar r_C\leq r_C+\xi,\qquad
R_C(\bar a)\leq\bar r_C.
$$

Consequently the relaxation certifies both action adequacy and an additive upper bound on its excess worst regret relative to the information-limited optimum. If the relaxed LP is solved only to tolerance, include certified primal/dual solver bounds in addition to $\xi$. A feasible original comparator evaluation provides a lower bound on the worst regret of a *fixed* candidate; it is not by itself a lower bound on the optimal worst regret over all actions. The uniform bound $\bar r_C-\xi$ is such a lower bound if $\bar r_C$ is exact (or replace it by a certified lower bound on $\bar r_C$).

### Uncertain constraint matrices: what changes

If $A_\theta$ also depends affinely on $\theta$, McCormick relaxations of the constraints allow comparator points that are not truly feasible at their projected $\theta$. Thus the proof above no longer applies unchanged. A conditional extension is possible with a uniform repair bound: if each relaxed comparator has physical violation at most $\delta$ and $\operatorname{dist}(b,X_\theta)\leq H\delta$ uniformly (e.g. a justified uniform Hoffman-type bound), and $\|g(\theta)\|_*\leq M$, the cost difference due to repair is at most $MH\delta$. Combine this with the product error bound. Existence of a uniform $H$ is a substantive assumption, especially near degeneracy or changing rank. In its absence use global verification or report unresolved; do not assert convergence of the same quantitative certificate.

## 5. Joint regret geometry: the correct object for objective-family certification

For any fixed common feasible action $a$, define the set of physical outcome differences relative to feasible system-informed comparators

$$
D(a,c)=\{Y_{k,\theta}(a;c)-Y_{k,\theta}(b;c): k,\theta,\ b\in X_{k,\theta}(c)\}.
$$

The robust regret is exactly its support function:

$$
R(a,w,c)=h_{D(a,c)}(w).
$$

Hence if two independently evaluated regret-vector sets have Hausdorff discrepancy at most $\epsilon$ in a chosen outcome norm, their regret functions differ by at most $\epsilon\|w\|_*$ for all weights. Convex hulls suffice for these linear support queries, but not for implementability, nonlinear costs or preserving the identity of physical actions. This representation must retain the joint association of a candidate action, its system and its comparator.

If a proposed tractable representation supplies an outer set $D^+(a,c)$ containing $D(a,c)$ and a lower set $D^-(a,c)\subseteq D(a,c)$, then

$$
h_{D^-}(w)\leq R(a,w,c)\leq h_{D^+}(w).
$$

Approximate uncertainty projection, aggregating mechanisms, convexification and numerical relaxations can now be assessed on a common regret scale. The containment must be established, not inferred from nominal similarity. An outer approximation may add impossible combinations and inflate regret; this is a representational or certification conservatism, not evidence of extra physical uncertainty.

## 6. Economic and counterfactual signals with uncertain feasibility

For a physical capacity intervention $c_0\to c_1$, the paired optimized value change at fixed $w$ is $v_{k,\theta}(w,c_1)-v_{k,\theta}(w,c_0)$. It must use the same mechanism. If outcome slopes are independent of $\theta$ and constraint matrices fixed for each $c$, the parametric LP optimal value is piecewise affine in the RHS (assuming nonempty bounded problems). One can enumerate optimal bases in standard form, intersect the critical regions for the two conditions with $\Theta_k$, and optimize the paired affine difference on each resulting region. This is exact with all relevant optimal bases, including degeneracy; alternatively use certified global bounds. With affine cost slopes as well as RHS, the basis value is generally quadratic in $\theta$ and an LP difference argument no longer suffices.

For nested feasible sets $X_\theta(c_0)\subseteq X_\theta(c_1)$ and unchanged objectives, the optimized value of a relaxation is nonnegative, but its strict sign and magnitude may not be identified. A finite capacity change is not a derivative. Shadow prices require regularity, normalization and the correct institutional meaning. For integer/hybrid systems use finite-change responses or explicitly define generalized scarcity measures.

## 7. Integrating with the original representation-design problem

Distinguish three possible restrictions:

- **Evidence choice:** changes which possible systems remain consistent with observations.
- **Structural representation:** changes which joint mechanisms, couplings and physical relationships are retained, approximated, or stored in extended form.
- **Decoder architecture:** changes the common executable decisions that the representation can generate (e.g. a fixed disaggregation rule, a restricted policy class or a finite action library).

For each candidate use the full evidence-supported uncertainty class to evaluate decision regret, physical outcome/response error, counterfactual bounds and feasibility. A small decision regret does not prove physical response fidelity. If the assessment is performed by a separate certifier that uses additional structural information, count its resources and do not attribute its capability to the reduced model alone.

For a fixed query and common feasible decoder action $a_m$ let $r_*$ be the full information-limited minimax-regret floor, and let $r_{\rm arch}$ minimize robust regret within the candidate architecture. Then

$$
R(a_m)-r_*=(r_{\rm arch}-r_*)+(R(a_m)-r_{\rm arch}).
$$

Under attained optima or appropriate finite infima, both terms are nonnegative. This separates architecture loss from algorithmic shortfall. For an upper certificate $\bar R(a_m)$ add the nonnegative certificate conservatism $\bar R(a_m)-R(a_m)$. A change in evidence can change the information floor and the common feasible set, so compare prospective worst performance over all possible acquired observations, not just favorable outcomes.

See the [coupled benchmark](coupled-benchmark.md) for exact finite discrete actions with shared capacity and heterogeneous effectiveness, where these distinctions are calculated by exhaustive rational arithmetic.

## 8. Evidence scope, literature and open research

The LP reduction for uncertain RHS is closely related to robust regret and multiparametric optimization. See Gál & Nedoma (1972), [Multiparametric Linear Programming](https://doi.org/10.1287/mnsc.18.7.406); Gál (1975), [Rim Multiparametric Linear Programming](https://doi.org/10.1287/mnsc.21.5.567); Averbakh & Lebedev (2005), [On the complexity of minmax regret linear programming](https://www.sciencedirect.com/science/article/pii/S0377221703005459); McCormick (1976), *Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems* ([bibliographic record](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA009223.xhtml)); and [An adaptive three-stage algorithm for solving adjustable min-max-regret problems](https://doi.org/10.1186/s13362-026-00192-5) (2026, particularly relevant to adaptive RHS uncertainty).

The constructive certificate in Section 4 combines established mathematical tools in our setting and gives a quantitative uniform approximation error. Its novelty is unverified. Remaining high-value problems: parameter-dependent matrices without a uniform repair constant; continuous observation-dependent policies; causal intervention semantics under unknown structure; joint model/measurement design beyond finite menus; physically grounded discrepancy sets; scalable uncertainty projection and compositional certificates. No general real-system guarantee follows without maintained coverage.

## 9. Proposition 8: finite nonanticipative policies under fixed structural uncertainty

Let $V$ be a finite evidence-consistent set of fixed systems. At the first decision stage choose $u$ based only on the current information. An observation, which may depend on $u$, generates a nonempty successor set $V'\subseteq V$. At stage two select $v$ using the observation history, with $(u,v)\in X_s(q)$ for all systems $s$ consistent with that history. Assume finite actions and a finite set of possible observation cells (possibly overlapping if observations are bounded-error). Assume $J_s(u,v;q)$ and $v_s(q)$ are known assessment quantities; $v_s$ is the oracle optimal value under the same physical and timing constraints but with the system known at the outset. If an oracle has extra future disturbances or information, it is a different benchmark.

For a fixed first-stage $u$, let $\mathcal V(u,V)$ be all nonempty consistent sets produced by realizable observations. If a history has additional consequences not encoded by $V'$ and $u$, retain the full history instead of identifying cells. Define

$$
r(u,V')=\min_{v:\,(u,v)\in\cap_{s\in V'}X_s(q)}
\max_{s\in V'}[J_s(u,v;q)-v_s(q)].
$$

Use $+\infty$ for an empty feasible set. Then the exact finite two-stage information-limited regret is

$$
r_{\rm two}(V,q)=\min_{u\in U(V,q)}\max_{V'\in\mathcal V(u,V)}r(u,V').
$$

Here $U(V,q)$ includes all first-stage safety and admissibility restrictions and the menu of possible first-stage decisions. In particular an unsafe exploratory action is not allowed merely because it generates informative observations.

**Proof:** fixing the first action and observed history, the second action is chosen independently for that history, but must be common to every system consistent with it. A finite policy can select a minimizer in each history. The worst regret over admissible system/observation pairs is the maximum of the branchwise regrets. Conversely any policy must choose some common $u$ and a feasible $v$ in each branch, and hence cannot improve the branchwise optimum. Minimizing over $u$ establishes equality. This works even when cells overlap, since an observer may choose differently after different realized observations. QED.

When the same information can be provided earlier without additional cost, physical disruption or changed admissible actions, earlier revelation weakly improves the optimal robust regret (the policy can ignore the earlier information until it would have arrived). For a fixed query and identical observation maps, a late-information policy cannot outperform a policy told all that information at the outset. A policy with no late information is feasible as a constant recourse rule. Thus the three nested policy classes give the ordering

$$
r_{\rm all\ early}\leq r_{\rm staged}\leq r_{\rm early\ only}.
$$

There is no generic guarantee of strict improvement from late measurements. The [benchmark](coupled-benchmark.md) tests both strict and non-strict cases.

For a finite multistage problem a scenario-tree formulation with explicit nonanticipativity constraints gives an exact reference model when all possible paths are enumerated. Do not let scenario labels determine actions unless they are observable. For uncertain but fixed mechanisms, paths must retain that mechanism rather than independently choosing a new one at each stage. The full information state may need to retain prior actions, system-dependent latent states and accumulated cost; the set of possible system labels alone generally does not suffice for additive costs or regret. Model the experiment policy and its timing as part of the representation. These principles are closely related to adjustable robust optimization and decision-dependent information discovery; see Vayanos, Georghiou & Yu, [Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160) (2025 online, 2026 issue), and [Designing tractable piecewise affine policies for multi-stage adjustable robust optimization](https://doi.org/10.1007/s10107-023-02053-0).

## 10. A structural quotient that preserves uncertain feasibility as well as outcomes

Extend Proposition 5 in the constructive representation note. Within one structural alternative write $h(\theta,c)=h_0(c)+B(c)\theta$ and $Y_\theta(a;c)=Y_0(a;c)+G(a,c)\theta$, with fixed constraint matrices $A(c)$. The relevant literal-coefficient subspace is

$$
V_Q=\operatorname{span}\left(
\{B(c)^\top e_i\}_{c,i}
\cup\{G(a,c)^\top e_j\}_{a,c,j}
\right),
$$

with outcome rows taken over a common declared action domain large enough to contain all feasible actions. If future acquisition is part of the query contract, include the rows of affine observation maps as well. For affine continuously varying constraint matrices, include rows of the maps $\theta\mapsto A_\theta(c)a$ over that domain; equality of these terms preserves constraint evaluations pointwise.

Take a full-row-rank matrix $T$ whose rows span $V_Q$ and store the **joint** projected uncertainty set $\mathcal R=T\Theta(I)$. Every included affine coefficient map factors through $r=T\theta$. Therefore two parameters with identical $r$ give identical feasibility inequalities and outcome maps on the declared domain; conversely every $r\in\mathcal R$ has a compatible preimage. The reduced representation preserves the joint family of feasible action–outcome relations, hence its oracle values, common feasibility, regret and paired responses. When the included observation maps are also preserved and their noise law/sets and dependence are retained, the projection commutes with evidence filtering for those observations: for a filter defined by a condition on $r$, projection of the original filtered set equals filtering the projected set. This is useful for reusing a representation across experiments.

On a full-dimensional prior, $\dim V_Q$ is the minimum rank among linear encodings preserving **every included literal affine map** exactly (the nullspace argument of Proposition 5). It is only an upper bound on the minimum rank needed to preserve feasible relations or a narrower set of scientific answers: redundant constraints can be discarded, different coefficients may encode the same physical behavior, and retaining all action-domain rows can be unnecessarily demanding. Projection can also increase description complexity; an extended formulation that keeps auxiliary variables may be more efficient.

This extension clarifies two different kinds of compression: discard mechanism directions that provably cannot affect any required action/response/observation, or approximate directions that do affect them and certify the induced errors. Do not confuse either with restricting feasible actions using a fixed lifting.

## 11. Conditional inner–outer approximation certificate across changing feasibility

A useful intermediate result for compositional and reduced models is to construct, for every plausible mechanism, inner and outer feasible sets $X^-_\theta\subseteq X_\theta\subseteq X^+_\theta$. The decision-generating inner set can require a common executable lifting, whereas the outer set is used to bound system-informed oracle costs. Suppose approximate outcome maps $\widehat Y_\theta$ are available with a uniform error $\delta_a$ at the implemented action and a uniform error $\delta_b$ on every true feasible comparator, in a specified outcome norm. For $a$ common feasible, define

$$
\widehat R^+(a,w)=\sup_{\theta,b\in X^+_\theta}
w^\top[\widehat Y_\theta(a)-\widehat Y_\theta(b)].
$$

The true regret satisfies

$$
R(a,w)\leq\widehat R^+(a,w)+\|w\|_*(\delta_a+\delta_b).
$$

Proof: evaluate the bound at each truly feasible comparator, apply the dual-norm inequalities, then take the supremum over the larger set. This is a safe upper certificate even if the outer set includes unrealizable comparators. To bound its conservatism, additionally require every outer comparator to have a true feasible counterpart within $\rho$ and $\widehat Y_\theta$ to be uniformly $L$-Lipschitz on that paired domain. Then

$$
\widehat R^+(a,w)\leq R(a,w)+\|w\|_*(\delta_a+\delta_b+L\rho).
$$

This uses an existential comparator repair, not the implementable lifting of the chosen action. The latter must use allowed observations and remain common across plausible mechanisms. For the system-informed comparator the repair is allowed to depend on $\theta$, because the oracle benchmark knows $\theta$. This asymmetry is important: common lifting and comparator bounding solve distinct tasks.

For uncertainty about feasibility, use verified residual bounds and inner constraint tightening to certify actual feasibility; where a uniform repair bound is available, translate residual violations of outer comparators into $\rho$. The same framework can allocate subsystem fidelity using the earlier small-gain bound, but only if its interface constants and constraint margins are justified. Without them, local model accuracy does not prove system-wide feasibility or response accuracy.

For optimized value changes across interventions, if $|\widehat v_\theta(c_i)-v_\theta(c_i)|\leq\epsilon_i$ for the same mechanism and both conditions, the paired change error is at most $\epsilon_0+\epsilon_1$. If a structural model restricts the action set, its native value function may not satisfy either bound, even if it represents every retained action exactly; the coupled benchmark illustrates this failure. For a small increment, dividing by its size amplifies the error. Use explicit marginal-response requirements or valid regularity rather than treating this finite-change result as a derivative guarantee.

## 12. Next research gates

1. Derive verified joint uncertainty and uniform feasibility-repair constants for continuously uncertain coupling coefficients; explicitly test degenerate and switching regimes.
2. Extend the finite nonanticipative reference to noisy, action-dependent observations and a joint physical/experiment state, then test compressed information states against exact small-instance policy benchmarks.
3. Compare the literal-coefficient quotient with more economical behavior-preserving quotients that remove redundant constraints; certify approximation error including common feasibility and reoptimized responses.
4. Develop scalable regret separation and certified lower/upper bounds for the outer problem, including solver gaps. Compare partitioned LPs against global optimization and exact small cases.
5. Measure full resource costs, including independent scientific response modules and certificate generation, in an empirical application; the benchmark's costs are illustrative only.

## 13. December 12 extension and clarification

[Constructive theory IV](behavior-and-certificates.md) supplies a conditional quantitative regret bound for affine uncertain constraint matrices by explicitly repairing relaxed comparators using a uniform strict-feasibility margin. Without a uniform margin, a compact closed joint comparator graph still yields qualitative uniform convergence for the stated affine setting, but not a computable rate or same-mechanism repair. It also characterizes minimum linear rank for feasible behavior with fixed normals, allowing redundant coefficients to be eliminated. These results extend, rather than remove, the restrictions in Sections 4 and 10. See [research audit](research-audit.md) for the validated scope and next implementation gates.

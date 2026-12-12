# Constructive theory I: information sufficiency and minimum-cost experiments

[Overview](overview.md) · [Framework](framework.md) · [Gap-closure theory](gap-closure-theory.md) · [Constructive representation](constructive-representation.md) · [Worked benchmark](constructive-benchmark.md)

**Status:** mathematical derivations for restricted system classes, 2026-12-11. The conflict characterization, measurement-pair bounds and example below are proved here under explicit assumptions. They are not claims of priority or publication-level novelty; related set-membership, test-cover, experimental-design, data-informativity, Helly and minimax decision theory must be compared before making such claims.

## 1. Scientific targets and evidence experiments

Let $S$ be an unknown element of a maintained universe $\mathfrak S$, with initial nonempty plausible set $U_0$. All guarantees are conditional on $S^\dagger\in U_0$, the experiment error model and the query semantics. The experiment is selected by the observer, not by a system-specific oracle.

For a query $q$ define a common answer domain $Z_q$, and an acceptable-answer set for each system:

$$
C_s(q)=\{z\in Z_q:\ell_{q,k}(z,s)\leq\epsilon_{q,k}\ \forall k\}.
$$

For strict decision feasibility and oracle regret tolerance $r_q$, for example,

$$
C_s(q)=\{a\in X_s(q):J_s(a;q)-v_s(q)\leq r_q\}.
$$

For a scalar scientific target $t_s$, $C_s=[t_s-\epsilon,t_s+\epsilon]$. For an interval answer, include soundness and an explicit precision criterion; abstention is not an acceptable precise answer. For a coupled family of questions, use one joint answer domain $Z$ and encode shared coherence and implementability as restrictions on $C_s$. For a separate query family $Q$, the condition is applied to every $q$. This distinction matters.

For fixed evidence, acceptable answers are precisely $\cap_{s\in U(I)}C_s(q)$. Nonempty intersections establish existence, not computational realizability or measurable selection for arbitrary infinite spaces. In the finite/polyhedral setting below explicit rules can be constructed.

## 2. Exact conflict-cover characterization for finite systems

### Assumptions

1. $U_0=\{1,\dots,N\}$ is a finite nonempty system library. The system is fixed throughout acquisition.
2. There is a finite menu of nonadaptive experiments $e\in\mathcal E$. Each has nonnegative additive cost $c_e$ and a known nonempty possible-observation set $O_{e,s}$ in a common observation space for that experiment.
3. For each system $s$, the joint possible outcomes of a selected subset $E$ are exactly $\prod_{e\in E}O_{e,s}$. This is a bounded-error set model with separable observation errors across experiments conditional on the fixed system, not stochastic independence of the structural alternatives. If errors share an unknown bias, add it to the system or use joint observation sets; the theorem's product form then requires reconsideration.
4. Query and decision information, tolerances, and allowed joint answer class are fixed independently of the experiment outcomes.

After observing $y=(y_e)_{e\in E}$,

$$
U_E(y)=\{s\in U_0:y_e\in O_{e,s}\ \forall e\in E\}.
$$

Only realizable outcomes (nonempty $U_E(y)$) are considered.

Call a nonempty subset $H\subseteq U_0$ a **conflict** for query $q$ if

$$
\bigcap_{s\in H}C_s(q)=\varnothing.
$$

It is minimal if no proper nonempty subset is a conflict. Let $\mathcal H$ be the union of the minimal conflict families over required queries (or the minimal conflict family for a single coherent joint answer). Because the system library is finite, this family is finite even if the query set is infinite; discovering it may nevertheless require nontrivial separation over queries.

Say experiment $e$ resolves conflict $H$ when

$$
d_{eH}=1\ \Longleftrightarrow\ \bigcap_{s\in H}O_{e,s}=\varnothing.
$$

### Proposition 1 (exact nonadaptive sufficiency)

An experiment subset $E$ guarantees that every realizable observation admits an acceptable answer for every required query if and only if

$$
\forall H\in\mathcal H,\quad \exists e\in E:d_{eH}=1.
$$

**Proof.** If a conflict $H$ is not resolved by any selected experiment, choose for each $e\in E$ an observation in $\cap_{s\in H}O_{e,s}$. By the product assumption the tuple is possible under every $s\in H$. Thus $H\subseteq U_E(y)$, and a query for which $H$ is a conflict has no acceptable answer. Conversely, if a realizable observation has no acceptable answer for some query, its finite consistent system set contains a minimal conflict $H$. Each observed coordinate belongs to every $O_{e,s}$ for $s\in H$, so none of the selected experiments resolves $H$. Contradiction. QED.

### Corollary 1 (minimum-cost evidence)

Under the assumptions, the exact minimum-cost nonadaptive design for existence of acceptable answers is the weighted covering problem

$$
\begin{aligned}
\min_{x\in\{0,1\}^{|\mathcal E|}}\quad &\sum_e c_e x_e\\
\text{s.t.}\quad&\sum_e d_{eH}x_e\geq1 \qquad \forall H\in\mathcal H.
\end{aligned}
$$

If a conflict is unresolved by every available experiment, no design from this menu can satisfy the requirements. A singleton conflict represents a target impossible even with perfect identification of that system under the allowed answer class. An empty conflict family requires no experiment. The solution is a minimum cost of **informative evidence**, not automatically the cost of a sufficient structural representation or implementable decoder.

This identifies exactly which system distinctions matter. It does not demand full identification, nor does it presume the optimal system model is the most detailed one.

### Scalar and vector targets

For a scalar target with common absolute tolerance $\epsilon$, the intersection of intervals $[t_s-\epsilon,t_s+\epsilon]$ is nonempty iff $\max_s t_s-\min_s t_s\leq2\epsilon$. Minimal conflicts are pairs with $|t_i-t_j|>2\epsilon$. Thus only those pairs must be separated.

For multiple coordinates with independent absolute tolerances and unrestricted vector answers, the same criterion applies coordinatewise. A midpoint vector may not describe a coherent physical system. Enforce coherence in $Z$ if needed; then larger conflicts can arise.

### Convex action/answer sets and Helly's theorem

If $C_s(q)\subseteq\mathbb R^d$ are convex (including a common convex answer constraint), every conflict contains a conflict of cardinality at most $d+1$ by finite-dimensional Helly's theorem. This bounds the combinatorial search for minimal conflicts for a fixed query, but is not a polynomial guarantee when $d$ is variable or $Q$ continuous.

Pairwise overlap is insufficient for decisions: with allowed actions $\{a,b,c\}$ and acceptable sets $\{a,b\},\{b,c\},\{a,c\}$, each pair shares an acceptable action, but all three do not. A query-aware experiment may need to resolve a triple conflict. A similar convex example is given by the three edges of a nondegenerate triangle. Therefore a pairwise target-separation criterion is generally inadequate for common implementability.

If every $O_{e,s}$ is a scalar interval, Helly in one dimension implies $d_{eH}=1$ iff that experiment separates some pair in $H$. Importantly, the bad-answer conflict itself may still have size greater than two.

### Computational approach and certificates

For finite $Q$, find conflicts by testing common feasibility for candidate subsets; for convex polyhedral $C_s$, LP infeasibility certificates can witness conflicts. Solve the covering problem with generated conflict constraints. Given a design, search for an unresolved conflict and add its covering constraint. Exhaustive finite search terminates; heuristic separation without a verified absence of conflicts does not certify sufficiency. For continuous $Q$ use additional structure or validated covering bounds, not an unsupported finite grid.

## 3. Adaptive experiments: exact finite-state recursion

For a subset $V\subseteq U_0$ and remaining experiments $R$, let $\operatorname{good}(V)$ mean every required query has an acceptable answer over $V$ (or a common joint answer exists). Define the finite family of nonempty possible next consistent sets

$$
\mathcal V_e(V)=\{\{s\in V:y\in O_{e,s}\}:y\text{ realizable in }V\}\setminus\{\varnothing\}.
$$

With each experiment used at most once, separable bounded errors, additive cost, and a worst-path cost objective, the exact robust acquisition cost satisfies

$$
F(V,R)=
\begin{cases}
0 & \operatorname{good}(V),\\
+\infty & R=\varnothing,\ \neg\operatorname{good}(V),\\
\min_{e\in R}\left[c_e+\max_{V'\in\mathcal V_e(V)}F(V',R\setminus\{e\})\right]&\text{otherwise}.
\end{cases}
$$

**Proof:** backward induction on $|R|$. The first choice is common to all systems consistent with the history; each outcome selects a feasible successor state, and the continuation is allowed to depend on that observed outcome. With product observation sets, all consistent histories with the same $V,R$ have the same continuation possibilities. QED.

This is a reference dynamic program, potentially exponential. If observation errors are correlated or measurements change the physical system, $V$ alone need not be a sufficient state. Include the latent shared disturbance, intervention history or other necessary state. Repeated experiments, stopping probabilities and stochastic experiment costs require an extended formulation.

Adaptive cost is no greater than the best nonadaptive cost under identical assumptions, because the nonadaptive design can be executed as a fixed policy. No generic strict improvement or submodularity is asserted.

## 4. Continuous bounded-error systems: exact worst-case information width

Consider a partially known physical model whose relevant unknowns are $\theta\in\Theta_0$, a nonempty compact polytope. Let an experiment matrix $H$ be fixed and measurements obey

$$
y=H\theta+\nu,\qquad |\nu_j|\leq b_j.
$$

Bounds are assumed jointly valid; no distribution or independence is required beyond the specified error box. Define the evidence-consistent set

$$
\Theta(y)=\{\theta\in\Theta_0:|H\theta-y|\leq b\}.
$$

For a scalar linear target $t(\theta)=g^\top\theta$, fixed-data lower and upper values are two linear programs. An exact minimax point answer is the midpoint, with radius half the interval width (unrestricted scalar answer).

### Proposition 2 (prospective information radius)

The worst width across all realizable observations is exactly

$$
W_g(H,b)=
\max_{\theta,\theta'\in\Theta_0}
\left\{g^\top(\theta-\theta'):
|H(\theta-\theta')|\leq2b\right\}.
$$

**Proof.** Any pair in the same evidence-consistent set differs in predicted observations by at most $2b$ via the triangle inequality. Conversely, a pair satisfying this bound admits the common observation $y=H(\theta+\theta')/2$, which is within the error box of both. Maximizing proves equality; compactness gives attainment. QED.

Thus the exact prospective minimax absolute error is $W_g/2$. This is a linear program, even though the original question quantifies over every possible measurement result and all compatible mechanisms. The same result holds for a finite family of independent scalar targets with respective tolerances: enforce $W_{g_j}\leq2\epsilon_j$ for all $j$. An infinite family needs additional separation structure. Coherent constrained answers can have a larger minimax radius.

This makes the information-design problem concrete: choose measurement rows under a cost budget to shrink the width of the **scientific targets**, not necessarily all parameter directions. For a linear target with noiseless data, on a full-dimensional prior polytope, exact identification for all feasible observations is equivalent to $g$ belonging to the row span of $H$. Sufficiency follows from $g=H^\top\lambda$; necessity follows by moving a small distance in a nullspace direction from an interior point. For a lower-dimensional prior replace the nullspace by its intersection with the prior's affine direction space.

### Observable linear certificates

If $g=H^\top\lambda$, then the estimator $\lambda^\top y$ has absolute error at most $\sum_j|\lambda_j|b_j$. Minimize this bound over valid $\lambda$. More generally, if $\Theta_0$ lies in a ball of radius $R$ around a known center $\theta_0$, the estimate $g^\top\theta_0+\lambda^\top(y-H\theta_0)$ obeys

$$
|\hat t-t(\theta)|
\leq R\|g-H^\top\lambda\|_*+\sum_j|\lambda_j|b_j.
$$

Here the norm on $\theta-\theta_0$ and its dual are matched. This is a sufficient bound, not necessarily the exact radius with a bounded prior. It shows explicitly how unobserved physical directions and noise amplification compete.

### Correlated targets and counterfactuals

A baseline and intervention target may be $g_0^\top\theta$ and $g_1^\top\theta$. The target for the effect is $(g_1-g_0)^\top\theta$. Apply the same LP to the difference, not independently subtract marginal extreme values. A common unknown additive effect can cancel, but only when the structural assumptions justify the common parameter.

## 5. Information versus computational approximation

Propositions 1 and 2 are information-level results. They do not solve the entire representation design problem. Their outputs are:
- infeasibility of a demanded query family from the experiment menu;
- minimum nonadaptive evidence cost (finite system class);
- an exact prospective information radius (bounded-error linear target class);
- a benchmark for the error a computational representation may add.

If a query is infeasible even with the complete allowed evidence, representation selection cannot repair it. If it is informative, the next question is whether a compact physical/economic model and executable procedure preserve that capability. The companion [constructive representation](constructive-representation.md) develops that step for continuous objective families.

## 6. Literature positioning

Core precedents: van Waarde et al., [Data Informativity](https://doi.org/10.1109/TAC.2020.2966717); Milanese & Vicino (1991), [Set Membership Uncertainty](https://doi.org/10.1016/0005-1098(91)90134-N); Traub, Wasilkowski & Woźniakowski (1988), *Information-Based Complexity*; Casini, Garulli & Vicino, [On Optimal Input Design in Conditional Set Membership Identification](https://usiena-air.unisi.it/handle/11365/4908); [On input design in ℓ∞ conditional set membership identification](https://www.sciencedirect.com/science/article/pii/S0005109806000574); and Vayanos et al., [Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160). Weighted covering, Helly's theorem, minimax recovery and backward induction are established tools.

The precise conflict-cover formulation is a specialization for our query-relative setting. The December 12 audit identified a direct predecessor: Javdani, Chen, Karbasi, Krause, Bagnell & Srinivasa (2014), [Near Optimal Bayesian Active Learning for Decision Making](https://proceedings.mlr.press/v33/javdani14.html), decision region determination and hyperedge cutting. For each answer z the decision region is the set of systems for which z is acceptable; informativity means the compatible set lies inside some region. The finite conflict-cover theorem should not be claimed as a new foundational idea. Its distinct bounded-error nonadaptive cost and physical/economic query specialization need a direct comparison to this literature. See [research audit](research-audit.md). The full problem with unenumerated structural alternatives, unknown observation laws, and arbitrary interventions remains open.

## Joint-error extension (December 12)

[Constructive theory V](joint-evidence-and-certification.md) generalizes Proposition 2 to compact joint error sets and polytopic observation graphs. It also shows explicitly why Proposition 1's per-experiment covering formulation is not valid for arbitrary correlated observation sets: resolving a conflict may require a combination of experiments with individually overlapping observations. The joint projection condition remains exact for nondisruptive subset acquisition.

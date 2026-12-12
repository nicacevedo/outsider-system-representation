# Formal framework

[Back to overview](overview.md) · [Methodology](methodology.md) · [Literature](literature.md) · [Refined foundations](refined-foundations.md) · [Research agenda](research-agenda.md)

**Current scope:** [canonical theory](canonical-theory.md) consolidates the umbrella definitions and explicitly distinguishes full-family availability from invalid issuance. This document retains the original derivations.

**Status:** proposed research abstraction; mathematical statements below are conditional on their stated assumptions. The framework does not imply that its uncertainty sets or certificates are generally computable.

## 1. System, evidence and epistemic uncertainty

Let $S^\dagger\in\mathfrak S$ be an unknown system. The universe $\mathfrak S$ need not be a parametric family. A system specifies mechanisms, feasible behaviors, observation processes and laws of outcomes under admissible actions and interventions. For retrospective counterfactuals, it must also specify or bound the relevant cross-intervention coupling.

A possible realization is

$$
\mathcal B_S(c,i)=\{w:\exists z,\ F_S(w,z;c,i)=0,\ G_S(w,z;c,i)\leq0\},
$$

where $c$ denotes conditions, $i$ an intervention, $w$ manifest variables or trajectories, and $z$ latent variables. Equations can express physical balances, dynamics, logical restrictions, economic equilibrium or institutions. A stochastic realization includes the laws $P_S^{\pi,c,i}$ of outcomes and observations under policy $\pi$. A policy must respect the actual information structure (e.g. $\pi_t$ may use observations through time $t$, not future disturbances or inaccessible states).

Evidence $I=(D,K_{\rm phys},K_{\rm econ},K_{\rm prior},K_{\rm expert},A)$ comprises observations, experiments, knowledge and explicitly declared assumptions. Distinguish established restrictions from empirical relationships, uncertain specifications, literature-derived models and conjectures. Evidence from models with shared assumptions is not independent replication.

Construct a nonempty uncertainty set $\mathcal U(I)\subseteq\mathfrak S$ using applicable physical laws, observation models, statistical confidence regions, structural alternatives and discrepancy envelopes. A possible construction is

$$
\mathcal U(I)=\{S:\ S\in\mathfrak S_A,\ D\text{ is compatible with }P_S^{\rm obs},\ S\text{ satisfies justified bounds}\}.
$$

Statistical compatibility must be specified by an actual procedure, not merely asserted. An empty set indicates inconsistent evidence or assumptions; do not certify vacuously. $S^\dagger\in\mathcal U(I)$ is a coverage premise, not a consequence of notation. Structural misspecification can invalidate it. Bayesian or imprecise-probability extensions are possible but not required.

Keep separate: aleatory uncertainty within a system; epistemic uncertainty over systems; approximation and computational error. In particular a DRO ambiguity set for inputs need not capture structural errors in the physical equations.

## 2. Query contract

A query $q=(c,i,f,\mathcal A,H,r)$ specifies conditions, intervention, evaluation functional, admissible actions/information, horizon and requested response type. Its semantics, units, baseline, policy timing, and acceptable errors must be fixed before assessment. $\mathcal Q$ may be continuous and include unseen objectives, scenarios and mechanism changes. It is not the set of every conceivable question.

Define a typed response operator $\mathcal T_S(q)\in Y_q$ (possibly set-valued). Essential query categories are:

| Category | Target |
| --- | --- |
| Physical | Admissible behaviors, trajectories, balances, capacity and coupling |
| Decision | Optimal value, implemented action, actual cost, regret and feasibility |
| Economic | Scarcity, marginal values, elasticities, substitution, equilibrium and incentives |
| Interventional | Response to actions, changed conditions and modified mechanisms |
| Retrospective counterfactual | Alternative outcomes conditional on actual evidence and latent-state uncertainty |
| Risk | Failure probability, tails, reliability, uncertainty and robustness |

Analyst preferences may change without changing technology; a tax, tariff or market rule may change agent behavior and hence the system itself. Do not conflate these operations. Observational, interventional and retrospective counterfactual equivalence are distinct.

For deterministic systems an opportunity relation retaining the action–outcome association is

$$
\mathcal G_S(c,i)=\{(a,y):a\in X_S(c,i),\ y=\Phi_S(a;c,i)\}.
$$

Its projection $Y_S$ is the attainable outcome set. The relation is stronger than the projection: identical outcome sets can hide incompatible actions. For stochastic systems use action/policy-indexed laws and, where needed, their joint cross-intervention structure. For objectives on outcomes, $v_S(f,c,i)=\inf_{a\in X_S} f(\Phi_S(a;c,i))$ or an appropriate risk functional of the outcome law.

## 3. Representation design

A design $m$ selects evidence, mechanisms, variable sets, coupling, resolution, model forms, fidelity, calibration, uncertainty treatment, algorithms and numerical tolerances.

$$
M_m=\mathcal R(I,m),\qquad
\mathfrak R_m=(M_m,\tau_m,\omega_m,L_m,\Gamma_m).
$$

- $\tau_m$: abstraction to retained states, observations and outcomes, with units and aggregation rules.
- $\omega_m$: translation of conditions and interventions; may be partial if a query is unsupported.
- $L_m$: lifting/implementation of model decisions into real actions or policies using only available information.
- $\Gamma_m$: executable query/answer/certification procedure, including solver tolerance, tie-breaking, recourse and abstention.

Mappings must be well-defined on their certified domains. A lifting that depends on the unknown true system is not an implementable algorithm. Cross-model comparisons use a common outcome/action semantics; otherwise distance or regret can be meaningless.

The design can be modular and adaptive: a shared backbone with a query-dependent fidelity selector $m(q)=\sigma(I,q)$. Adaptive refinement requires compatible interfaces and cross-query coherence, not just individually accurate estimates.

## 4. Loss, certification and the master problem

For each query and criterion define a nonnegative loss $\ell_{q,k}(\mathfrak R_m,S)$ and tolerance $\epsilon_{q,k}$. These are query-specific and may be asymmetric. Noncompensable physical or safety criteria are constraints, not weights that can be traded against unrelated good performance.

$$
E_{q,k}(m;I)=\sup_{S\in\mathcal U(I)}\ell_{q,k}(\mathfrak R_m,S).
$$

A representation is sufficient on $\mathcal Q$ if it is admissible and all $E_{q,k}(m;I)\leq\epsilon_{q,k}$. The core problem is

$$
\begin{aligned}
\inf_{m}\quad &C(\mathfrak R_m;\mathcal Q)\\
\text{s.t.}\quad &E_{q,k}(m;I)\leq\epsilon_{q,k}\quad\forall q,k,\\
&\mathfrak R_m\in\mathfrak R_{\rm adm}.
\end{aligned}
\tag{P}
$$

Cost can be vector-valued (Pareto trade-offs), or scalarized with justified conversions: acquisition, construction, calibration, storage, repeated query computation, validation, implementation and maintenance. Distinguish one-time and per-query costs. Specify the workload or worst-case convention. Admissibility includes justified physical/institutional restrictions and resource and information constraints.

Related but not always equivalent problems: minimize worst normalized loss under a budget (positive tolerances); maximize the weighted measure of certified queries under a budget; construct the resource–fidelity frontier. Define

$$
\mathcal Q_m^{\rm cert}=\{q\in\mathcal Q:E_{q,k}(m;I)\leq\epsilon_{q,k}\ \forall k\}.
$$

Abstention must not count as a successful point answer; distinguish coverage, precision, and query availability. A sound certificate is a proved or otherwise justified upper bound on the loss, not the numerical value of a finite stress test.

## 5. Embedded optimization and robust decisions

For optimization queries let

$$
v_m(q)=\inf_{x\in X_m(q)}J_m(x;q),\qquad
\hat x_m(q)\in\{x\in X_m(q):J_m(x;q)\leq v_m(q)+\eta_q\}.
$$

The solver/selection rule must actually return a candidate. With $\hat a=L_m(\hat x_m,q)$ and $v_S(q)=\inf_{a\in X_S(q)}J_S(a;q)$, for feasible actions define

$$
R_S(\hat a,q)=J_S(\hat a;q)-v_S(q).
$$

Use separate violation loss $V_S$ and require worst-case regret and violation bounds. For strict feasibility, define regret as infinite for infeasible actions, or condition regret on feasibility and enforce a separate hard requirement. If chance feasibility is permitted, the benchmark must use compatible risk and information restrictions. Do not interpret raw cost of an infeasible action as negative regret or a valid improvement.

The oracle benchmark $v_S$ uses system knowledge to choose a policy, not future information unavailable to that policy. It may be unattainable by an outsider; a common robust-policy benchmark may also be reported, clearly distinguished from the oracle.

Bilevel optimization is a specialization of (P). Near-optimal alternatives, robust decisions directly optimized over the common action space, and pessimistic treatment of uncontrolled lower-level tie-breaking can be valuable. One nominal optimum per representation can exclude the best robust solution.

## 6. Mathematical consequences and limits

### 6.1 Identifiability and the radius of information

For metrics $d_q$ on common output spaces and scales $s_q>0$, define the possibly extended pseudometric

$$
d_{\mathcal Q}(S,T)=\sup_{q\in\mathcal Q}d_q(\mathcal T_S(q),\mathcal T_T(q))/s_q.
$$

Zero distance defines exact query-equivalence classes. Approximate equivalence at a fixed tolerance is not generally transitive. Losses for implementation or asymmetric safety need not be metrics.

By the triangle inequality, every point-response operator $A$ in the same output space satisfies

$$
\sup_{S\in\mathcal U(I)}d_{\mathcal Q}(A,\mathcal T_S)
\geq \tfrac12\operatorname{diam}_{\mathcal Q}\mathcal U(I).
$$

Here the distance notation extends to response operators. This is a lower bound, not necessarily an attainable radius. Restricted coherent models and budgets may have larger errors. More computation cannot resolve observationally indistinguishable systems with different query responses. Additional evidence, defensible assumptions, narrower queries or set-valued answers are required.

Example: two systems agree on all observations, but costs of actions $a,b$ are $(0,100)$ and $(100,0)$ respectively. Every deterministic action has worst-case regret 100. A randomized 50/50 action has worst expected regret 50 if randomization is admissible. If no action is feasible in both systems, strict robust feasibility is impossible.

### 6.2 Opportunity-set fidelity across objectives

For nonempty compact sets $Y_m,Y_S$ with Hausdorff distance at most $\delta$ and an $L$-Lipschitz objective $f$,

$$
|\min_{Y_m}f-\min_{Y_S}f|\leq L\delta.
$$

Proof: match each minimizer to a point within $\delta$ in the other set and apply Lipschitz continuity in both directions.

For nonempty compact convex sets in Euclidean space, $d_H(Y_m,Y_S)=\sup_{\|w\|_2=1}|h_m(w)-h_S(w)|$, where $h_Y(w)=\sup_{y\in Y}w^\top y$ is the support function. All normalized linear optimal values therefore determine the convex set. Without convexity, support functions see only closed convex hulls. A device allowing outputs 0 or 100 is not interchangeable with a continuous interval allowing 50.

If a modeled outcome is $\eta$-optimal and a **known feasible implementation** realizes an actual outcome within $\rho$ of it,

$$
R_S\leq L\delta+L\rho+\eta.
$$

This follows by comparing its actual cost to modeled cost and then to the true optimum. Set closeness does not itself provide a realizable lifting.

For action-indexed distributions, define the integral probability metric

$$
d_{\mathcal F}(P,Q)=\sup_{f\in\mathcal F}|\mathbb E_P f-\mathbb E_Q f|.
$$

Uniform discrepancy $\epsilon$ over a common feasible policy space gives expected-cost regret at most $2\epsilon+\eta$ for every $f\in\mathcal F$ (by two applications of the uniform value bound). Requires integrability and matched admissibility. For Lipschitz costs, Wasserstein-1 bounds are useful; threshold events or arbitrary nonlinear risk measures require additional control.

### 6.3 Conservative feasibility and optimality gaps

Suppose known sets satisfy $X_-\subseteq X_S\subseteq X_+$ and objective envelopes $\underline J\leq J_S\leq\overline J$ on the relevant domains. For $\hat a\in X_-$,

$$
LB=\inf_{a\in X_+}\underline J(a),\quad UB=\overline J(\hat a),
\qquad 0\leq R_S(\hat a)\leq UB-LB.
$$

Uniform containment and envelopes over plausible systems provide robust certificates. A computable certified lower bound on $LB$ can replace the exact infimum. Constraint tightening is another special case: if $|g_S-g_m|\leq\delta_g$, then enforcing $g_m\leq-\delta_g$ ensures $g_S\leq0$. Margins require evidence; choosing them solely to improve nominal performance invalidates the certificate.

### 6.4 Economic and response fidelity

Preserve levels, marginal responses, finite changes, curvature and active regimes where required. For smooth constrained optimization under appropriate regularity, the value gradient equals the parameter derivative of the Lagrangian at the solution. For a resource limit $a(x)\leq b$, the derivative with respect to $b$ is $-\lambda$ under the relevant sensitivity assumptions. A multiplier is not automatically a market price; nonconvexity, nonuniqueness, scaling and institutions matter.

If differentiable scalar value functions differ uniformly by at most $\epsilon$ and their derivatives have Lipschitz constants $K_m,K_S$, forward differences at admissible step $h>0$ imply

$$
|v'_m(t)-v'_S(t)|\leq 2\epsilon/h+(K_m+K_S)h/2.
$$

Without regularity, small value errors need not give small derivative errors. For nonsmooth or discrete models use finite perturbations, directional derivatives or correspondences. Check signs with a meaningful near-zero band and magnitudes in consistent units. A finite counterfactual change is not the same as a local marginal effect.

### 6.5 Intervention and counterfactual fidelity

A candidate causal abstraction criterion for matched interventions is

$$
\sup_i d((\tau_m)_\#P_S^{do(i)},P_m^{do(\omega_m(i))})\leq\epsilon_{\rm int}.
$$

Require relevant responses in the retained variables and distinguish discarded intervention information from approximation error. Matching intervention marginals need not identify joint cross-world counterfactuals. Agreement with an abstraction of a simulator does not establish agreement with reality.

For a scalar counterfactual effect $\Delta_S=T_S(q_1)-T_S(q_0)$, bound the difference using the **same** plausible system on both sides:

$$
[\inf_{S\in\mathcal U(I)}\Delta_S,\ \sup_{S\in\mathcal U(I)}\Delta_S].
$$

The sign is established conditionally if the interval excludes zero (or a practical indifference band). Separately bounding the two levels can be conservative and lose dependence. Across many queries retain joint consistency, not only marginal intervals.

### 6.6 Statistical coverage

If $I$ is random and $\Pr_{S^\dagger}[S^\dagger\in\mathcal U(I)]\geq1-\beta$, and the selected representation satisfies all robust requirements on a data-dependent event of probability one, then the simultaneous true-system guarantees hold with probability at least $1-\beta$. If certification fails or abstains on some datasets, explicitly report availability or include that failure probability. Do not misinterpret marginal calibration as uniform conditional or counterfactual coverage.

For $K$ fixed candidate procedures trained independently of $n$ iid validation cases, losses in $[0,1]$ admit simultaneous one-sided Hoeffding bounds $\hat R_m+\sqrt{\log(K/\beta)/(2n)}$. Candidate losses may be correlated across models. Adaptive reuse of the validation set or distribution shift needs additional treatment.

### 6.7 Compositional fidelity

A desirable application-specific bound is $D_{\rm sys}\leq\sum_j\kappa_j\delta_j$, with local errors $\delta_j$ and propagation constants $\kappa_j$. This is a research target, not universal. Feedback, regime changes, nonunique equilibria and unstable interconnections can amplify errors. For a simple contraction $x=F(x)$ with Lipschitz constant $L<1$ and uniform operator error $\delta$, a fixed-point error bound is $\delta/(1-L)$ when both fixed points exist on the common domain. This illustrates why coupling and stability must inform fidelity allocation.

## 7. Adaptive evidence and fidelity

An acquisition strategy $e$ produces new evidence $D_e\sim P_S^e$. Optimize experiment choice and a subsequent design rule $m(I,D_e)$ jointly, accounting for acquisition cost, computation and risk of unsuccessful certification. A robust prospective constraint can require

$$
\inf_{S\in\mathcal U(I)}\Pr_S^e[\ell_{q,k}(\mathfrak R_{m(I,D_e)},S)\leq\epsilon_{q,k}\ \forall q,k]\geq1-\beta.
$$

This is a design objective requiring a justified experiment model. Expected reduction in identified query widths or decision regret is a possible value-of-information criterion; distinguish that from parameter variance reduction. Adaptive model selection should use the full evidence for independent assessment, even when a reduced decision model discards some of it.

## 8. What is established versus proposed

Support-function identities, Lipschitz bounds, triangle inequalities, sensitivity and confidence-set transfer are standard mathematical results or elementary deductions. The combined representation package, query contract, outer problem and adaptive validation architecture are proposed synthesis. The principal open challenge is constructing informative, computationally useful, evidence-supported uncertainty sets and certificates for structurally uncertain interconnected systems. Neither general tractability nor novelty has been established.

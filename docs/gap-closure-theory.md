# Third-stage theoretical refinement: closing the epistemic, dynamic and certification gaps

[Overview](overview.md) · [Framework](framework.md) · [Refined foundations](refined-foundations.md) · [Research agenda](research-agenda.md) · [Gap-driven literature review](gap-driven-literature.md)

**Status (2026-12-11):** proposed refinement and conditional mathematical deductions. This note does not claim that all open research problems are solved. It distinguishes what is definitional, what follows under assumptions, and what must still be established for a concrete system.

## 1. The gaps and the necessary distinction between layers

The earlier master problem is a useful specification, not yet an operational method. Its main unresolved dependencies are:

| Gap | Required resolution |
| --- | --- |
| Coverage and misspecification | Evidence-supported structural alternatives and discrepancy assumptions; falsification and sensitivity analysis |
| Information sufficiency | Identification, finite-sample uncertainty, common feasible answers and decision regret floors |
| Representation sufficiency | Explicit compression, physical structure and interface restrictions |
| Dynamic information | Nonanticipative implementability; information timing and dependence across time |
| Objective and response fidelity | Common action–outcome laws, value and directional/finite-change accuracy, active regime and risk tests |
| Counterfactual semantics | Interventions on mechanisms, policy changes, confounding and cross-world coupling |
| Computational certification | Lower and upper bounds, honest unresolved gaps and separation of numerical error |
| Resource complexity | Workload, cost of evidence, construction and use; no arbitrary scalar fidelity rank |
| Adaptive design | Experiments that distinguish consequential alternatives, with time-uniform or otherwise valid inference |
| Cross-query coherence | Same plausible mechanism across all queries, with explicitly justified uncertainty correlations |

Do not conflate the epistemic question (what conclusions are supported?), representation question (which structure must be retained?), operational question (can an executable action/policy achieve the outcome?), or numerical question (can bounds be computed?). A meaningful project must address each even if the initial testbed simplifies some of them.

## 2. A family of evidence-supported systems, not one assumed uncertainty set

Let $S^\dagger$ denote reality, $I$ the realized observations and background evidence, and $A$ the hard and approximate assumptions. Distinguish hard laws applicable in the stated domain from uncertain constitutive equations, econometric restrictions, sensor error descriptions, and modeling conventions.

Define nested assumption relaxations:

$$
U(I;\delta)=\{S\in\mathfrak S_A:r_j(S,I)\leq\delta_j,\ j=1,\ldots,p\},
\qquad \delta\in\mathcal D\subseteq\mathbb R_+^p.
$$

Here $r_j$ may be a physical discrepancy, a residual of an approximate moment restriction, an observational compatibility statistic or a distance to a reference mechanism. Their units, scale, statistical calibration and physical meaning must be documented. If $r_j$ is a sample statistic, population and sample restrictions must not be conflated. If $\delta'\geq\delta$ componentwise, the sets are nested, assuming the remaining assumptions and residuals are fixed.

A useful implementation separates three levels:

1. **Structured alternatives** $S_k(\theta)$ with physically justified mechanisms and parameters.
2. **Discrepancy neighborhoods** around those alternatives, allowing specified missing or approximate effects while respecting justified invariants, units, couplings and intervention semantics.
3. **Evidence filter** imposing compatibility with observations and experiments, with finite-sample uncertainty where appropriate.

A generic construction is

$$
U(I;\delta)=\bigcup_{k\in K}\{S\in N_{\delta}(S_k):S\text{ passes justified evidence restrictions}\}.
$$

This is not guaranteed to include truth. A discrepancy neighborhood defined only on historical observations is insufficient to certify extrapolation. Unknown mechanisms not expressible in the universe remain outside its guarantee. Report this limitation rather than label a convenient discrepancy radius as a confidence level.

### 2.1 Falsification and breakdown frontiers

Inspired by Masten & Poirier (2020, 2021), define the nonfalsified region $F(I)=\{\delta:U(I;\delta)\neq\varnothing\}$. Its minimal elements (when they exist) describe minimally relaxed specifications consistent with the chosen restrictions. With noisy data, non-rejection is not proof of compatibility with reality; assess test power and sampling uncertainty.

For fixed representation $m$, query $q$, and required losses, define

$$
B_{m,q}(I)=\{\delta\in F(I):\sup_{S\in U(I;\delta)}\ell_{q,k}(m,S)\leq\epsilon_{q,k}\ \forall k\}.
$$

Within the nonempty region, this set is downward closed relative to comparable nested uncertainty sets. Its boundary is a conclusion/representation breakdown frontier. For a scalar effect $\Delta_S$ and positive practical threshold $\kappa$, replace the loss constraint by $\inf_{S\in U(I;\delta)}\Delta_S>\kappa$. Report where the conclusion survives, not merely a chosen radius. A model-specific frontier differs from a frontier attainable by optimizing over all admissible answer strategies.

Do not optimize $\delta$ merely to produce a cheap or favorable answer. External evidence and explicit scientific judgment define admissible relaxation scales. If the baseline is falsified, report that; a minimally relaxed class is an interpretable fallback, not a proof of truth.

### 2.2 Calibration and extrapolation are different problems

Consider measurements $D_j=F_\theta(x_j)+b(x_j)+\nu_j$. Calibration parameters $\theta$, discrepancy $b$, and noise $\nu$ can be confounded. A flexible $b$ can fit the observations without determining $\theta$ or $b$ under a new intervention. Even complete knowledge of a historical input-output function need not determine responses to an unobserved mechanism change.

An elementary bound: if a discrepancy $b$ is known to be $L_b$-Lipschitz on a declared domain and $|b(x_j)|\leq d_j$ at calibration points, then

$$
|b(x)|\leq\min_j(d_j+L_b\|x-x_j\|).
$$

For scalar $b$ the pointwise lower and upper envelopes follow similarly. This follows from the triangle inequality; the difficult scientific task is justifying $L_b$ and the $d_j$ independently, particularly across regime changes. Do not apply smooth extrapolation over discrete structural interventions without a justified metric and continuity assumption.

## 3. Identified target sets, confidence sets, and coherent responses

At the population level let $U_*(P)$ denote the set of systems compatible with the observational/experimental law $P$ and maintained restrictions. For query $q$, the identified set is $T_q(U_*(P))$, not necessarily an interval or a singleton. A sample confidence procedure $U_n(I)$ is a different object; one may aim for pointwise or uniform coverage of the real system within the maintained universe or coverage of a target identified set. Those are different statistical claims.

The joint response set is

$$
\mathcal J_Q(I;\delta)=\{(T_S(q))_{q\in Q}: S\in U(I;\delta)\}.
$$

Marginal intervals lose dependence. For finite counterfactuals evaluate differences in the same $S$, not unrelated extreme models. If an interval is intended as a scientifically valid enclosure, certify both inclusion and excessive width (when possible); never reward unsupported narrowness. If evidence yields a broad identified set, label it as such rather than call the interval method inaccurate simply because it cannot narrow reality.

For fixed evidence, define acceptable answer sets $B_q(I;\delta)=\cap_{S\in U(I;\delta)}\{z:\ell_{q,k}(z,S)\leq\epsilon_{q,k}\ \forall k\}$. A joint selector must also respect the shared structural and policy semantics. Distinguish pointwise existence, jointly coherent existence, measurable selection over evidence realizations, and computationally realizable procedures. An optimal fixed-evidence answer may not correspond to a valid prospective statistical decision rule.

## 4. Information timing is part of the system representation

A physical system should specify not just a trajectory law but the observation interface and permissible policies. Write

$$
\begin{aligned}
x_{t+1}&=F_{S,t}(x_t,a_t,u_t),\\
o_t&=H_{S,t}(x_t,\nu_t),\\
a_t&=\pi_t(h_t),\quad h_t=(o_{0:t},a_{0:t-1}).
\end{aligned}
$$

Observation timing can be different; specify it explicitly. A common $\pi$ must be executable for all plausible $S$ using the observable history, not a system-specific oracle.

### 4.1 Minimal example: identical marginals, unequal attainable economic value

Let $D\in\{0,1\}$ be equiprobable and choose $a\in\{0,1\}$ with cost $|a-D|$. If $D$ is observed before the action, $a=D$ yields expected cost zero. If it is not observed until after the action, every independent action (including randomization) has expected cost $1/2$. Identical demand marginals and physical action sets do not imply equivalent decision opportunities.

Nested/adapted distances (Pflug & Pichler) account for information timing when comparing multistage stochastic models. They can bound optimal value differences under specified Lipschitz and problem-structure assumptions; they do not automatically handle arbitrary controlled transitions, unknown mechanisms, or physical feasibility. In general compare policy-indexed joint laws and information-preserving interfaces.

Approximate information states (Subramanian et al., 2022) and predictive state representations (Littman et al., 2001; Singh et al., 2004) suggest a history representation retaining the predictions needed for future actions. Their sufficiency is relative to the controlled process, objective/reward class, observation support and approximation guarantees. Prediction of observed futures is not automatically identification of interventions absent from the data.

### 4.2 Fixed structural uncertainty versus stagewise ambiguity

If a parameter $\theta$ is fixed but unknown, allowing a new independent $\theta_t$ at every stage changes the possible systems. A rectangular relaxation can simplify robust dynamic programming but introduce impossible combinations and destroy the modeled value of learning. Preserve shared parameter/mechanism dependencies over time, across modules, and across interventions. Compare rectangular and nonrectangular models explicitly if tractability requires a relaxation.

Simple deterministic illustration: two periods, $\theta\in\{-1,+1\}$ fixed, and output $y_t=\theta$. The sum of squared consecutive changes is zero in either system. A stagewise uncertainty set allows $(y_1,y_2)=(-1,+1)$ and a value of four. This is an approximation of the uncertainty set, not a physical effect.

### 4.3 Common implementation and recourse

Adjustable robust optimization, feedback refinement, and partially observable control are essential precedents. The correct quantifiers are existence of a single admissible policy followed by all plausible systems and disturbances, with actions adapted only to allowed histories. In a static robust decision with strict feasibility, use $a\in\cap_{S\in U}X_S$; with recourse, distinguish here-and-now decisions, observations, and executable recourse. A projected feasible set based on $\forall S\exists$ system-specific disaggregation does not establish the existence of an implementable common disaggregation.

For an oracle benchmark, specify whether the policy designer knows $S$ but still observes only the permitted histories, or whether it also has additional information. Report both when informative; otherwise regret can mix structural ambiguity with clairvoyance advantage.

## 5. Physical/economic and counterfactual fidelity

Keep the action–outcome relation, not only the outcome set. If the retained quantities are $Y=\Phi_S(a)$, objective weights may change without changing $\Phi_S$; a tariff or mechanism intervention may change $\Phi_S$, the feasible set, equilibrium rules or the information interface. The query contract must state which.

### 5.1 Response guarantees

For an intervention or parameter change from $c$ to $c+h$, if both modeled levels are within $\epsilon$ of the corresponding levels in the same system, the finite-change error is at most $2\epsilon$. For forward difference the error due to these level bounds is at most $2\epsilon/|h|$. A bound on local curvature/derivative regularity can add a finite-difference truncation term. This exposes the need for explicit marginal-response testing or verified regularity. Do not infer accurate derivatives from small level errors alone.

For a fixed cost weight $w$ and unique smooth optimizer, value gradients may reveal optimized quantities via envelope results. At nondifferentiable points, the derivative may be directional and the optimal response set multivalued. Use economic shape restrictions where justified (convexity, concavity, monotonicity, substitution, conservation), but never enforce an assumed sign to create an apparently validated finding. A dual multiplier is a sensitivity under a specified model, normalization and regime, not necessarily a market price or causal effect.

If an objective family is restricted to normalized linear weights, support functions determine convex hulls. Additional constraints, nonlinear objectives, risk and integer modes can require more detail. A finite net plus verified Lipschitz constants may certify broader query domains; finite testing alone cannot.

### 5.2 Observational, interventional and retrospective counterfactual targets

Observational fit $P(Y|X)$, interventional law $P(Y|do(X))$, and same-unit counterfactuals conditional on actual evidence are distinct. Different causal models with identical interventional marginal distributions may disagree on cross-world coupling and individual effects. A query with no empirical intervention support needs stated invariance, transportability, confounding sensitivity or physical mechanism assumptions; otherwise it may remain partially identified. When a structural intervention changes the model topology, define its low-level and high-level semantics explicitly, or declare the query unsupported.

For scalar effect $\Delta_S=T_S(q_1)-T_S(q_0)$, the lower and upper bounds must optimize over the same $S$ in both terms. For equilibrium queries specify a selection rule or return an equilibrium correspondence. Multiple equilibria, changing strategic behavior and endogenous prices are not merely solver uncertainty.

## 6. A genuinely computable certification layer

For each candidate and query, distinguish the worst-case loss $E_{m,q,k}=\sup_{S\in U}\ell_{q,k}(m,S)$ from computational bounds

$$
\underline E_{m,q,k}\leq E_{m,q,k}\leq\overline E_{m,q,k}.
$$

An adversarially found scenario gives a lower bound. A valid relaxation, analytic error envelope, exhaustive finite enumeration or verified global optimization can give an upper bound. A local solver or random scenario maximum is not automatically an upper bound. For finite enumerated systems, exactness is only relative to that library. Distinguish oracle cost bounds in regret calculations: a feasible primal optimum approximation is an upper bound on minimization value; using it as a lower bound can understate regret.

Use three-way reporting:

| Status | Condition | Implication |
| --- | --- | --- |
| certified adequate | upper loss bound $\leq$ tolerance | conditional adequacy |
| certified inadequate | lower loss bound $>$ tolerance | witnessed failure |
| unresolved | bounds straddle tolerance | refine certification or abstain |

An empty uncertainty set means the evidence/assumptions are inconsistent and is never a certificate. Infeasible actions must not be reported as cheap or superior. Certification has its own resource cost and possible failure.

### 6.1 Statistical and adaptive validity

A prospective confidence set with $\Pr_{S^\dagger}(S^\dagger\in U_n)\geq1-\beta$ can transfer simultaneous robust guarantees to the real system conditional on maintained assumptions. If the certificate is valid only when issued, the probability of an incorrect issued certificate is bounded by coverage failure (and any additional certificate failure probability). This is not automatically the conditional error rate given issuance. Report availability separately.

For adaptive experiments, repeated fixed-time intervals do not justify arbitrary stopping; confidence sequences, valid sequential tests or predeclared stopping/calibration protocols are options under their own assumptions. For held-out empirical losses, split data or control multiplicity and adaptive reuse. Conformal prediction or risk calibration cannot alone infer missing structural mechanisms or unobserved counterfactuals; marginal coverage is not uniform conditional coverage. The loss to be calibrated must be observable or identified/bounded under justified assumptions.

## 7. Experiment design should target disagreements that matter

Existing optimal experimental design has distinct criteria for parameter precision, model discrimination, predicted quantities, and decisions. Use a query-centric criterion rather than simply maximizing information about every parameter.

For fixed evidence define a worst-case diameter of the joint target response set or an achievable regret floor $r(I)$. For a deterministic bounded-noise experiment $e$ with admissible observation set $\mathcal Y_e(I)$ and posterior-compatible set $U(I,y;e)$, a robust acquisition rule could solve

$$
\inf_{e:C_e\leq B}\ \sup_{y\in\mathcal Y_e(I)} r(I,y;e).
$$

Alternatively use an expected reduction under a justified Bayesian law, or a prospective frequentist risk criterion. These are not equivalent. Include the cost and physical safety of experiments, possible outcomes, and the option of stopping. Do not assume greedy selection or diminishing returns without a theorem.

Two mechanisms that differ only on irrelevant outputs need not be distinguished. Conversely an experiment that separates systems with opposite intervention effects may be more valuable than one that greatly reduces overall parameter variance. This connects query-induced equivalence, model discrimination (Atkinson & Fedorov), goal-oriented design, and decision-dependent information discovery (Vayanos et al.).

## 8. Resource complexity and common architecture

A meaningful resource functional has components: acquisition and experimental burden, model construction and expert effort, storage/description, calibration, certification, online query runtime, implementation and maintenance. A workload distribution or worst-case query convention is required for repeated-query costs. Report resource vectors or justified conversions; do not equate model dimension with total cost. Minimum description length and rate–distortion theory motivate compression, but observational coding efficiency alone does not establish intervention or decision adequacy.

A reusable representation should encode a shared set of structural primitives, admissibility rules and observation/action/intervention interfaces. Query-specific refinements may activate different modules if they share semantics and uncertainty dependencies. The architecture should permit a direct robust-policy baseline and a lookup-table baseline, counted fairly. Neither a black box nor a physically detailed model is intrinsically sufficient.

## 9. The recommended next mathematical target

Do not seek a universal theorem for arbitrary systems. Start with a finite structural library or bounded polyhedral family with:
- partial observations and explicit bounded or probabilistic noise;
- fixed unknown mechanisms, known physical restrictions, and a declared discrepancy family;
- common implementable action or policy interface;
- bounded objective weights, physical and economic outputs, and finite mechanism/condition interventions;
- exact or verified bounds on regret and response discrepancies;
- explicit resource cost and an independent hidden-system evaluation protocol.

Develop the **information–representation–certification frontier**: the attainable trade-off between evidence cost, representation resources, query accuracy and certified domain. Add assumption-breakdown frontiers as an independent reporting dimension, not something the outer optimizer can shrink to improve its result.

A publishable contribution could characterize this frontier for a specified class, give new necessary/sufficient conditions or computable bounds on common implementability, and demonstrate a new method against strong existing baselines. The general framework and elementary examples do not by themselves establish novelty.

## 10. Research obligations that remain open

- How to justify structural discrepancy bounds outside observed regimes.
- How to construct informative uncertainty sets with meaningful coverage when the true system is not represented by a finite library.
- How to guarantee common lifting and preserve economic/counterfactual responses for nonlinear, hybrid, interconnected systems.
- How to propagate module errors and uncertainty dependencies without excessive conservatism.
- How to establish simultaneous guarantees over continuous query families at affordable cost.
- How to separate genuinely new theory from data informativity, robust control, goal-oriented reduction, optimal recovery and structural econometrics.

These are explicit research problems, not gaps that can be closed by a literature citation alone.

## December 12 consolidation

[Canonical theory](canonical-theory.md) now specifies separate false-issuance and availability constraints for prospective evidence acquisition and distinguishes these from conditional error given issuance and deployment risk. The [research audit](research-audit.md) records the scope of validated results and explicit open gaps. [Constructive theory IV](behavior-and-certificates.md) adds conditional discrepancy transfer, uncertain-matrix comparator repair and behavioral compression.

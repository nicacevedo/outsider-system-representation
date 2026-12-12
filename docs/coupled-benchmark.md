# Coupled-device benchmark: exact evidence, decision, representation and response trade-offs

[Overview](overview.md) · [Coupled-system theory](coupled-system-theory.md) · [Constructive information](constructive-information.md) · [Verification code](verify-coupled.py)

**Status:** reproducible synthetic analytical benchmark, 2026-12-11. All numerical values below are exact rational arithmetic or explicitly rounded displays of such values. This is a finite-action physical model by definition, not a grid asserted to approximate a continuous device. There are no empirical measurements, measured runtime-cost comparisons or claims of application-specific validation. The purpose is to test distinctions in our theory under transparent assumptions.

## 1. System and evidence

Two mitigation devices share an uncertain capacity limit. Actions $a=(a_1,a_2)$ are integer units from 0 to 4 per device. The unknown system is $s=(k,B)$ with orientation $k\in\{0,1\}$ and shared baseline capacity $B\in\{4,6\}$. The initial evidence is consistent with all four systems. Let

$$
g_0=(3,1),\qquad g_1=(1,3).
$$

A known intervention $c\in\{0,1\}$ increases the bottleneck by one unit if $c=1$. The action space and physical output map are

$$
X_s(c)=\{a\in\{0,1,2,3,4\}^2:a_1+a_2\leq B+c\},
$$

$$
Y_s(a)=(a_1+2a_2,\ 24-g_k^\top a).
$$

The first feature is normalized operating resource use; the second is residual emissions. Both are nonnegative on the declared domain. The four systems share the same functional form but differ in module effectiveness and shared feasibility. The identity $g_{k,1}+g_{k,2}=4$ is known; which module is more effective is not. This known relation must not be replaced by independent coefficient intervals as if their combinations were all real systems.

The observer sees the analyst's objective weight $p$ and the intervention $c$ before choosing a decision but has no further recourse or hidden access to $s$. The objective is

$$
J_s(a;p)=pY_{s,1}(a)+(1-p)Y_{s,2}(a),\qquad
p\in\{1/5,2/5,3/5,4/5\}.
$$

The query family is finite (eight decision queries, four capacity-response queries, and two fixed-action physical probes). The continuous-weight extension belongs to the theory, not this benchmark's exact results.

## 2. Information acquisition

The observer may choose a nonadaptive subset of three idealized, noiseless, safe tests:

| Test | Revealed observation | Assumed acquisition cost |
|---|---|---:|
| Orientation | $k$ | 2 |
| Capacity | $B$ | 1 |
| Aggregate | $g_{k,1}+g_{k,2}=4$ | 1 |

All costs are illustrative resource units. The aggregate test is intentionally redundant: its observation is the same in every initially plausible system. Tests reveal information without changing the underlying mechanism.

For a selected test set $E$, partition the four systems by their joint observations. A nonempty cell $V$ represents the posterior-consistent systems. Evaluate **every** possible observation cell, not just one favorable result.

## 3. Decoder architectures and independent scientific answers

Three decision architectures are allowed:

- Full: every common feasible action.
- Balanced: actions with $a_1=a_2$ (an aggregate total with fixed balanced lifting).
- First-only: actions with $a_2=0$.

For each observation cell, objective and condition compute the exact minimax-regret decision within the architecture:

$$
r_m(V,q)=\min_{a\in X_m\cap\bigcap_{s\in V}X_s(c)}
\max_{s\in V}[J_s(a;p)-v_s(p,c)],
$$

where the oracle $v_s(p,c)$ always optimizes over the full feasible action set. Lexicographic action tie-breaking makes the calculation reproducible. This is the best possible decoder in the specified restricted action class **using the full evidence and evaluator**, not a guarantee that a standalone reduced simulator can generate that decoder. Report the maximum of $r_m$ across observation cells and decision queries.

Two distinct scientific targets are evaluated:

1. Fixed-action effects on emissions for $a=(2,0)$ and $(0,2)$ relative to no action. Both are feasible for every world. Their true values are $-2g_{k,1}$ and $-2g_{k,2}$.
2. Paired, reoptimized capacity gain $G_s(p)=v_s(p,0)-v_s(p,1)$ at each weight. Use the same system in both terms.

For each scalar query and observation cell the exact identified interval is computed, and its half width is the minimum worst absolute error of an unrestricted point estimate. The benchmark reports the largest such radius for each target family. These are **information floors computed by a full structural response evaluator**; they are not automatically the prediction error of the restricted decision architecture. A midpoint is not necessarily a possible physical mechanism, and independently calculated midpoints do not generally constitute a coherent structural model. The exact identified intervals and full jointly compatible worlds are retained by the evaluator.

## 4. Exact prospective results

The redundant aggregate experiment never improves any error in this model; omitting it leaves four useful designs. All rows below use the full evidence-supported response evaluator.

| Information acquired | Acquisition cost | Full decoder worst regret | Balanced worst regret | First-only worst regret | Physical radius | Capacity-gain radius |
|---|---:|---:|---:|---:|---:|---:|
| None | 0 | 4.4 | 4.8 | 7.4 | 2 | 0.1 |
| Capacity | 1 | 3.6 | 4.0 | 7.4 | 2 | 0.1 |
| Orientation | 2 | 1.2 | 4.8 | 7.4 | 0 | 0 |
| Orientation + capacity | 3 | 0 | 4.0 | 7.4 | 0 | 0 |

The entries are exact terminating decimals. The full decoder is the information-limited decision benchmark because it exhausts every allowed common feasible action. With full information, its regret is zero. The reduced decoder losses remain strictly positive even with exact information.

The physical and economic response tables for each world (weights ordered $1/5,2/5,3/5,4/5$) are:

| World $(k,B)$ | Probe effects | Capacity gain vector |
|---|---|---|
| $(0,4)$ | $(-6,-2)$ | $(2/5,0,0,0)$ |
| $(0,6)$ | $(-6,-2)$ | $(2/5,0,0,0)$ |
| $(1,4)$ | $(-2,-6)$ | $(3/5,1/5,0,0)$ |
| $(1,6)$ | $(-2,-6)$ | $(3/5,1/5,0,0)$ |

The capacity gain is independent of the baseline capacity **for these specific discrete values and query domain**, despite capacity being important for decision quality. This is not a universal physical property. It demonstrates why information about a constraint can be valuable for implementation without being necessary for a particular economic counterfactual. Orientation alone identifies both selected scientific response families but does not remove all decision regret.

### A witnessed action and oracle comparison

With no tests at $p=1/5,c=0$, the full decoder selects $(2,2)$ with worst regret $22/5$. The four system-informed values (worlds in table order) are $52/5,48/5,56/5,10$. The action's outcome is $(6,16)$ in both orientations, giving cost $14$. Its regrets are $18/5,22/5,14/5,4$. This is one concrete illustration of the information limitation, not merely a model fit statistic.

## 5. Aggregation can erase a scarcity signal even under perfect identification

For balanced actions $a=(t,t)$, the physical outcomes simplify exactly to

$$
Y_s(t,t)=(3t,24-4t).
$$

Orientation is invisible to the balanced physical model. That model is an exact structural quotient **on its restricted action domain**. Its feasible integers satisfy $t\leq\lfloor(B+c)/2\rfloor$. Because $B\in\{4,6\}$ is even, increasing capacity by one unit does not expand this restricted action set. Therefore its native reoptimized capacity gain is exactly zero at every weight and every world.

In the full system, the capacity gain can be $3/5$. The native balanced model's maximum capacity-gain error is therefore $3/5$ **even with complete knowledge of the physical parameters**. The first-only model similarly reports zero gain because it cannot use capacity above its local limit of four units. Both models lack support for the whole fixed-action probe domain; the balanced model cannot lift either asymmetric probe, and the first-only model cannot lift the second. An external evaluator can report the full-system responses, but its information, representation and execution resources must be counted. A cheap restricted decision model plus an expensive full-system response evaluator is a package, not a cheap standalone sufficient representation.

This counterexample directly addresses the original scientific concern: an internally correct physical simplification can be economically misleading when it alters the feasible opportunity structure. Preserving native costs and outcomes on retained actions is not sufficient to preserve optimized counterfactuals or scarcity values.

## 6. Joint selection under explicitly illustrative costs

Assign model/decoder costs: full 2, balanced 1, first-only 1. Initially assume that an exact full response evaluator is available at no incremental cost for every architecture. This is a deliberately favorable conditional baseline for reduced models; Section 6.1 relaxes it.

Select minimum total acquisition plus architecture cost subject to three loss tolerances (worst decision regret, physical point-estimate radius, capacity-gain point-estimate radius). Exhaustively evaluate all eight experiment subsets and three architectures.

| Contract (regret, physical, economic) | Least-cost design | Total cost |
|---|---|---:|
| Loose $(4.1,2,0.1)$ | Capacity test + balanced decoder | 2 |
| Tight $(1.5,0,0)$ | Orientation test + full decoder | 4 |
| Exact $(0,0,0)$ | Orientation and capacity tests + full decoder | 5 |

These are exact optimal designs **within the specified finite design menu and accounting convention**. The loose contract's reduced decoder would not natively meet the complete scientific requirements: the shared full evaluator supplies the required response answers.

### 6.1 Price the scientific response module

Let $\gamma$ be the additional cost of a full scientific response module for a reduced decoder, while the full architecture includes that capability in its cost of 2. For the loose contract:

- $\gamma=0$: capacity + balanced is optimal at total cost 2.
- $\gamma=1$: capacity + balanced with the response module and capacity + full tie at cost 3.
- $\gamma=2$: capacity + full is optimal at cost 3.

More generally, for $\gamma\geq0$ the loose-contract optimum is $\min(2+\gamma,3)$: the only cost-competitive reduced design without the redundant test is capacity + balanced; a first-only decoder is infeasible for the regret tolerance. This is a concrete break-even condition, not a claim about actual engineering costs.

A standalone balanced model that must answer the full declared probe and capacity-response family natively is insufficient; it cannot be counted as a candidate for a complete scientific contract solely because the independent full evaluator identifies the responses. This distinction should be mandatory in future larger-scale experiments.

## 7. Independent numerical check of the continuous correlated-uncertainty certificate

For the continuous counterexample $0\leq b\leq\theta\leq1$, worst regret for action zero is

$$
\max_{\theta,b} b-\theta b=1/4.
$$

The maximum lies at $\theta=b=1/2$. Testing only $\theta=0,1$ returns zero, a false upper certificate.

Partition $\theta$ into $n$ equal intervals $[l,u]$. Retain the global bound $b\in[0,1]$. In each McCormick LP for $z=\theta b$, maximizing $b-z$ uses $z=\max(lb,ub+\theta-u)$, which is compatible with the upper envelope. The projected objective is the minimum of $(1-l)b$ and $(1-u)b-\theta+u$, both nondecreasing in $b$; choose $b=\theta$. Their intersection is $\theta=u/(1+u-l)$, within $[l,u]$. The piece maximum equals

$$
\bar R_{[l,u]}=\frac{(1-l)u}{1+u-l}.
$$

For $n$ equal intervals, the maximum of those rational numbers yields the exact relaxed bound in the table. The theoretical uniform error bound from the [coupled-system theory](coupled-system-theory.md) is $1/(4n)$.

| Pieces | Exact upper bound | Exact gap over truth |
|---:|---:|---:|
| 1 | $1/2$ | $1/4$ |
| 2 | $1/3$ | $1/12$ |
| 4 | $3/10$ | $1/20$ |
| 8 | $5/18$ | $1/36$ |
| 16 | $9/34$ | $1/68$ |
| 32 | $17/66$ | $1/132$ |

The verification script checks these bounds using exact fractions. This is an analytic check of the relaxation's convergence mechanism, not a general LP/MILP solver implementation or a scalability result.

## 8. Reproduction and interpretation

Run from the repository root:

    python docs/verify-coupled.py

The code requires only Python's standard library. It enumerates 4 worlds, 25 candidate integer actions per world/query, 8 decision queries, all 8 nonadaptive test subsets, and 3 decoder architectures (24 designs). It computes oracle values exactly, then common feasible actions, worst regret, physical/economic radii, illustrative optimal joint designs, native economic response errors and the rational McCormick certificate check. All assertions passed in the preparation run.

The test establishes the existence of distinct information, decoder and native scientific-response limitations. It does not establish that the particular test costs, device coefficients or finite-world library apply to an empirical system. The synthetic truth is assumed to be among the four alternatives; measurement noise is not tested here; Section 11 adds a deliberate synthetic coverage-failure stress test. A useful next stage is to add correlated noisy observations, continuous parameter-dependent physical constraints and mechanism discrepancy, while retaining exact small-instance references. Larger models should also measure model construction, storage, solution and certification costs rather than assigning them.

## 9. Research implications

- Distinguishing all systems is not always necessary: orientation identifies the selected paired economic response and physical probes, although capacity remains unknown.
- A common-action policy can be information-limited by feasibility even if relevant response parameters are fully identified.
- A structurally exact model on a restricted action domain can report incorrect economic signals outside that domain.
- Model evaluation must distinguish information floors, native model response errors, decoder restriction, and added scientific evaluator capabilities and cost.
- Joint acquisition and representation optimization is meaningful only when the query contract and cost accounting specify which component actually delivers each answer.

These results substantiate the framework in a coupled setting without relying on a high-fidelity simulator as truth. Their originality relative to robust optimization, model aggregation, experiment design and parametric LP remains to be assessed.

## 10. Information timing and nonanticipative recourse

Extend the same four-world benchmark to two irreversible decision stages. At stage 1 choose $a_1$ after any early measurements; at stage 2 choose $a_2$ after the late measurements. No physical outcome of $a_1$ is observed unless included in the explicitly specified measurement schedule. The fixed world $s$ persists across both stages. The final feasible set and objective are unchanged, and feasibility of stage 1 is ensured by $0\leq a_1\leq4\leq B+c$ in every world. The oracle knows the world before stage 1, but is subject to the same action ordering and physical constraints, so its value is still $v_s(p,c)$.

For each early-observation cell $V$ and query $q$, let $\mathcal V_{\rm late}(V)$ be the partition generated by the late observations. The exact staged regret is

$$
r_{\rm staged}(V,q)=
\min_{u\in\{0,\dots,4\}}
\max_{V'\in\mathcal V_{\rm late}(V)}
\min_{v:\,(u,v)\in\cap_{s\in V'}X_s(c)}
\max_{s\in V'}[J_s((u,v);p)-v_s(p,c)].
$$

An empty recourse set has value $+\infty$. The selected $u$ cannot depend on any late measurement; the second action is constant on each late-observation cell. This is an exact finite reference for nonanticipative recourse, not a scenario-specific perfect-information decision. See Proposition 8 of [coupled-system theory](coupled-system-theory.md).

The script evaluates all realizable early cells and all eight decision queries, then reports the maximum:

| Early measurements | Late measurements | Exact worst regret |
| --- | --- | ---: |
| None | None | 4.4 |
| None | Capacity | 3.6 |
| None | Orientation | 4.4 |
| None | Orientation + capacity | 3.6 |
| Orientation | Capacity | 1.2 |
| Capacity | Orientation | 3.6 |
| Orientation + capacity | None | 0 |

Observing both physical unknowns eventually does not suffice for zero regret if the first physical commitment is already irreversible. In this example, late orientation information does not improve the worst regret relative to no late measurement when nothing is known initially. Conversely, late capacity information does improve it. These are exact consequences of the specified query domain and action ordering, not general claims about the relative value of orientation and capacity information.

A representation of these systems as static physical opportunity sets with the same uncertainty ranges would not distinguish the early and late revelation cases. Therefore, information timing and nonanticipative action interfaces are part of the physical–economic capability relation, and resource accounting for acquiring information should specify its delivery time and the decisions it can inform.

The script also asserts the theoretical nesting: for each tested schedule, the full-early-information regret is no greater than the staged regret, which is no greater than the regret from early observations alone. All seven timing checks passed during the preparation run using exact fractions. The present extension is deliberately finite and deterministic; it does not model noisy endogenous observations, continuous dynamics or a real experimental process.

## 11. Deliberate structural coverage failure and assumption sensitivity

The previous benchmark assumes that the maintained four-world library covers the true system. To test what happens when that premise fails, enlarge the hypothetical physical family to

$$
\widetilde U=\{(g,B):g\in\{(3,1),(1,3),(2,2)\},\ B\in\{3,4,5,6,7\}\}.
$$

The expanded 15-world class retains all original worlds but permits one omitted effectiveness pattern and additional bottleneck capacities. This is an explicitly chosen synthetic stress family, **not an independently justified physical uncertainty set for real equipment**. All expanded worlds have the same baseline observation at zero action, $(0,24)$; baseline fit does not reject the omitted alternatives.

Evaluate the original no-test full decoder without modification across all 15 worlds and all eight decision queries. It violates physical feasibility in 12 of the 120 world/query combinations. This count is a deterministic enumeration, not a probability of real-world failure. For example, at $p=1/5,c=0$, the original decoder $(2,2)$ exceeds an omitted world's capacity $B=3$.

Recompute the common-feasible minimax-regret decoder over the expanded family, still with no additional evidence. It is feasible in every one of the 120 combinations, and its exact worst regret rises from $22/5$ in the original class to $33/5$ in the expanded class. The larger information floor is a cost of the stated additional uncertainty, not of a poorer numerical optimizer. The old decoder's infeasible actions cannot be assigned valid finite regret and compared as if they were feasible.

A noiseless direct capacity observation of 3 would render the original four-world library empty. Under the stipulated observation model this is an explicit falsification event; the method must refuse to certify on the empty set and reconsider the maintained assumptions. Conversely, a nonfalsifying baseline observation does not establish coverage. The expanded library is still a restricted set; mechanisms outside it can invalidate the new guarantee.

The exact checks were added to the verification script and executed successfully. This is a useful template for later assumption-indexed breakdown studies: separate within-class adequacy, coverage failure, detection of falsification, and the resource/regret price of broadening the maintained class.

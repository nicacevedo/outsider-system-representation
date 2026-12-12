# Methodology and research roadmap

[Back to overview](overview.md) · [Formal framework](framework.md) · [Literature](literature.md) · [Refined foundations](refined-foundations.md) · [Research agenda](research-agenda.md)

## 1. Research design

The objective is not to establish that a particular representation is true. It is to determine what can be credibly concluded from incomplete evidence, and what representation permits those conclusions at acceptable cost. Retain three distinct objects: the real system (unknown), the decision-generating model (selectable), and the independent evaluation/uncertainty model (evidence-supported).

### Mandatory specification

| Object | Required documentation |
| --- | --- |
| System boundary | Physical components, couplings, actors, environment, relevant horizon |
| Evidence | Source, units, uncertainty, collection regime, provenance, dependencies, applicability |
| Assumptions | Hard laws vs approximate mechanisms, empirical relationships, priors and hypotheses |
| Query contract | Objective families, conditions, interventions, observables, policy timing, risk, tolerances |
| Model library | Variables, equations, fidelity choices, aggregation, learning methods, solver settings |
| Interfaces | Abstraction, intervention translation, common units, implementation and recourse |
| Uncertainty | Parameter, structure, discrepancy, noise, distributional and numerical error |
| Evaluation | Separate decision regret, physical feasibility, levels, marginal and finite responses |
| Certificates | Assumptions, coverage, numerical tolerances, validity domain and failure behavior |
| Resource accounting | Acquisition, construction, calibration, query runtime, validation, maintenance |

## 2. Representation library

A model design is generally multidimensional, not a scalar fidelity rank. For each module record the alternatives and admissible combinations. A useful common backbone separates physical primitives and conservation laws; device and network behavior; information and uncertainty; economic primitives and institutions; analyst preferences; and query-specific solvers.

Illustrative energy/industrial case:

| Component | Possible choices | Failure to probe |
| --- | --- | --- |
| Conversion | Constant efficiency; piecewise linear; nonlinear map | Incorrect marginal resource use and substitution |
| Storage | Energy inventory; chronology-aware dynamics; detailed losses/degradation | False flexibility, value of duration |
| Network | Aggregate balance; transport; nonlinear flows | Artificial feasibility, hidden congestion |
| Demand | Exogenous; contextual forecast; price-responsive | Policy responses inconsistent with behavior |
| Equipment | Continuous; discrete modes; hybrid dynamics | Impossible part-load states, start-up effects |
| Economics | Fixed prices; competitive equilibrium; strategic behavior | Incorrect prices, incentives and welfare |
| Time/space | Aggregated blocks; representative periods; detailed trajectories | Peaks, extremes, spatial scarcity |
| Uncertainty | Bounds; stochastic law; ambiguity/discrepancy set | Overconfidence or overconservatism |

No option is intrinsically best. Fidelity must be tied to evidence and query relevance. Physical conservation is a hard restriction where applicable; uncertain closure relations and parameterizations are not automatically hard truths.

## 3. Workflow

1. **Specify the intended domain.** Define admissible objectives (with normalized weights, smoothness or other bounds), conditions, policies, interventions, query outputs, horizons and tolerances. Distinguish analytic revaluation from incentive/mechanism changes.
2. **Build an evidence ledger.** Record observations, noise models, assumptions, model provenance and which evidence can falsify or distinguish mechanisms. Construct the initial nonempty plausible system set independently of candidate preference.
3. **Generate representations.** Assemble alternatives with valid coupling and mappings. Verify dimensional consistency, physical invariants and information patterns.
4. **Generate decisions and responses.** Solve model-specific optimization problems with logged solver bounds and tolerances. Include diverse near-optimal solutions and a direct robust-decision baseline where possible. Compute predictions, sensitivities and counterfactuals.
5. **Cross-evaluate.** Lift each action into common implementable semantics and evaluate against other models and independent evidence. Check feasibility before comparing cost. Use the full relevant evidence, not only the subset chosen by the decision model.
6. **Quantify uncertainty and certify.** Separate empirical evidence, reference-relative errors, analytical bounds and conditional real-system certificates. Do not label scenario maxima as true worst-case bounds without justification.
7. **Search for failures.** Optimize or systematically sample the query/uncertainty domain to find large discrepancies, sign reversals, infeasibility and regime changes. Record whether the search yields a lower bound on worst error or a verified upper bound.
8. **Refine or acquire information.** Use failure attribution and value of information to decide whether to change structure, improve resolution, obtain data, improve the solver or narrow the valid domain.
9. **Select and publish.** Report cost–fidelity trade-offs, certified and uncertified queries, remaining uncertainty and rejected alternatives. Retain provenance for reproducibility.

## 4. Cross-model transfer matrix

For candidate action $a_j$ generated by representation $j$ and evaluator $i$, store:

$$
A_{ij}=J_i(a_j),\quad R_{ij}=J_i(a_j)-v_i,\quad V_{ij}=V_i(a_j).
$$

Regret is meaningful only when actions are feasible and benchmarks have equivalent semantics and information. Record repairs/recourse separately, including their cost. Also store physical outputs, resource use and economic sensitivities. A matrix entry should carry solver tolerances and validity metadata.

Compare mean, tails and worst-case results across defensibly weighted or unweighted evaluator sets. The finite ensemble maximum is only a lower bound on a supremum over a larger uncertainty set. Shared assumptions may make every evaluator wrong in the same direction. The most detailed simulator can provide a useful comparison, but a real-system guarantee needs an independent bound on its own discrepancy.

For counterfactuals, use paired changes within each evaluator. Evaluate sign and magnitude separately. A sign is robust only when the supported effect interval excludes the indifference band. Keep correlations across output quantities and scenarios.

## 5. Benchmark and loss design

| Test family | Example | Main metrics |
| --- | --- | --- |
| Observational | Historical measurements | Residuals, calibration, uncertainty coverage |
| Physical | Conservation, boundary and extreme tests | Violations, reachable/attainable sets |
| Objectives | Alternative weights and nonlinear costs | Uniform value error, actual regret |
| Conditions | Prices, demand, weather, capacities | Levels, finite response error |
| Marginal | Small perturbations, bottlenecks | Derivatives, elasticity, directional error |
| Regimes | Switching and active constraint changes | Breakpoint location, response correspondence |
| Interventions | Technology changes, tariffs, policy rules | Mechanism validity, paired causal effects |
| Retrospective | Alternative action for observed episode | Conditional counterfactual bounds |
| Risk | Rare disruptions and failures | Tail loss, event probability, reliability |
| Implementability | Fine-resolution disaggregation | Feasibility, recourse, realized cost |
| Generalization | Held-out regimes/objective families | Out-of-domain degradation and abstention |
| Efficiency | Model variants under common workload | Time, memory, acquisition and lifecycle cost |

Use a declared normalization scale for each continuous metric and a physical tolerance for sign classification. Separate feasibility and safety from weighted performance scores. Preserve nonanticipativity and comparable decision horizons. For nonconvex systems, test interior feasibility and disconnected modes, not merely support functions or Pareto points.

### Evidence tiers

| Tier | What it demonstrates | What it does not demonstrate |
| --- | --- | --- |
| Internal verification | Correct implementation and numerical solution of model | Real-world validity |
| Cross-model comparison | Sensitivity to represented alternatives | Coverage of missing mechanisms |
| Reference-relative certificate | Error bound against an explicitly designated simulator | Error bound against reality |
| Independent empirical validation | Performance on observed representative outcomes | Unobserved interventions without assumptions |
| Conditional robust certificate | Uniform bound over justified uncertainty set | Validity outside its coverage assumptions |

Split calibration, selection and validation data when possible; control adaptive reuse and multiplicity. For observational data, assess intervention identifiability and support before scoring counterfactual predictions. Calibration is not a substitute for causal identification.

## 6. Computational strategy

Start small. Enumerate a tractable library and query grid, then establish baselines before attempting the fully general robust semi-infinite problem.

- Finite configurations: enumeration, ranking and selection, Pareto screening.
- Expensive outer evaluations: Bayesian optimization, multifidelity acquisition, sequential designs.
- Discrete structural choices: combinatorial or mixed-integer methods; bilevel methods where the lower-level structure permits.
- Smooth inner problems: adjoints, implicit differentiation, parametric optimization and sensitivity analysis.
- Worst-case certification: robust optimization, interval methods, convex relaxations, adversarial separation and verified bounds.
- Adaptive representation: counterexample-guided refinement, trust-region model management, goal-oriented error estimation.
- Structural uncertainty: set-membership identification, partial identification, calibrated discrepancy models; Bayesian or distributionally robust variants as justified.

These are alternatives, not mandatory methods. KKT reformulations require conditions that make them valid; numerical adversarial search is not proof of a supremum. Use reproducible solver settings and separate statistical from computational error.

## 7. Proposed first testbed

A synthetic coupled energy/production system is a useful controlled starting point (not a required application). Include conversion efficiency, storage chronology, capacity constraints, network coupling, uncertain demand and discrete operating regimes.

1. Specify several plausible generating systems, including at least one deliberately omitted mechanism.
2. Expose only noisy partial observations and limited interventions to the modeling procedure. Keep the generating truth hidden for final scoring.
3. Create modular representations of different fidelity, including an expensive reference and structural alternatives.
4. Declare objective families (cost, resource use, emissions, degradation), conditions and interventions. Include price changes and capacity changes; distinguish valuation from changes in agent incentives.
5. Compare nominal fit, single-objective selection, highest-fidelity selection, cross-model robustness, and the proposed query-relative selection.
6. Evaluate actual regret, feasibility, response error, sign errors, interval coverage, query availability and resource costs against hidden truth. Explicitly separate experiments where the uncertainty set covers truth from deliberate coverage failures.
7. Run ablations: remove causal tests, sensitivity tests, implementation mapping, structural uncertainty, or adaptive information acquisition. Assess whether each adds genuine value.

Synthetic hidden-truth experiments test the framework under controlled assumptions; they cannot establish universal real-world validity. A second phase should use independently measured physical interventions or operational outcomes.

## 8. Research priorities and milestones

| Priority | Research deliverable | Success criterion |
| --- | --- | --- |
| 1 | Formal query contract and identifiability analysis | Clear bounds on attainable accuracy and impossible questions |
| 2 | Action/outcome abstraction and lifting | Verified implementation and objective-family bounds |
| 3 | Evidence-supported structural uncertainty | Transparent coverage assumptions and discrepancy sensitivity |
| 4 | Primal–dual and counterfactual fidelity | Preserve relevant quantities, scarcity responses, directions and magnitudes |
| 5 | Compositional error propagation | Bounds that account for coupling, feedback and active regimes |
| 6 | Tractable outer selection | Cost–fidelity frontier and comparison to strong baselines |
| 7 | Adaptive evidence and fidelity | Demonstrated marginal value of measurements/refinement |
| 8 | Reproducible empirical evaluation | Held-out tests, uncertainty failures and limitations reported |

The main theoretical opportunity is not the generic minimax formulation itself. It is a computable characterization of sufficient representations across objective and intervention families, including robust implementability and propagation of heterogeneous subsystem errors without treating one simulator as truth.

## 9. Useful implementation resources

- [EMA Workbench](https://emaworkbench.readthedocs.io/en/latest/): exploratory experiments, scenario discovery.
- [Pyomo](https://www.pyomo.org/) / [JuMP](https://jump.dev/): modular mathematical optimization.
- [Modelica](https://modelica.org/) / [FMI](https://fmi-standard.org/): physical and compositional modeling.
- [pyMOR](https://pymor.org/): reduced-order modeling.
- [CasADi](https://web.casadi.org/) / [DiffOpt](https://jump.dev/DiffOpt.jl/stable/): differentiation and dynamic optimization subject to supported problem classes.
- [BoTorch](https://botorch.org/): Bayesian optimization and experimental design.
- [SALib](https://salib.readthedocs.io/en/latest/): sensitivity analysis.
- [PyPSA](https://docs.pypsa.org/): potential energy-system testbed.
- [NASA-STD-7009](https://standards.nasa.gov/standard/NASA/NASA-STD-7009): credibility and intended-use assessment.

Synthetic benchmarks and reproducible Python checks are now available in [constructive benchmark](constructive-benchmark.md), [coupled benchmark](coupled-benchmark.md) and [research audit](research-audit.md). The audit scripts use Python standard library or NumPy and SciPy as documented. No empirical real-system certificates have been produced. Use [canonical theory](canonical-theory.md) for the current complete methodology, including availability, full-evidence evaluation and resource accounting.

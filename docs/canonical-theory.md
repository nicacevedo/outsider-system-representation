# Canonical theory: evidence-conditioned system capability and representation design

[Overview](overview.md) · [Audit and research roadmap](research-audit.md) · [Constructive extensions](behavior-and-certificates.md)

**Status:** canonical specification, December 12, 2026. This supersedes earlier umbrella definitions where notation or quantifiers differ; earlier documents remain derivation and development records. The general formulation is a research specification, not a theorem that arbitrary systems can be identified, compressed or certified. All guarantees explicitly refer to a maintained system universe and justified evidence.

## 1. Problem contract

The outsider wants a reusable physical–economic representation of an incompletely known system, not merely a prediction or a policy optimized for one objective. The design should preserve relevant physical possibilities, implemented outcomes, economic opportunities and signals, and counterfactual responses, at the least justified lifecycle resource cost.

Define the problem by the tuple

$$
\mathcal P=(\mathfrak S,A,I_0,\mathcal E,Q,\mathcal Z,\ell,\epsilon,\mathcal D,C,\beta,\alpha).
$$

- $\mathfrak S$: maintained universe of possible systems. A system specifies mechanisms, admissible physical trajectories, observation processes, intervention laws, institutional/economic rules, uncertainty dependence, and the available action and information interfaces.
- $A$: assumptions and validity domain; distinguish hard restrictions justified in that domain, approximate relations, statistical assumptions and unresolved structural omissions.
- $I_0$: initial evidence and provenance, including measurements, experiments, device knowledge, literature, prior models, constraints and expert judgments. Prior models are evidence or hypotheses, not truth.
- $\mathcal E$: allowed acquisition strategies, including intervention safety, timing, observation errors, costs and possible physical changes caused by the experiment.
- $Q$: declared query family, with units, baselines, action/observation semantics and domains.
- $\mathcal Z$: common answer spaces; may be point, set, law, correspondence, implementable policy or typed statement with abstention. Joint answers may be constrained by coherence.
- $\ell,\epsilon$: query-specific nonnegative losses and tolerances, including hard feasibility/safety and separate uncertainty/response requirements.
- $\mathcal D$: admissible scientific procedures and representation architectures.
- $C$: lifecycle resource vector or explicitly scalarized cost. No generic scalar complexity measure is assumed.
- $\beta,\alpha$: acceptable probabilities of invalid certification and nonavailability, where a probabilistic experiment model is justified. Deterministic bounded-error designs use worst-case requirements instead.

The true system $S^\dagger$ is unknown and need not belong to a convenient parametric model library. Every claim about reality must state the coverage or discrepancy assumptions that connect the maintained universe to it.

## 2. The fundamental physical–economic object

For a deterministic static system, define the action-indexed capability relation

$$
G_S(c,i)=\{(a,y):a\in X_S(c,i),\ y=\Phi_S(a;c,i)\}.
$$

Here $c$ specifies conditions and $i$ specifies a meaningful intervention on mechanisms or institutions. For dynamic stochastic systems, replace actions by admissible nonanticipative policies and outcomes by appropriately joint laws of observable histories, physical trajectories and costs, under a specified observation/action protocol. Retrospective same-unit counterfactuals additionally require joint cross-intervention coupling or its identified bounds. Marginal laws under each intervention do not generally identify this coupling.

A structural system determines the **joint family** $(G_S(c,i))_{c,i}$ (or its stochastic counterpart). A representation must not silently replace this joint dependence by unrelated marginal ranges. The same uncertain mechanism is used across baseline and intervention, across time when fixed, and across queries. Genuine changes of mechanism are explicit.

For objective weights or other analyst preferences $f$, derive $J_S(a;q)$ from the retained physical outcomes and economic primitives. A change in analyst valuation need not change the physical system; a change in a tariff, strategic incentive, market rule or technology may. An equilibrium query specifies the equilibrium correspondence and any justified selection rule. A planning multiplier is not automatically a market price.

Distinguish nested objects: literal equations/coefficient maps; feasible action–outcome behavior; selected query responses. Exact equality of behavior can be weaker than equality of equations. Exact equality of optimized values can be weaker still. No general ordering holds between decision sufficiency and physical-response sufficiency.

## 3. Evidence and identified capabilities

Let $e$ be an admissible acquisition strategy and $I$ the resulting history including $I_0$. Let

$$
U(I;\delta)=\{S\in\mathfrak S_A:r_j(S,I)\leq\delta_j,\ \forall j\}
$$

be an evidence-supported family, or the output of another justified compatibility procedure. Assumption relaxation vector $\delta$ is externally specified or supported by evidence, not optimized to make certification easier. Define the nonfalsified region by nonemptiness; when $U$ is empty report inconsistency and investigate assumptions. Non-rejection does not prove truth.

For fixed data, $T_S(q)$ is the target for a scientific query. The identified response set relative to the maintained class is $\{T_S(q):S\in U\}$; the joint response set is $\{(T_S(q))_{q\in Q}:S\in U\}$. In the statistical setting distinguish a population identified set from a sample confidence set and distinguish coverage of a true system, a single target, and the whole identified set.

For a common answer $z\in Z_q$ define

$$
B_q(I)=\bigcap_{S\in U(I;\delta)}
\{z\in Z_q:\ell_{q,k}(z,S)\leq\epsilon_{q,k}\ \forall k\}.
$$

Evidence is informative for this query if $B_q(I)$ is nonempty. For multiple queries with coupling requirements, define one joint answer domain and require one jointly admissible answer vector/rule; pointwise nonemptiness is insufficient. For a prospective procedure require an admissible measurable selection across evidence histories; a fixed-evidence existence result does not establish it.

For strict decision feasibility use a common policy $\pi$ that is executable from the available observation history, with $\pi\in X_S(q)$ for every compatible system. A system-specific oracle knows the mechanism but has the same physical constraints and future-observation protocol. Let $v_S(q)=\inf_{\pi\in X_S(q)}J_S(\pi;q)$ and regret $R_S(\pi;q)=J_S(\pi;q)-v_S(q)$ for feasible policies. Assign infinite loss to infeasibility for strict feasible regret, or enforce feasibility as a separate hard criterion. With chance constraints or expected-risk objectives, specify a compatible comparator and loss. Clairvoyance about future disturbances is a distinct benchmark.

## 4. Representation package and quantifier order

An admissible design is

$$
d=(e,E,M,D,L,\Gamma),
$$

where $e$ acquires information, $E$ encodes it into a reusable representation $r$, $M$ supplies the common physical/economic structures and uncertainty, $D$ evaluates queries or solves model problems, $L$ implements abstract decisions using permitted observations, and $\Gamma$ evaluates/certifies the resulting claims. A representation may use a shared backbone plus query-specific refinements if the combined procedure respects shared semantics and uncertainty.

The evaluator must be based on full relevant evidence, not narrowed by what the encoder retains. If the evaluator produces an answer or changes a decision, it is part of the answer package, not a free independent oracle. Distinguish scientific-answer inputs from independent validation inputs. Independent assessment means logically justified separately from candidate preference; when statistical data independence is required it must actually hold or be replaced by a valid adaptive-inference argument.

Resource cost includes acquisition, construction, calibration, storage, model evaluation and optimization, implementation, verification and maintenance. Count shared components once and specify workload, horizon and cost convention. Architecture dimension is not a surrogate for all resource costs.

A common implementation is an existential executable rule followed by universal plausible mechanisms and admissible observation/disturbance histories; not the reverse order. At deployment, policies may use new permitted observations, but never an unobserved mechanism label. The same distinction applies to experiments. A comparator used only for an oracle bound may depend on $S$ because it is not an implemented decision.

## 5. Canonical optimization specification

### 5.1 Fixed evidence, required full query availability

Let $A_d(I,q)$ be the actual answer or implemented policy of design $d$. For nonempty $U(I;\delta)$ define

$$
L_{q,k}(d,I)=\sup_{S\in U(I;\delta)}\ell_{q,k}(A_d(I,q),S).
$$

The deterministic master problem is

$$
\inf_{d\in\mathcal D_{\rm adm}} C(d;I,Q)
\quad\text{s.t.}\quad
L_{q,k}(d,I)\leq\epsilon_{q,k}\quad\forall q,k,
$$

with explicit full availability, shared answer coherence, physical admissibility, independent certificate requirements and feasible execution. An infimum need not be attained. A finite scenario maximum need not be a worst-case upper bound. Embedded optimization (including near-optimal solutions, tie-breaking, numerical bounds, or direct robust optimization) is a specialization; the general framework also includes simulation and inference.

If the constraints cannot be met, alternatives are a resource–fidelity frontier, a maximum certified query domain, new evidence, a justified change of assumptions, or set-valued answers. A reported set must have both soundness and specified precision/usefulness requirements; reporting the whole answer space is not a precise answer.

### 5.2 Prospective design, adaptive evidence and abstention

For a given initial uncertainty class $U_0$ and justified probability law of acquired evidence under $S,e$, let $A(I)$ be the event that the required answer package is issued; let $F(I,S)$ be the event that at least one issued claim is invalid (including loss, implementability or reported certificate failure). Define failure for issued answers only, and include individual partial issuance in $F$ if such issuance is permitted. A clean full-family version is

$$
\begin{aligned}
\inf_{d\in\mathcal D_{\rm adm}}&\ \sup_{S\in U_0}\mathbb E_S^e C(d;I,Q)\\
\text{s.t.}&\ \sup_{S\in U_0}\Pr_S^e(F(I,S))\leq\beta,\\
&\ \inf_{S\in U_0}\Pr_S^e(A(I))\geq 1-\alpha.
\end{aligned}
$$

Acquisition and any physical execution must obey separately specified safety requirements even when certification abstains. For a deterministic bounded-error contract require validity and issuance on every realizable history. For stochastic deployment risk, define the loss within system $S$ using the intended future-outcome law; the above probability is over evidence/procedure randomization, not a replacement for deployment chance constraints.

If $A$ means full issuance and $F$ includes all invalid issued answers, then for each $S$ with positive issuance probability,

$$
\Pr_S(F\mid A)\leq \beta/(1-\alpha),\qquad
\Pr_S(A\cap F^c)\geq 1-\alpha-\beta
$$

when $\alpha<1$. The first follows from $\Pr(F\cap A)\leq\Pr(F)$; the second from the union bound. If conditional error is the required criterion, impose it directly or allocate the error budget accordingly. Do not equate an unconditional bound on erroneous certificates with a conditional guarantee given issuance. A valid confidence set with simultaneous coverage $1-\beta$ and an exact robust certificate on its issued domain bounds false issuance by $\beta$, but does not ensure availability. This closes a quantifier gap in earlier prospective formulations.

For continuous query families, measurable events, simultaneous coverage and verified uniform loss bounds are necessary; a calibration guarantee averaged over random queries is not equivalent. For adaptive data acquisition use appropriate sequential inference, independent holdout or another valid selection-aware method.

## 6. Floors, architecture loss, algorithms, and certification

Normalize positive tolerance losses (keep hard constraints separate). For fixed evidence let

$$
\mathcal A_B\subseteq\mathcal A_{\rm struct}\subseteq\mathcal A_{\rm info}
$$

be the admissible budget-constrained, structural and information-only answer classes. Use common query semantics and joint coherence requirements at each level; if a class is empty its infimum is infinite. Define $r_j=\inf_{a\in\mathcal A_j}\sup_{S\in U}\ell(a,S)$. For finite infima,

$$
r_{\rm info}\leq r_{\rm struct}\leq r_B\leq L_{\rm achieved}\leq UB.
$$

An additive decomposition uses successive differences, only when finite. This is an exact accounting identity, not an assumption of separable physical errors. An independent lower bound on a fixed candidate's worst error is not necessarily a lower bound on the optimal information floor. The latter needs a valid bound over all allowed answer strategies.

For each actual candidate obtain verified $LB\leq L_{q,k}\leq UB$. Issue an adequacy certificate if $UB\leq\epsilon$, an inadequacy witness if $LB>\epsilon$, otherwise report unresolved. Include numerical solver error. Certificate conservatism is different from representation error. Coverage failure lies **outside** this decomposition unless an independently justified discrepancy bound is provided.

An evidence acquisition can change both the information floor and the common feasible set. Compare prospective worst-case or risk performance across all realizable histories, not just a favorable observation. Changes in assumptions, evidence, architecture and numerical accuracy are separate operations.

## 7. Dependency map of the established theory

| Node | Inputs | Mathematical output | Dependency / limitation |
| --- | --- | --- | --- |
| E1: evidence filtering | System/observation universe, error assumptions | Nonempty compatible class and assumption frontier | Coverage premise, not proved by nonfalsification |
| E2: information adequacy | Compatible class, answer sets and loss tolerances | Conflict cover; linear-target radius; common action feasibility | Finite product-error or bounded-error linear assumptions |
| R1: structural quotient | Query domain, action–outcome and observation maps | Exact literal-affine rank; behavioral quotient for fixed normals | Minimum rank not minimum bit size; joint projection may be expensive |
| R2: approximation | Inner/outer sets, outcome and residual error bounds | Uniform regret and response bounds | Implementable lifting and comparator repair are different |
| D1: decision floor | Common feasible actions/policies, oracle comparator | Exact finite or fixed-slope uncertain-RHS LP | Correlated coefficients need global/relaxed separation |
| D2: sequential decisions | Observation history, safety, fixed mechanism | Exact finite nonanticipative recursion | General continuous/noisy policy compression open |
| Q1: economic/causal response | Joint retained mechanisms and intervention semantics | Paired affine bounds, active-region value differences, sensitivity | Equilibrium, nonsmooth and cross-world queries need separate assumptions |
| C1: verified certificates | E1, R2, D1/D2, numerical bounds | Adequate/inadequate/unresolved | Upper bounds essential; statistical claims distinct |
| O1: resource design | E2–C1, actual cost model | Minimum cost or attainable Pareto frontier | Finite design examples exact; general algorithm/scaling open |

Read [constructive information](constructive-information.md), [constructive representation](constructive-representation.md), [coupled-system theory](coupled-system-theory.md), and [new behavior and certificate theory](behavior-and-certificates.md) for proofs and precise restrictions. The [audit](research-audit.md) records validation scope, corrections and prioritized next work.

## 8. Central invariants for any application

Every future experiment or theoretical paper must state: (i) which questions and target errors are required; (ii) which mechanisms are known, uncertain, or omitted; (iii) why the compatible set is credible and how assumptions can be falsified; (iv) information timing and the implementable action space; (v) which representation, decoder and evaluator supply each output; (vi) system-informed and common-information baselines; (vii) native physical/economic/counterfactual accuracy, not merely decision quality; (viii) independent upper and lower certificates and their domains; (ix) all relevant resource costs; and (x) unresolved questions, abstention and limitations.

This is a definition of the research program. The project has useful exact restricted characterizations and synthetic benchmarks, but no general solution or empirical guarantee. The best next contributions are those that establish a new theorem or computational result for a defensible system class and distinguish it from the existing literature.

## Constructive implementation notes: prospective design

[Constructive theory VI](prospective-design.md) adds an exact finite prospective test for polytopic observation graphs, fixed constraint normals and fixed slopes within structural alternatives, and polyhedral query contracts. Its continuation criterion clarifies when a current-query summary also preserves future experiments and posterior updates. These are restricted constructive specializations of the canonical design, not universal guarantees.

## Constructive implementation notes: adaptive continuation and approximation

[Constructive theory VII](sequential-representation.md) supplies an exact finite robust design recursion with observed transition costs, stopping and irreversible commitments, an executable continuation quotient reference, and a safe conservative update rule based on extensive uncertainty-set closure. It emphasizes that a current scientific representation may be insufficient for future evidence updates, and that infinite conservative cost is an unresolved/insufficient certificate rather than a general impossibility result.

## Constructive implementation notes: dynamic representation loss

[Constructive theory VIII](dynamic-approximation.md) refines the error decomposition for fixed sequential summary/update and safety architectures: exact information floor, best actual restricted-controller regret, returned-policy regret and outer certification conservatism. Its finite reference algorithm enforces one action per summary across genuine histories and separates artificial observation branches from uncertainty within genuinely reached summaries. It supplies conditional metric bounds on terminal loss and scalar response inflation.

## Consolidated research map and relational sufficiency

[Research synthesis](research-synthesis.md) is the current dependency and validation ledger for Propositions 1–20. It extends the constructive program with exact coordinate-conflict hitting sets for lossless joint physical/observation relations, an observation-aware factorization, and invariant observational indistinguishability bounds for adaptive physical operation. These results clarify that exact relation preservation, task-specific adequacy and resource-optimal design differ. The dynamic calibration comparison jointly evaluates regret and exact physical/economic terminal responses. The canonical tuple and prospective validity/availability semantics above remain unchanged.

## Constructive implementation notes: compositional network interfaces

[Constructive theory IX](compositional-network.md) specializes the canonical design to finite additive physical networks with a common integer resource and joint uncertainty that factors conditional on an explicit shared regime. It derives exact common feasibility, a same-mechanism max-plus regret interface and additive approximation-error budget, plus sets of paired optimized capacity profiles. The local factor representation does not require independent stochastic uncertainty. It is not valid for arbitrary cross-module evidence or arbitrary network couplings. The accompanying reference measures actual serialized payload and regret-evaluation runtime on a declared synthetic workload; it does not establish a lifecycle or empirical advantage.

## Constructive implementation notes: task-directed outer representation selection

[Constructive theory X](network-sweep.md) extends compositional separation to multiple integer resources and aggregate-dependent uncertainty, with exact witnesses and joint physical/economic response profiles. [Constructive theory XI](task-directed-refinement.md) specializes the fixed-evidence resource-design problem to a finite menu of predicates that are valid on the maintained class. A minimal conflicting set of mechanisms induces a hitting-set cut on predicates excluding at least one conflict member. An exact cost master and sufficient candidate certify minimum declared selection cost. This is an established implicit hitting-set specialization, not general model learning. The answer domain must remain fixed for the monotone conflict argument; coherence relative to a changing candidate target set can break monotonicity. Retain original evidence independently of the approximation and include evaluator/construction costs in lifecycle comparisons.

## Constructive implementation notes: factored conflict construction

[Constructive theory XII](factored-refinement.md) composes the finite predicate master with exact frontier separation. Candidate local support predicates follow from the maintained implicit relation by conditional satisfiability. Inner threshold witnesses establish genuine conflicts; grouping identical columns of a current finite master preserves that master without assuming physical symmetry. The outer hitting-set master proves minimum declared cost. Fixed-order frontier width and numeric budgets bound scalar separation states, but paired response profile multiplicity and master search may still grow exponentially. The guarantee concerns fixed answer domains and independent scalar intervals, conditional on evidence coverage.

## Constructive implementation notes: measurement conditioning and certificate replay

[Constructive theory XIII](measurement-certification.md) starts with explicit finite local mechanism libraries and bounded-error sensor equations, conditions on a shared persistent bias, and derives projection predicates from the resulting union of factored compatible sets. Summed mode counts count augmented worlds, not generally distinct physical mechanisms. Independent certificate replay checks projected supports, original-world regret lower conflicts, candidate outer upper guarantees, paired response endpoints and necessary design-cost cuts. The proof record is conditional on the trusted input and the checker re-solves subproblems; it is not a formally verified proof log. A separate rounded-profile grouping retains true envelopes and realizable witnesses for paired gain brackets, with exact recovery at unit integer grid. It preserves the same physical uncertainty and resources rather than rounding physical feasibility. Both prototypes remain synthetic and are not yet integrated into one approximate certificate-producing solver.

## Audit interpretation and guarantee levels

Use [critical review](critical-review.md) and [follow-up audit](critical-review-followup.md) for current validation scope. An exact task-value outer representation may preserve at least one executable optimum without preserving the complete optimizer set, worst-loss function, joint target region or learning interface. These are distinct contracts. Explicitly require well-defined losses (including proper finite comparator values where differences are formed), measurable prospective rules and a specified workload/resource order. Count predicate cost is not a computational objective; compare with a well-ordered exact factored solver and cached certified task-answer baseline.

# Constructive theory VIII: evolving physical states and two-sided approximation certificates

[Canonical theory](canonical-theory.md) · [Sequential representation](sequential-representation.md) · [Research audit](research-audit.md) · [Executable benchmark](verify-dynamic.py)

**Status (2026-12-12):** new exact finite dynamic reference, two-sided evaluation of compressed controllers, and conditional quantitative response bounds. This extends G4 and G5; it does not solve general continuous dynamic optimization or establish empirical validity. The solver and examples use a deterministic bounded-error/persistent-world interpretation, not a probabilistic POMDP.

## 1. The dynamic physical and economic state

An augmented hidden state may need to include persistent physical mechanisms, latent observation parameters, initial conditions, current physical states and accrued cost. Write $s_t=(\theta,\xi,x_0,x_t,C_t)$, with time and any observable commitments retained separately. All admissible state transitions and measurements are specified jointly. A system-informed comparator knows the mechanism and initial state but is subject to the same physical restrictions; it must not be granted clairvoyance over unknown future disturbances unless that is explicitly the benchmark. In the deterministic benchmark below there are no such future disturbances.

For a complete physical trajectory define terminal regret

$$
\ell(s_T)=C_T-v_\theta(x_0),
$$

where $v_\theta(x_0)$ is the system-informed optimal cost from the same initial state. Regret can be treated as a terminal loss if the augmented state retains the information needed to evaluate it. In general the partial physical state alone does not suffice: accumulated cost, persistent parameter identity and baseline comparator can differ for histories with identical current physical state.

Let $V$ denote an exact information state and $Z$ an outer state produced by the closure update from Proposition 16. For each physical action $a$ require a common-safe action, and propagate all compatible states with the same observed outcome. This preserves nonanticipativity and persistent dependence. In particular, a maximization over future observations is not permission to independently choose a new physical mechanism at each stage.

## 2. Proposition 17: exact restricted-controller synthesis and the price of conservative certification

The previous outer-state Bellman recursion provides a sound upper bound, but it does not in general compute the best actual performance of a controller using the chosen compressed representation. An outer model may admit observation histories that no genuine persistent world can generate.

Consider a finite deterministic system, a finite horizon $T$, finite actions and observations, a nonempty finite initial augmented set $V_0$, and a fixed implementable representation with initial summary $z_0$ and deterministic update $z^+=U_t(z,a,y)$. Let $A_t(z)$ denote the architecture's allowed actions. In the closure case this is the set of actions safe for every state in $Z=z$; explicitly specify this restriction. Assume every allowed action is safe in the true states represented on its reachable paths. Alternatively check actual safety separately and keep the same update semantics.

The controller class consists of deterministic time-indexed maps $\pi_t:z\mapsto a\in A_t(z)$. No hidden-state access, external history memory or randomized decisions are available. Terminal loss is $\ell(s_T)$ (or a vector of losses with a declared scalar threshold contract).

Define the three optima:

- $r_*$: full observable-history minimax optimum under the same actual physical constraints.
- $r_{\mathcal U}$: best **actual** worst loss of a controller in the fixed summary/update/safety architecture, evaluated over genuine initial worlds.
- $\bar r_{\mathcal U}$: optimum of the sound outer-state Bellman problem, if its solution gives an executable controller in the same architecture, with optimal controller $\bar\pi$.

Then

$$
r_*\le r_{\mathcal U}\le R(\bar\pi)\le\bar r_{\mathcal U}.
$$

Here $R(\pi)$ is actual worst terminal loss over the original maintained world class. For finite values, the exact nonnegative decomposition is

$$
\bar r_{\mathcal U}=r_*+
(r_{\mathcal U}-r_*)+
(R(\bar\pi)-r_{\mathcal U})+
(\bar r_{\mathcal U}-R(\bar\pi)).
$$

The terms after the full-information-state floor are architecture loss (including its explicit safety restriction), actual optimization shortfall of the returned compressed controller, and certificate conservatism. The phrase full information state means all available observation history, not knowledge of the hidden mechanism. This decomposition is a restricted sequential form of the canonical error accounting.

### Exact finite feasibility test for a fixed threshold

A useful reference algorithm determines whether any policy in the architecture can achieve a threshold $\tau$ on **genuine** paths. Maintain at depth $t$ a collection of groups

$$
\mathcal G_t=\{(z,V_z)\},\qquad
V_z=\{s_t:\text{some genuine initial world reaches }(z,s_t)\}
$$

under the already chosen prefix policy. Grouping is across all histories that share the same summary, not independently within each observable branch. At each depth:

1. Choose one action $a_z\in A_t(z)$ for each group (check required actual safety as well).
2. Propagate every true state in $V_z$ using this action and its real observation; compute the new summary with the fixed update.
3. Merge all states that reach the same next summary, even if their predecessor histories were different.
4. Recurse to the next depth. At the terminal stage require $\ell(s)\le\tau$ for every state in every group.

**Proof of exactness.** Any deterministic controller in the architecture chooses a single action for each summary at a given time. Consequently its reachable states are precisely represented by one of the enumerated action assignments and the resulting merged groups. Conversely, any sequence of action assignments found by the recursion defines a valid time-indexed controller on every genuinely reached summary (unreached choices may be extended arbitrarily when permitted), and its true loss is at most $\tau$. By induction the search is feasible iff a controller with that threshold exists. A memoized search on the depth and complete group collection is valid under the augmented-state assumptions. Importantly, solving each actual history independently after merging summaries would illegally allow different actions from identical retained information.

If the terminal contract includes scientific point estimates based only on the same summary, its feasibility can be tested over the union $V_z$ of genuine compatible terminal states, with one jointly admissible answer per summary. If the architecture additionally requires certification over $Z=z$, impose that stronger restriction instead. The benchmark uses the outer safety rule for actions, evaluates actual regret for the exact restricted optimum, and compares scientific target radii separately for the chosen policies.

The finite search can be very expensive. It is a reference for separating representational loss from certifier conservatism, not a scalable algorithm. A mechanism-informed completion bound can safely prune a prefix if even the optimal future cost with access to the hidden state would exceed the threshold on one genuine path.

### Witness-world lower bounds

For any subset $W\subseteq V_0$, test the same controller architecture on only those genuine initial worlds, **without changing the controller's initial summary, update rule, action safety requirements, or comparator**. Denote its restricted optimum by $r_{\mathcal U}(W)$. Then

$$
r_{\mathcal U}(W)\le r_{\mathcal U}(V_0).
$$

This follows by restricting any full-class feasible controller to the witnessed trajectories. Infeasibility of a threshold on even a small witness set is therefore a valid lower bound on the full architecture. The subset is an evaluator relaxation, not newly acquired information. If the controller could see the chosen witness world, or if its initial uncertainty set were narrowed to $W$, this would not be the same architecture. Witnesses and any independently replayed admissible controller yield a two-sided bracket. Greedy deletion finds inclusion-minimal witness sets, not necessarily minimum-cardinality sets in general.

The construction has important precedents in imperfect-information games, finite-memory controller synthesis and robust planning. See [Osogami (2015), Robust partially observable Markov decision process](https://proceedings.mlr.press/v37/osogami15.html) and [Minimax Regret Optimisation for Robust Planning in Uncertain Markov Decision Processes (2021)](https://cdn.aaai.org/ojs/17417/17417-13-20911-1-2-20210518.pdf). Their stochastic/uncertain-transition formulations should not be identified with the deterministic persistent-world regret problem here. The integration of a fixed evidence representation, explicit outer safety and actual-loss evaluation is the particular purpose of this reference. No general algorithmic novelty is claimed.

## 3. Proposition 18: quantifying certificate and scientific-response inflation for a fixed controller

For a fixed executable outer-state controller $\pi$, let $\mathcal Z_{\rm out}$ be the set of terminal summaries reachable in the outer model; let $\mathcal Z_{\rm true}\subseteq\mathcal Z_{\rm out}$ be those reached by genuine trajectories. For each truly reached $Z$, write $V_Z$ for the union of their true terminal states. Soundness gives $V_Z\subseteq Z$.

Define

$$
R=\max_{Z\in\mathcal Z_{\rm true}}\max_{s\in V_Z}\ell(s),\qquad
U_{\rm reach}=\max_{Z\in\mathcal Z_{\rm true}}\max_{s\in Z}\ell(s),
$$

$$
U_{\rm artificial}=\max_{Z\in\mathcal Z_{\rm out}\setminus\mathcal Z_{\rm true}}\max_{s\in Z}\ell(s)
$$

with the empty maximum equal to minus infinity. The outer certificate is $U=\max(U_{\rm reach},U_{\rm artificial})$, and $R\le U_{\rm reach}\le U$. This exact split distinguishes loss inflation inside reached summaries from inflation due solely to artificial summaries. A reachable-summary check alone is not sufficient unless genuine reachability itself is established independently.

For a metric $d$ on augmented terminal states define directed excess

$$
\delta_Z=\sup_{s\in Z}\inf_{v\in V_Z}d(s,v).
$$

If $\ell$ is $L$-Lipschitz on the relevant domain, then

$$
0\le U_{\rm reach}-R\le L\max_{Z\in\mathcal Z_{\rm true}}\delta_Z.
$$

Indeed, for each outer state choose a nearest true state (or arbitrarily close approximation); its loss differs by at most $L\delta_Z$. Maximization proves the inequality. The global certificate gap additionally contains the possible artificial-branch term $\max(0,U_{\rm artificial}-U_{\rm reach})$. The bound is conditional on a justified metric and Lipschitz constant; physical-state proximity alone may be meaningless for regret if the initial mechanism, accumulated cost or comparator differs.

For any scalar physical or economic target $f(s)$ with $L_f$-Lipschitz dependence, both outer interval endpoints differ from the true-group endpoints by at most $L_f\delta_Z$. Consequently the minimum worst absolute-error radius $\rho_f(V)=(\max_V f-\min_V f)/2$ obeys

$$
0\le\rho_f(Z)-\rho_f(V_Z)\le L_f\delta_Z.
$$

This controls scalar estimation uncertainty, not joint coherent answer feasibility or derivatives. Within a fixed controller, compare three objects: exact full-history compatible sets, unions of genuine states sharing a summary, and outer sets. The maximum scalar radius across histories is no greater than that across summary unions, which is no greater than that across reached outer sets. The first gap is information discarded by merging; the second is certificate inflation. Compare these only for the **same controller**; changing policies changes which observations are obtained and hence changes the underlying exact information floor.

One may propagate a bound on directed excess along genuinely possible observations if, for the same selected action and each matched observation, the set-valued conditional transition obeys a verified modulus of continuity and the closure introduces a uniformly bounded excess. For example, if $e(F(Z,a,y),F(V,a,y))\le K e(Z,V)$ and $e(C(W),W)\le b$, the directed excess after a matched update is bounded by $K e(Z,V)+b$ by the triangle inequality. Such conditional bounds are not automatic: conditioning on a label can create discontinuities or empty exact successor sets, and artificial paths cannot be bounded by this recurrence without further reachability or simulation hypotheses. No general Lipschitz propagation constant is asserted here.

These inequalities are elementary metric/set bounds, not new general abstract-interpretation theory. They connect to the earlier [inner–outer certificates](coupled-system-theory.md) and to the established theory of completeness of abstract domains; see [Giacobazzi, Ranzato & Scozzari (2000), Making Abstract Interpretations Complete](https://www.research.unipd.it/handle/11577/1365861). The key research target is obtaining nontrivial computable excess and branch-reachability bounds from physical and observation interfaces without reconstructing the entire exact model.

## 4. Dynamic storage benchmark

### System and observation semantics

There are three physical operating periods, with demands $d=(1,2,3)$. Storage capacity is four units. Unknown conversion efficiency $e\in\{1,2\}$, fixed sensor bias $b\in\{0,1,2\}$ and initial stock $x_0\in\{0,1\}$ generate 12 augmented worlds. No initial measurement is available. The mechanism and bias remain fixed throughout each trajectory. The local action is charge input $q\in\{0,1,2\}$ and service/withdrawal $v\in\{0,\dots,d_t\}$. Charging precedes withdrawal, so

$$
v\le x_t+eq\le4,\qquad x_{t+1}=x_t+eq-v.
$$

Only safe actions are allowed; unmet demand incurs an explicit penalty and is not itself a hard feasibility violation. The observation after both actions is $y_{t+1}=x_{t+1}+b$. The observer does not receive an independent observation of expense, stock, efficiency or bias. The accrued cost is

$$
C_{t+1}=C_t+(4-e)q+4(d_t-v),\qquad C_0=0.
$$

No salvage value or terminal stock requirement is imposed. These costs, demands and conversion units are synthetic. They isolate the interaction of evolving physical state, observation dependence, hard capacity safety and hidden accumulated cost; they are not calibrated storage engineering parameters.

The system-informed oracle knows $e,x_0$ and the deterministic demand schedule. Its minimum cost is 18, 15, 6, 6 respectively for $(e,x_0)=(1,0),(1,1),(2,0),(2,1)$. The implementation independently checks all four oracle values by enumeration of every open-loop schedule (6*9*12=648 per mechanism, discarding infeasible schedules). The oracle is independent of sensor bias. Terminal regret uses this same initial mechanism and initial state.

### Exact and approximate controllers

Use the exact augmented posterior, a rectangular closure retaining the joint physical/cost projection $(e,x_0,x_t,C_t)$ and the bias marginal, and a closure that restores the entire initial bias range after each observation. These two closures deliberately drop relationships between physical state and bias while preserving the current physical/cost projection when applied once. Repeated approximate updates can inflate the physical projection. All selected actions must be safe on the current retained set. The update and action menu are fixed for each architecture.

The outer Bellman solver evaluates every common-safe action and every outer-compatible observation at each depth, using terminal worst regret. Separately, the exact restricted-controller search from Proposition 17 checks each integer threshold on genuine paths, retaining the fixed architecture and outer safety constraints. Costs are integers; no numerical tolerance or floating-point LP proof is required. The exact full-history optimum of 6 also supplies a lower bound for all compressed controllers.

| Architecture | Best actual regret (exact restricted search) | Actual regret of outer-DP policy | Outer certificate |
| --- | ---: | ---: | ---: |
| Exact posterior | 6 | 6 | 6 |
| Rectangular | 10 | 10 | 12 |
| Forget bias | 12 | 12 | 12 |

For the rectangular architecture, thresholds 6,7,8,9 are infeasible and 10 is feasible, with its policy replayed safely over every initial world. For forgetting, thresholds 6 through 11 are infeasible and 12 is feasible. These are exact restricted optima under the **outer-set safety rule**, not universal lower bounds for every controller that compresses physical information or every independently certifiable safety architecture.

The rectangular architecture loses 4 regret units relative to the exact information state and adds 2 units of certificate conservatism; the outer-optimized policy is actually optimal within that architecture. Forgetting bias loses 6 regret units with no extra global regret certificate gap in this example. Thus the amount of certificate conservatism does not rank the actual quality of representations. Neither closure demonstrates a measured computational benefit; in fact the outer Bellman search visited 189, 272 and 198 distinct cached state-depth pairs for exact, rectangular and forgetting respectively. These implementation-specific counts show why dropping dependencies does not guarantee easier computation.

### Small witness sets

Keeping the initial controller summary fixed to the complete 12-world class, greedy deletion finds a single initial world $(e,b,x_0)=(2,1,0)$ sufficient to rule out threshold 9 for the rectangular architecture, and $(2,0,0)$ sufficient to rule out threshold 11 for forgetting. The search still requires safety over the entire outer summary along every witnessed trajectory, and the same update rule. These are strong architecture-specific lower bounds, not claims that a controller informed of that single true world would incur the regret. Combining each witness with an independently replayed feasible policy yields the exact optimal values 10 and 12. This illustrates the utility of lower witnesses even when the full outer model exaggerates worst loss.

### Where the certificate gap comes from

The outer-optimal policy is replayed over all genuine trajectories and separately over every outer observation branch. Distinct terminal summaries (not number of paths) give:

| Architecture | Truly reached summaries | Outer reachable summaries | Upper loss on reached summaries | Upper loss on artificial summaries | Actual loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| Exact | 8 | 8 | 6 | none | 6 |
| Rectangular | 8 | 28 | 10 | 12 | 10 |
| Forget bias | 8 | 27 | 12 | 12 | 12 |

The two-unit rectangular certificate gap is entirely due to artificial terminal summaries. Merely tightening scalar target bounds within already reached summaries cannot remove that gap. A useful refinement would exclude impossible paths while retaining a manageable representation. This is distinct from improving the physical controller itself.

### Dynamic physical and economic queries

For each selected outer-optimal policy, evaluate two scientific terminal queries: actual final stock $x_T$, and paired optimized system-informed cost reduction $G(e,x_0)=v^{(3)}_e(x_0)-v^{(4)}_e(x_0)$ from expanding the storage capacity from three to four, using the same initial mechanism/state and deterministic demand schedule in both counterfactual optimizations. This intervention is stipulated. It changes the full oracle opportunity set, not the actual selected policy. Its exact values for $(e,x_0)=(1,0),(1,1),(2,0),(2,1)$ are 0,0,0,2. Capacity relaxation is beneficial in only one of the four physical mechanisms/initial conditions; a strict benefit is not identified by the initial evidence.

Compute maximum scalar error radius across genuine terminal histories, across unions of genuine states sharing the retained summary, and across the reached outer sets, in that order.

| Architecture | Final-stock radii (history, grouped, outer) | Capacity-gain radii (history, grouped, outer) |
| --- | --- | --- |
| Exact | (1/2,1/2,1/2) | (1,1,1) |
| Rectangular | (1/2,1/2,1) | (1,1,1) |
| Forget bias | (1/2,1/2,1) | (1,1,1) |

Even for these controllers, conservative outer stock uncertainty can be double the actual summary-conditioned radius. The full-state oracle comparison is a paired economic response, not an observed market price or a derivative. The terminal query evaluations are diagnostic **for the selected regret-optimized controllers**; they are not claims of simultaneous optimum for the three loss families. A joint contract can be imposed in the threshold synthesis by using a terminal common-answer feasibility test as described above. The script does not yet implement that joint optimization.

## 5. Validation and reproducibility

Run from the root:

    python docs/verify-dynamic.py

The script uses only the Python standard library. It was executed locally successfully; its final Git blob SHA-1 is 5af85d82cc3b2efaebbb1cb005b63619f0e76bc0. It asserts the exact three optima and policy losses, performs all-world safety/containment replay, tests exact threshold feasibility with true-world grouping and mechanism-informed pruning, finds the two single-world lower witnesses, independently enumerates 648 schedules for each of four oracle cases, checks paired capacity gain, and verifies terminal summary counts and actual/artificial certificate decomposition. All arithmetic used for losses and target radii is integer or exact rational. The exact and compressed programs share the same transition and cost model: this is internal cross-checking, not independent empirical evidence.

The benchmark is finite, deterministic and three-stage, with explicitly stipulated observation and capacity dynamics. The controller class is deterministic and uses no memory outside the retained summary/time; its outer-set safety rule is a deliberate restriction. The synthesis is combinatorial and no general scalability, actual storage reduction, lifecycle cost advantage, empirical coverage or publication novelty is established. The literature checks in this note are targeted, not an exhaustive priority review.

## 6. Research directions after the new results

1. **Refinement with two-sided certificates.** Use architecture-specific witnesses and artificial-branch counterexamples to refine the retained physical/observation relations selectively. Seek lower/upper bounds without enumerating all genuine or outer histories. Separate safety conservatism, memory restrictions and policy optimization loss. An outer closure refinement is not automatically a measured efficiency gain.
2. **Quantitative approximate continuation.** Derive physically justified directed excess bounds for conditional transitions and explicit treatment of unmatched observation labels. Use terminal query loss moduli only with the correct augmented state and matched semantics.
3. **Joint dynamic scientific contract.** Implement threshold feasibility for regret, terminal physical response and paired counterfactual targets simultaneously, with a single summary-based joint answer where required. Extend to actions that alter observation quality, explicit measurement choices and state-dependent acquisition costs.
4. **General continuous reference.** Combine the existing prospective observation-cell characterization, behavioral reduction, and certified uncertain-matrix separation with multi-stage physical dynamics. Determine where exact polytopic constructions apply and where global approximation is necessary.
5. **Resource and empirical assessment.** Measure actual construction and stored transition/representation costs, including independent evaluator and certificate cost; compare against strong full-state and finite-memory baselines. Validate physical and observation mechanisms independently before deployment.

The contribution of this stage is a constructive separation between the true achievable capability of a compressed dynamic representation, the policy delivered by a conservative algorithm, and the error certificate it can justify. This is a prerequisite for optimizing the representation itself rather than merely the underlying physical decisions.

## Consolidated refinement and information-limit extension

[Research synthesis](research-synthesis.md) proves the persistent observation-equivalence obstruction in this storage example: worlds (e,b,x0)=(2,1,0) and (2,0,1) produce identical operating measurements under every common-safe policy, but terminal stocks differ by 1 and paired capacity gains by 2. The irreducible radii 1/2 and 1 are attained with regret 6. The new relation-key study certifies an exact current-inventory/bias key and a task-sufficient initial-inventory key; the joint terminal contract is optimized in the outer model. One exact calibration at the four possible stage boundaries makes both terminal queries exact, with operating regrets 1,1,4,6. These results extend the diagnostics above without changing their reported optima or assuming measured savings.

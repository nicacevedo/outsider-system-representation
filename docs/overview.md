# Outsider System Representation

**Research framework for sufficient physical–economic system representation under structural uncertainty.**

## Motivation

An outsider cannot fully observe, identify or computationally reproduce a complex system. Available evidence may include noisy measurements, experiments, physical laws, device properties, economic institutions, prior models, literature and expert knowledge. None of the candidate representations, including the most detailed simulator, is automatically ground truth.

Different combinations of information, mechanisms, granularity, assumptions and algorithms generate different optimal decisions and scientific conclusions. The goal is not simply to choose the best-fitting model or the cheapest nominal optimum. It is to design the least resource-intensive representation that can credibly answer a declared family of questions: feasible behavior, decisions under alternative objectives, physical and economic outcomes, marginal signals, risks and counterfactuals.

Two limitations must be separated:
- **Epistemic:** evidence may not identify the system or even the answer to a specific query.
- **Computational:** even sufficiently understood mechanisms may be too expensive to represent or optimize directly.

## Current entry point

Read [canonical theory](canonical-theory.md) for the consolidated problem definition, prospective guarantees and dependency map; [research audit](research-audit.md) for the December 12 validation record, literature correction and prioritized research gates; and [constructive theory IV](behavior-and-certificates.md) for the minimum behavioral-rank and uncertain-matrix regret results. The earlier documents are development records; the canonical formulation takes precedence where notation or scope differs.

## Core formulation

Let $S^\dagger$ denote the unknown system, $I$ the evidence and assumptions, $\mathcal U(I)$ the evidence-supported set of plausible systems, $\mathcal Q$ the intended query family, and $\mathfrak R_m$ a representation package indexed by design choices $m$. For query $q$ and fidelity criterion $k$, let $\ell_{q,k}(\mathfrak R_m,S)$ measure the inadequacy of its answer or implemented decision under system $S$.

$$
\begin{aligned}
\inf_{m}\quad & C(\mathfrak R_m;\mathcal Q)\\
\text{subject to}\quad&
\sup_{S\in\mathcal U(I)}
\ell_{q,k}(\mathfrak R_m,S)\leq\epsilon_{q,k},
\quad \forall q\in\mathcal Q,\ \forall k,\\
&\mathfrak R_m\in\mathfrak R_{\rm adm}.
\end{aligned}
$$

$C$ accounts for information, model construction, calibration, computation, implementation, validation and maintenance. $\mathfrak R_{\rm adm}$ imposes justified structural, informational and computational restrictions. Guarantees are conditional on the uncertainty set covering reality and on valid evaluation or certification. The infimum need not be attained; the requirements may be infeasible.

Optimization queries embed model-specific optimization problems, but simulations, comparative statics and causal queries need not. The representation must be independent of any *single* analyst objective while remaining sufficient for its declared uses.

## Research documents

| Document | Purpose |
| --- | --- |
| [Formal framework](framework.md) | Mathematical objects, master problem, specializations, conditional guarantees and impossibility results |
| [Methodology and research roadmap](methodology.md) | Representation construction, independent assessment, fidelity selection, experiments and benchmark design |
| [Annotated literature](literature.md) | Selected foundational and modern research, relevance, limitations and research positioning |
| [Refined foundations](refined-foundations.md) | Evidence informativity, information compression, common implementation, query-family bounds and procedural design |
| [Focused research agenda](research-agenda.md) | Ranked theoretical targets, analytic example, benchmarks and falsifiable milestones |
| [Gap-closure theory](gap-closure-theory.md) | Assumption-indexed uncertainty, dynamic information, common policies, certification and experimental design |
| [Gap-driven literature review](gap-driven-literature.md) | Targeted third-stage interdisciplinary review, including verified recent records and open research obligations |
| [Constructive information theory](constructive-information.md) | Exact conflict-cover, adaptive acquisition and bounded-error information-radius results |
| [Constructive representation theory](constructive-representation.md) | Exact polyhedral regret certificates, objective-domain compression and linear structural quotients |
| [Worked benchmark](constructive-benchmark.md) | Analytical examples and verified numerical checks; [Python verification script](verify-constructive.py) |
| [Coupled-system theory](coupled-system-theory.md) | Uncertain feasibility, exact regret LPs, convergent certificates for correlated uncertainty, nonanticipativity, structural quotients and inner–outer bounds |
| [Coupled-device benchmark](coupled-benchmark.md) | Exact finite-world decision and response calculations, joint acquisition/architecture costs and information timing; [verification script](verify-coupled.py) |

## Non-negotiable principles

1. No simulator or ensemble consensus is treated as truth without independent justification.
2. Separate uncertainty about reality from numerical approximation and optimization error.
3. Preserve physical opportunities, implementability and information patterns, not merely nominal costs.
4. Preserve marginal responses, finite changes, economic institutions and intervention semantics separately where needed.
5. Report partial identification and abstain from unsupported precision; do not equate coverage with narrowness.
6. Judge representation adequacy across an explicit query domain and independent evidence, with noncompensable safety and feasibility requirements.
7. Allocate additional modeling detail or information to consequential failures, while preserving coherence across queries and modules.

## Status and scope

Research concept and mathematical synthesis, not a validated software implementation or a claim of established novelty. The documents distinguish standard mathematical results from proposed methodology and open problems. Analytical toy benchmarks and reproducible numerical cross-checks are included; no application-specific data, validated general implementation or empirical real-system guarantees are included yet. The framework is domain-agnostic; energy and infrastructure examples are illustrative.

## Reproduce the validation

The two existing verification scripts were rerun from byte-identical copies of their committed blobs and passed. The independent [verify-audit.py](verify-audit.py) also passed. See [research audit](research-audit.md) for exact hashes, environment and limitations.

## Joint evidence and verified continuous optimization (December 12, 2026)

[Constructive theory V](joint-evidence-and-certification.md) extends the information radius to joint observation errors, implements exact small-instance behavioral-rank enumeration, and integrates correlated observations with physical, economic and decision responses. [verify-joint.py](verify-joint.py) validates the integrated continuous example with exact rational bounds; [verify-exchange.py](verify-exchange.py) closes the outer minimax gap exactly in a two-alternative continuous example. See the theory note for assumptions, exact values and limitations.

## Prospective design and learning-preserving summaries (December 12, 2026)

[Constructive theory VI](prospective-design.md) proves an exact observation-cell vertex criterion for continuous prospective multi-query contracts in a fixed-normal, fixed-slope polyhedral class, constructs an observation-dependent policy, and formalizes continuation-compatible representations. [verify-prospective.py](verify-prospective.py) checks all eight sensor subsets, four minimum-cost contracts, and a future-learning counterexample using exact rational arithmetic.

## Sequential learning and safe approximate representations

[Constructive theory VII](sequential-representation.md) gives an exact finite adaptive acquisition and commitment DP (Proposition 15), implements continuation-compatible history compression, and establishes conservative set-valued update soundness (Proposition 16). [verify-sequential.py](verify-sequential.py) and [verify-closure.py](verify-closure.py) reproduce the 12-world benchmark, adaptive versus fixed costs, deadline effects, 595-history/77-class quotient, and conservative bias compression checks.

## Dynamic physical systems and two-sided approximation certificates

[Constructive theory VIII](dynamic-approximation.md) and [verify-dynamic.py](verify-dynamic.py) separate exact information-state performance, optimal actual compressed-controller performance, and conservative outer certificates in a three-period physical storage benchmark. Propositions 17–18 give exact finite restricted-policy synthesis, witness-world lower bounds, and quantitative reached-set/branch certificate and scalar-response bounds.

## Current consolidated research map and regression (December 12, 2026)

Start with [research synthesis](research-synthesis.md) for the current theorem ledger, dependency-based roadmap, new relation-key construction and invariant observational ambiguity results (Propositions 19–20), and full ten-script regression record. The [canonical theory](canonical-theory.md) remains the general problem specification. All prior benchmark scripts and the new [verify-refinement.py](verify-refinement.py) passed; use [verify-all.py](verify-all.py) to rerun the suite. The results remain conditional on the specified synthetic systems and evidence assumptions, not empirical validation or a claim of novelty.

## Compositional network construction and measured comparisons

[Constructive theory IX](compositional-network.md) adds Propositions 21–22: exact common feasibility and regret through conditional-product local budget interfaces, and exact paired economic value-curve sets. The [network reference](verify-network.py) compares all candidate regrets with full-world evaluation, enumerates 32 prospective sensor designs, tests rectangularization and an omitted regime, and measures serialized uncertainty payloads and batched runtime. At ten devices the measured factor payload is 388 vs 81,094 bytes and the batched compositional computation 29.6 vs 196.1 ms; smaller instances favor the full-world vectorized baseline. These are synthetic, workload-specific measurements, not full lifecycle advantage. The [regression runner](verify-all.py) now executes eleven scripts.

## Aggregate-evidence experiments and task-directed construction

[Constructive theory X](network-sweep.md) consolidates the multi-resource, aggregate-evidence, sensor-design, coverage-stress and joint-response experiments (Propositions 23–24). [Constructive theory XI](task-directed-refinement.md) gives the exact finite task-directed predicate-selection theorem (Proposition 25) and an independently cross-checked 114-case experiment: a strict outer representation suffices for the decision contract in 32/38 networks and for the joint scalar contract in 27/38. [Refinement literature](refinement-literature.md) identifies the closest antecedents and baseline obligations. [verify-all.py](verify-all.py) now includes all sixteen test programs; all passed in fresh runs, with the final two executed separately after the combined run reached the execution limit.

## Factored representation construction

[Constructive theory XII](factored-refinement.md) adds Propositions 26–27: evidence-derived local supports, frontier-based exact separation and nested conflict-guided minimum-cost predicate selection without expanding the global world/action lists. [verify-factored-refinement.py](verify-factored-refinement.py) checks 24 overlapping-factor relations and 30 small cost-selection comparisons, including binding capacities; a structured 32-device case admits 601,080,390 outer mechanisms with peak candidate separation table 424. Three binding six-device cases require more costly representations for joint scalar response than decision preservation alone. The scaling family is symmetric with zero expansion gains; the separate binding cases test nonzero gains. No general tractability or lifecycle advantage is established.

## Measurement-conditioned design and replayable certification

[Constructive theory XIII](measurement-certification.md) adds Propositions 28–30: exact bounded-error measurement compilation with persistent shared bias, independent replay of minimum-cost representation certificates, and two-sided paired-gain bounds from rounded profile keys. [verify-measurement-certificates.py](verify-measurement-certificates.py) passes seven certificates, 30 noisy overlapping sensor-system tests and four tampering rejection tests. [verify-profile-envelopes.py](verify-profile-envelopes.py) passes 144 exact endpoint-bracket comparisons; in one 16-device binding case grid 4 retains 1,665 versus 4,496 peak states with min/max gain brackets [14,17] and [59,60]. Synthetic data, assumed costs, no empirical validity or general speed guarantee. The regression runner lists nineteen programs; only the two new programs were run in this stage.

## Critical review and corrective audit (December 12–13, 2026)

Read [critical-review.md](critical-review.md) before interpreting the research ledger or historical verification claims. Two confirmed false-acceptance defects in the measurement certificate checker were corrected (invalid original-world mechanism vectors and undeclared objective indices). New adversarial regressions reject both counterexamples; an independent sensor enumeration reproduces all 4,786 cells and stress counts. A direct exact-factor baseline also shows that the count-only sufficient N=32 representation needs 424 versus 95 peak scalar regret DP states: lower predicate cost is not lower computational cost. The runner now lists 22 programs; the entire post-patch suite was not rerun in this audit. No independent physical validation or universal correctness claim.

## Current corrective follow-up

[Follow-up critical audit](critical-review-followup.md) records two additional false-bracket counterexamples outside P30's integer/positive-resource domain and the patched envelope function, full current measurement-checker and factored-refinement executions, 96 independent certificate optimum crosschecks and 2,560 independent profile-bracket checks. Ordering changes exact DP peak entries from 59 to 16,374 at N=20, while count-only outer has 175. The runner lists 25 tests; seven were freshly executed in the follow-up. No complete current regression, general resource advantage, empirical or formal verification claim.

## Current-source assurance audit (December 13)

[Current assurance audit](current-assurance-audit.md) supplements the [critical review](critical-review.md) and [follow-up](critical-review-followup.md). It records current source identities, fresh local-link inspection, four reproduced malformed frontier requests and their correction, and 3,328 independent finite count/separation comparisons against the extracted patched oracle functions. The 26-program runner is registered but not freshly executed as a whole. No full post-patch regression, empirical coverage, lifecycle optimum or publication priority is established.

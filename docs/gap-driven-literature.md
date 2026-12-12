# Gap-driven literature review: structural knowledge, dynamic information, and certified representation

[Overview](overview.md) · [Existing bibliography](literature.md) · [Refined foundations](refined-foundations.md) · [Gap-closure theory](gap-closure-theory.md) · [Research agenda](research-agenda.md)

**Search date:** December 11, 2026. This is a targeted third-stage narrative review of gaps in the outsider-system-representation framework, not a systematic review or exhaustive citation audit. Publisher, proceedings, university and author records were preferred. Annotations reflect the scope visible in those records and abstracts; not every proof or experiment was independently checked. Publication status is specified for recent work where relevant. Search results were selected by methodological fit, not by novelty or citation counts. Older relevant sources take precedence over recent but peripheral papers.

## 1. Reading priorities: the strongest additions

| Priority | Source | Why it belongs in the core theory |
| --- | --- | --- |
| 1 | van Waarde et al. (2020, 2023), data informativity | Necessary/sufficient information for a property or common controller without identifying the system. |
| 2 | Masten & Poirier (2020, 2021), breakdown and falsification frontiers | Makes structural assumptions and their fragility a first-class output rather than choosing one convenient uncertainty radius. |
| 3 | Cerreia-Vioglio et al. (2026 issue), decision-making under misspecification | Explicit treatment of structured models as approximations, beyond ambiguity among nominal models. |
| 4 | Andrews & Kwon (2024), misspecified moment inequalities | Explains spurious precision and weak specification-test power when maintained models are wrong. |
| 5 | Pflug & Pichler (2009, 2012, 2014), nested distributions/distance | Quantifies how stochastic approximation and information timing affect decisions. |
| 6 | Subramanian et al. (2022), approximate information states | Constructive history compression for partially observed planning, with performance bounds. |
| 7 | Huan, Jagalur & Marzouk (2024), optimal experimental design | Comprehensive modern synthesis for choosing measurements according to explicit inferential or decision objectives. |
| 8 | Royset (2020), stability and error analysis | General approximation bounds using graphs/epigraphs; relevant to nonconvex, nonsmooth constraints and solution mappings. |
| 9 | Xia & Bareinboim (2025), lossy causal abstraction | Distinct interventions may be collapsed by a representation; explicit query translation and identification conditions. |

These works do not imply that the proposed unified framework is new. They identify the most important existing mathematical machinery to study before asserting contributions.

## 2. Unfalsified systems, model discrepancy and assumption sensitivity

| Source | Connection and limitation |
| --- | --- |
| Milanese & Vicino (1991), [Optimal estimation theory for dynamic systems with set membership uncertainty: An overview](https://doi.org/10.1016/0005-1098(91)90134-N) | Classical unknown-but-bounded noise and feasible parameter/response sets. Coverage depends on the validity of the bounds and structural universe. |
| Smith & Doyle (1992), *Model Validation: A Connection Between Robust Control and Identification* | Robust validation using model sets with unmodeled but bounded dynamics; see the [Caltech repository](https://authors.library.caltech.edu/records/0e5g4-tfm39). Nonfalsification is not proof of correctness. |
| Safonov & Tsao (1997), *The Unfalsified Control Concept and Learning*; [researcher's collection](https://ee.usc.edu/~msafonov/Unfalsified.html) | Focuses on which controllers are consistent with the observations and performance specification. Distinguish controller performance evidence from plant structural identification. |
| [H-infinity set membership identification: A survey](https://www.sciencedirect.com/science/article/abs/pii/S0005109805002773) | Model-set identification, finite data and unmodeled dynamics in robust design. Useful computational bridge for a specified dynamical class, not universal structural discovery. |
| [Unified Set Membership theory for identification, prediction and filtering of nonlinear systems](https://www.sciencedirect.com/science/article/pii/S000510981100344X) (2011 record) | Nonlinear bounded-error identification and prediction. Requires justified regularity and error assumptions. |
| Brynjarsdóttir & O'Hagan (2014), [Learning about physical parameters: the importance of model discrepancy](https://doi.org/10.1088/0266-5611/30/11/114007) | Calibration and discrepancy confounding; good fit does not ensure physically meaningful estimated parameters or extrapolation. |
| Athey & Imbens (2015), [A Measure of Robustness to Misspecification](https://doi.org/10.1257/aer.p20151020) | Specification sensitivity of target estimates; variation over candidate specifications is diagnostic, not a coverage certificate. |
| Ho & Rosen (2017), [Set Identification, Moment Restrictions, and Inference](https://doi.org/10.1146/annurev-economics-063016-103658) | Partial identification and inference using equality/inequality restrictions. Requires separating population identified sets from sample confidence sets. |
| Masten & Poirier (2020), [Inference on Breakdown Frontiers](https://doi.org/10.3982/QE1288) | Boundary of assumptions supporting a specific conclusion. Direct motivation for a representation/query adequacy frontier. |
| Molinari (2020), [Microeconometrics with partial identification](https://www.sciencedirect.com/science/article/pii/S1573441220300027) | Broad review including random sets and computation of sharp identified regions. Sharp bounds are relative to maintained assumptions. |
| Masten & Poirier (2021), [Salvaging Falsified Instrumental Variable Models](https://doi.org/10.3982/ECTA17969) | Minimally nonfalsified relaxations and falsification adaptive sets. The generic extension to physical mechanism relaxations requires new residual definitions and inference. |
| Armstrong & Kolesár (2021), [Sensitivity analysis using approximate moment condition models](https://doi.org/10.3982/QE1609) | Bias-aware inference when structural/statistical moments hold only approximately. Local asymptotic framework; not an unconditional certificate for arbitrary omitted mechanisms. |
| Bonhomme & Weidner (2022), [Minimizing sensitivity to model misspecification](https://doi.org/10.3982/QE1930) | Local minimax estimation and confidence intervals around a reference model. Provides a useful bias–variance/robustness benchmark for quantities of interest. |
| Andrews & Kwon (2024), [Misspecified Moment Inequality Models: Inference and Diagnostics](https://doi.org/10.1093/restud/rdad033) (online 2023; [correction](https://doi.org/10.1093/restud/rdad056)) | Standard confidence sets can exhibit spurious precision under misspecification; specification tests may have low power. Avoid treating a non-rejected model class as true. |
| Cerreia-Vioglio, Hansen, Maccheroni & Marinacci (2026 issue, online June 17, 2025), [Making Decisions Under Model Misspecification](https://doi.org/10.1093/restud/rdaf046) | Decision theory for uncertainty both among structured models and around them. Connects naturally to structured alternatives plus discrepancy neighborhoods. |
| National Research Council (2012), [Assessing the Reliability of Complex Models, chapter on uncertainty quantification](https://www.nationalacademies.org/read/13395/chapter/7) | Model discrepancy, calibration, inference and extrapolation. Discrepancy correction outside data domains requires additional assumptions. |

**Consequence:** replace a single unexamined uncertainty set with a family indexed by independently justified assumption relaxations. Report nonfalsification, robustness, identified sets and sensitivity separately. Theoretical coverage cannot be manufactured by setting a radius to fit the evidence.

## 3. Data informativity, common implementation and information-preserving dynamics

| Source | Connection and limitation |
| --- | --- |
| Littman, Sutton & Singh (2001), *Predictive Representations of State*, NeurIPS | State as predictions of action-conditioned future observations; avoids requiring a unique latent-state description. |
| Singh, James & Rudary (2004), *Predictive State Representations: A New Theory for Modeling Dynamical Systems*, UAI | System-dynamics matrix and predictive state realization; useful for defining query-relevant observable structure. Does not identify arbitrary unobserved interventions. |
| Ben-Tal, Goryashko, Guslitzer & Nemirovski (2004), [Adjustable robust solutions of uncertain linear programs](https://doi.org/10.1007/s10107-003-0454-y) | Explicit timing of here-and-now and adjustable decisions; recourse and tractable restrictions. A system-specific solution chosen with unobserved parameters is not implementable. |
| Iyengar (2005), [Robust Dynamic Programming](https://doi.org/10.1287/moor.1040.0129) | Robust Bellman methods under rectangularity. The assumption affects the physical meaning of uncertainty, not only the algorithm. |
| Pflug & Pichler (2009), [Version-Independence and Nested Distributions in Multistage Stochastic Optimization](https://doi.org/10.1137/080718401) | Joint treatment of stochastic processes and their filtrations. |
| Pflug & Pichler (2012), [A Distance for Multistage Stochastic Optimization Models](https://doi.org/10.1137/110825054) | Optimal-value stability under nested-distance approximation and specified assumptions. Relevant to scenario and temporal compression, not a universal controlled-system guarantee. |
| Pflug & Pichler (2014), [Multistage Stochastic Optimization](https://doi.org/10.1007/978-3-319-08843-3) | Book-length treatment of information, scenario trees and sequential decision approximation. |
| Reissig, Weber & Rungger (2017), [Feedback Refinement Relations for the Synthesis of Symbolic Controllers](https://doi.org/10.1109/TAC.2016.2593947) | Formal conditions for concretizing an abstract policy; core precedent for executable lifting. |
| [A survey of adjustable robust optimization](https://www.sciencedirect.com/science/article/pii/S0377221718307264) (2019 issue) | Decision rules, information timing and adjustable robustness. |
| van Waarde, Eising, Trentelman & Camlibel (2020), [Data Informativity: A New Perspective on Data-Driven Analysis and Control](https://doi.org/10.1109/TAC.2020.2966717) | Distinguishes sufficient data for system identification from sufficient data for common analysis/control tasks. Direct predecessor, not a concept invented here. |
| Subramanian, Sinha, Seraj & Mahajan (2022), [Approximate Information State for Approximate Planning and Reinforcement Learning in Partially Observed Systems](https://www.jmlr.org/papers/v23/20-1165.html) | Approximate sufficient history statistics and dynamic-programming performance bounds. The objective and predictive conditions matter; extension to heterogeneous objectives and structural interventions is not automatic. |
| Goyal & Grand-Clément, [Robust Markov Decision Processes: Beyond Rectangularity](https://doi.org/10.1287/moor.2022.1259) (online 2022) | Factor-structured ambiguity reduces conservatism from ignoring dependence; still uses a structured uncertainty class. |
| van Waarde, Eising, Camlibel & Trentelman (2023), [The Informativity Approach: To Data-Driven Analysis and Control](https://doi.org/10.1109/MCS.2023.3310305) | Detailed tutorial on data-consistent systems, common controllers and mathematical tests. |
| [Adjustability in robust linear optimization](https://doi.org/10.1007/s10107-023-02049-w) | Conditions and algorithms to quantify the value of adjustment under prescribed uncertainty and decision timing. |
| Ou & Bi (2025), [Sequential decision-making under uncertainty: a robust MDPs review](https://doi.org/10.1007/s10479-025-06738-x) | Ambiguity structures, rectangularity and complexity. Preserving a shared unknown parameter may increase computational difficulty. |
| Zhang et al. (January 28, 2026), [Data-driven control handling noisy input-state data and noisy input-output data: a survey of trends and techniques](https://doi.org/10.1007/s11432-025-4654-y) | Recent overview of quadratic matrix inequalities, fundamental-lemma methods, prior knowledge, and noisy observations for linear discrete-time systems. |
| Van den Hof et al. (September 2026), [Data-informativity conditions for structured linear systems with implications for dynamic networks](https://doi.org/10.1016/j.automatica.2026.113110) | Especially relevant to heterogeneous subsystem knowledge: structural zeros and known modules can relax informativity requirements for estimating a target module. |
| Cao, Wang & You (2026 DOI record), [Data informativity for linear systems with partially known parameters](https://doi.org/10.1016/j.automatica.2026.113361) | Encodes known and unknown matrix entries and gives exact informativity conditions for several tasks in the specified linear setting. Promising initial mathematical setting. |
| [Characterizing simulation relations through control architectures in abstraction-based control](https://doi.org/10.1016/j.automatica.2026.113040) (2026) | Relates simulation notions to concretization procedures, emphasizing that the interface is part of an abstraction's meaning. |
| [Hierarchical control for cyber–physical systems via general approximate alternating simulation relations](https://doi.org/10.1016/j.nahs.2026.101705) (August 2026) | Conditions for controller refinement in a specified class; strengthens the case for formal lifting beyond distance between feasible sets. |
| Morton, Dowson & Pagnoncelli (June 5, 2026), [MDP modeling for multi-stage stochastic programs](https://doi.org/10.1007/s10107-026-02368-8) | Connects multistage optimization and MDPs, including decision-dependent uncertainty and policy-graph approaches. |
| Pflug & Pichler (November 26, 2026), [Approximation of Multistage Stochastic Processes](https://arxiv.org/abs/2611.35763) **preprint** | Nested-distance scenario-tree construction and allocation of scenario counts. Recent, directly relevant to minimum sufficient temporal representation; preprint claims should be independently checked before use. |

**Consequence:** a static opportunity set or ordinary distributional distance is insufficient for dynamic queries. Preserve the observation interface, policy constraints, chronology, shared unknown parameters and feasible recourse. Compare the cost of conservatively rectangularizing uncertainty against the loss of learning opportunities and physical consistency.

## 4. Economic responses, structural counterfactuals and optimization stability

| Source | Connection and limitation |
| --- | --- |
| Royset (2020), [Stability and Error Analysis for Optimization and Generalized Equations](https://doi.org/10.1137/19M1251424) | Graph/epigraph distances and nonconvex optimization solution/error bounds. More general than smooth derivatives; assumptions and the specific metric still matter. |
| Mogstad & Torgovitsky (2018), [Identification and Extrapolation of Causal Effects with Instrumental Variables](https://doi.org/10.1146/annurev-economics-101617-041813) | Policy-relevant effects can require extrapolation beyond the individuals or interventions identified by the evidence. |
| Stoye (2012 issue), [Minimax regret treatment choice with covariates or with limited validity of experiments](https://doi.org/10.1016/j.jeconom.2011.06.012) | Decision regret when limited external validity leaves even the sign of a relevant effect unidentified. |
| Kallus & Zhou (2020), [Confounding-Robust Policy Evaluation in Infinite-Horizon Reinforcement Learning](https://proceedings.neurips.cc/paper/2020/hash/fd4f21f2556dad0ea8b7a5c04eabebda-Abstract.html) | Sharp bounds under a specified stationary confounding sensitivity model; observed decisions may reflect information hidden from the outsider. |
| Christensen & Connault (2023), [Counterfactual Sensitivity and Robustness](https://doi.org/10.3982/ECTA17232) | Computational bounds on counterfactuals as latent distributions vary while other structure is maintained. Do not generalize to all structural misspecification. |
| Schwaeppe, Thams, Walter & Moser (2024), [Finding better alternatives: Shadow prices of near-optimal solutions in energy system optimization modeling](https://doi.org/10.1016/j.energy.2024.130558) | Marginal signals differentiate alternatives with similar costs. Not all shadow prices are comparable across nonconvex models or market rules. |
| Ren, Mohajerin Esfahani & Georghiou (2025), [Inverse Optimization via Learning Feasible Regions](https://proceedings.mlr.press/v267/ren25d.html) | Learns feasible regions with known linear objectives; can represent discontinuous input–decision responses. Unknown incentives and unobserved constraints remain possible sources of nonidentification. |
| Elmachtoub, Lam, Lan & Zhang (2025), [Dissecting the Impact of Model Misspecification in Data-Driven Optimization](https://proceedings.mlr.press/v258/elmachtoub25a.html) | Important comparative benchmark for estimate-then-optimize and integrated learning, conditional on the model and loss setup. |
| Xia & Bareinboim (2025), [Causal Abstraction Inference under Lossy Representations](https://proceedings.mlr.press/v267/xia25a.html) | Projected abstractions handle multiple low-level interventions that collapse into one high-level intervention. Gives identification conditions for some abstract queries from limited data. |
| [Counterfactual Identification and Latent Space Enumeration in Discrete Outcome Models](https://doi.org/10.1093/restud/rdaf058) (May 2026 issue) | Partial identification under a specified index structure with minimal assumptions on latent distributions; computation of counterfactual bounds. |
| [Counterfactual Analysis for Structural Dynamic Discrete Choice Models](https://doi.org/10.1093/restud/rdag039) (online May 11, 2026) | Sharp counterfactual identification sets, optimization-based welfare bounds and asymptotically uniform inference under specified discrete-choice assumptions. Especially relevant to Marschak's maxim and avoiding unnecessary parameter identification. |
| Felekis, Damoulas & Giampouras (July 2026), [Distributionally Robust Causal Abstractions](https://proceedings.mlr.press/v306/felekis26a.html) | Robust interventional consistency under distributional ambiguity in a causal abstraction framework. Not an unrestricted guarantee against wrong causal mechanisms. |
| Cabañas, Langseth, Nielsen & Salmerón (2026), [Accounting for Data Uncertainty in Counterfactual Reasoning](https://proceedings.mlr.press/v343/cabanas26a.html) | Bounds discrete causal queries when the data distribution itself is interval-valued. This combines sampling/data uncertainty and nonidentification, in a particular structural causal model class. |
| Nartallo-Kaluarachchi et al. (December 2026), [Interpretable attribution of decision-relevant uncertainty in AI](https://doi.org/10.1038/s42256-026-01340-7) | Distinguishes uncertainty contributing to decisions from dominant output-variance modes. Attribution remains conditional on the ensemble and surrogate adequacy. |

**Consequence:** cost error, value-gradient error, finite intervention changes, optimal decisions and implementable physical consequences are different objects. For a counterfactual, specify the mechanisms changed, retained invariants, observation/incentive effects and identification assumptions. Retain baseline/counterfactual dependence and test signs only with a meaningful indifference band.

## 5. Experiment design and adaptive evidence acquisition

| Source | Connection and limitation |
| --- | --- |
| Atkinson & Fedorov (1975), T-optimal experimental design for discrimination between rival models | Classical choice of experiments to distinguish mechanisms rather than merely estimate a parameter. Assumes a prescribed collection of candidate models. |
| Chaloner & Verdinelli (1995), *Bayesian Experimental Design: A Review* | Expected utility criteria for experiments. Requires a credible prior/model/utility. |
| [Optimal Experimental Design for Model Discrimination](https://pmc.ncbi.nlm.nih.gov/articles/PMC2743521/) (2009) | Explains refitting competing models during discrimination design and accounting for their parameter variation. |
| [Robustness of designs for model discrimination](https://www.sciencedirect.com/science/article/pii/S0047259X12002400) | Robust T-optimal designs and sensitivity to nominal parameter assumptions. |
| [Active learning for optimal intervention design in causal models](https://doi.org/10.1038/s42256-023-00719-0) (2023) | Causally informed sequential acquisition for desired outcomes; guarantees in particular causal settings. |
| Huan, Jagalur & Marzouk (2024), [Optimal experimental design: Formulations and computations](https://www.cambridge.org/core/journals/acta-numerica/article/optimal-experimental-design-formulations-and-computations/38BBD0DC1A0386FDF306B6C0167DF7D9), Acta Numerica 33, 715–840 | Best broad starting point for experiment objectives, computations, large-scale and sequential design. |
| Vayanos, Georghiou & Yu (online 2025), [Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160) | Strategic investment in what is revealed before recourse, with K-adaptability approximations. Structural learning is a further challenge beyond revealing uncertain quantities. |
| Shen, Dong & Huan (2025), [Variational sequential optimal experimental design using reinforcement learning](https://doi.org/10.1016/j.cma.2025.118068) | Non-myopic experimental design targeting discrimination, parameter inference or goals, with variational approximation. |
| Zhang, Dong, Liu & Huan (2026), *Goal-oriented sequential Bayesian experimental design for causal learning*, TMLR; [university project page](https://uq.engin.umich.edu/causal-learning.html) | Sequential interventions targeting selected causal quantities rather than full model discovery. Results depend on causal model assumptions and approximate inference; reported gene-network tests use simulated interventions. |
| University of Michigan [UQ & SciML publications](https://uq.engin.umich.edu/publications.html) | Useful curated pathway into Bayesian, goal-oriented and sequential experimental design, including optimal stopping preprints. |

**Consequence:** select experiments using reductions in query identification width, achievable robust regret or probability of incorrect scientific conclusions. An experiment that sharply reduces parameter variance is not necessarily informative for the desired intervention. Compare Bayesian, minimax and frequentist prospective design criteria without treating them as equivalent.

## 6. Statistical certification, model complexity and practice

| Source | Connection and limitation |
| --- | --- |
| Grünwald (2007), [The Minimum Description Length Principle](https://books.google.com/books/about/The_Minimum_Description_Length_Principle.html?id=mbU6T7oUrBgC) | Formalizes the cost of statistical representations through coding. Coding efficiency on historical data does not guarantee physical or intervention sufficiency. |
| Grünwald & Langford (2007), [Suboptimal behavior of Bayes and MDL in classification under misspecification](https://doi.org/10.1007/s10994-007-0716-7) | Specific counterexamples to the assumption that probabilistic or coding-based model selection necessarily achieves optimal predictive performance under misspecification. |
| Barber, Candès, Ramdas & Tibshirani (2021), [The limits of distribution-free conditional predictive inference](https://doi.org/10.1093/imaiai/iaaa017) | Explains limits of exact conditional coverage without distributional assumptions. Do not equate marginal prediction coverage with uniform query or counterfactual validity. |
| Howard, Ramdas, McAuliffe & Sekhon (2021), [Time-uniform, nonparametric, nonasymptotic confidence sequences](https://doi.org/10.1214/20-AOS1991) | Time-uniform inference under stated conditions; appropriate starting point for adaptive evidence and stopping protocols. |
| Angelopoulos, Bates, Candès, Jordan & Lei, [Learn then Test](https://www.gsb.stanford.edu/faculty-research/working-papers/learn-then-test-calibrating-predictive-algorithms-achieve-risk) (2022 working-paper record) | Multiple testing as a method for explicit statistical risk control. Requires measurable losses and valid calibration data; not causal identification. |
| [The Future of Sensitivity Analysis: An essential discipline for systems modeling and policy support](https://www.sciencedirect.com/science/article/pii/S1364815220310112) (2021) | Sensitivity analysis and scrutiny of model assumptions and framing. |
| [Sensitivity auditing: A practical checklist for auditing decision-relevant models](https://academic.oup.com/book/46867/chapter/414058910) (2023) | Assumption and decision-context auditing beyond numerical sensitivity of parameters. |
| Bibaut & Kallus (2025), [Demystifying Inference After Adaptive Experiments](https://doi.org/10.1146/annurev-statistics-040522-015431) | Review of when adaptivity invalidates inference and possible repairs. |
| [Conformal prediction with conditional guarantees](https://academic.oup.com/jrsssb/article/87/4/1100/8058684) (2025 issue) | Conditions for guarantees over specified families of covariate shifts; not unlimited conditional or interventional coverage. |
| Kuhn, Shafiee & Wiesemann (2025), [Distributionally robust optimization](https://doi.org/10.1017/S0962492924000084) | Broad survey of ambiguity sets, optimization and guarantees; structural misspecification needs additional mechanism modeling. |
| [Reduced-order modeling for engineering systems: survey and opportunities for digital twins](https://doi.org/10.1007/s00158-026-04310-0) (2026) | Modern goal-oriented and structure-preserving reduction survey, including optimization derivatives and adaptive refinement. |
| Chen, Berrett, Damoulas & Caprio (2026), [Bulk-Calibrated Credal Ambiguity Sets](https://proceedings.mlr.press/v306/chen26e.html) | Out-of-sample contamination and tractable credal ambiguity; relevant to distributional coverage, not all mechanisms. |
| Ohnemus, Fochesato, Zuliani & Lygeros (2026), [Loss-Aware Distributionally Robust Optimization via Trainable Optimal Transport Ambiguity Sets](https://proceedings.mlr.press/v306/ohnemus26a.html) | Objective-aware ambiguity-set geometry. Useful comparator, but evaluation uncertainty must not be tuned merely to justify the preferred answer. |
| [NASA-STD-7009B](https://standards.nasa.gov/standard/nasa/nasa-std-7009), 2024 revision | Model credibility, requirements, intended use, V&V and lifecycle documentation. Adopt relevant practices, not a claim of compliance or proof of validity. |

## 7. How these sources change the research agenda

| Previously unresolved gap | Strongest useful source family | Required methodological change |
| --- | --- | --- |
| Model set may omit reality | Set membership, model invalidation, discrepancy, misspecification | Explicit coverage premise; nested assumption relaxations; test power and out-of-domain discrepancy |
| One uncertainty radius chosen ad hoc | Breakdown/falsification frontiers | Report robustness boundaries for conclusions and minimal relaxations for rejected models |
| Same physical outcome distributions, different decisions | Nested distance, information states | Retain information timing and policy-indexed laws |
| Artificial time-varying structural uncertainty | Robust MDPs beyond rectangularity | Preserve shared parameter/dependence; distinguish computational relaxation from real system |
| Feasible projected set but no executable actions | Feedback refinement, adjustable robustness | Require common nonanticipative lifting and recourse |
| Observed decisions confounded by hidden information | Inverse optimization and off-policy evaluation | Bound rather than automatically identify incentives, constraints and effects |
| Value accuracy masks marginal-response error | Variational analysis, economic duality and derivative-oriented reduction | Separate value/response targets and verify regularity |
| Counterfactual queries outside evidence | Partial identification, causal abstraction and extrapolation | Explicit intervention semantics, identification and joint effect bounds |
| Acquisition reduces irrelevant uncertainty | Goal-oriented/discrimination experiment design | Target query disagreement and feasible decisions, account for adaptive timing |
| Post-selection guarantees invalid | Sequential inference, multiple testing, calibration | Control adaptive use, state coverage event and availability |
| Complexity only measured by dimension | Information-based complexity and MDL | Account for evidence, construction, execution, verification and repeated queries |

## 8. Recommended reading sequence and unresolved work

1. Read van Waarde et al. (2020, 2023), Cao et al., Van den Hof et al., Milanese & Vicino and Safonov & Tsao together: construct the first tractable evidence-supported system family with known and unknown mechanisms.
2. Read Masten & Poirier, Andrews & Kwon, Brynjarsdóttir & O'Hagan, Cerreia-Vioglio et al. and the NRC chapter: define structural relaxation, falsification, discrepancy and coverage.
3. Read Pflug & Pichler, Subramanian et al., Reissig et al. and adjustable robust optimization: formalize nonanticipative lifting and dynamic uncertainty.
4. Read Royset, Schwaeppe et al., Christensen & Connault, Xia & Bareinboim and the 2026 structural-counterfactual papers: formulate objective, sensitivity and intervention criteria.
5. Read Huan et al., Vayanos et al., Zhang et al., Bibaut & Kallus and confidence-sequence literature: design the acquisition and independent statistical assessment procedures.

The most defensible contribution is a tractable characterization of a **query-relative information–representation–certification frontier** for an explicitly defined physical–economic system class, with common implementability, structural sensitivity and independent certificates. This is a research target, not a claim that the framework is novel. Remaining priorities include full-text proof review, backward/forward citation tracing within a narrowed application, and independent empirical validation. See [gap-closure theory](gap-closure-theory.md) for definitions and deductions.

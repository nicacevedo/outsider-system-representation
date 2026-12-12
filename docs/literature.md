# Annotated literature and intellectual foundations

[Back to overview](overview.md) · [Formal framework](framework.md) · [Methodology](methodology.md)

**Scope:** selective interdisciplinary narrative bibliography, updated December 11, 2026. Prioritized by conceptual fit, not citation count or recency. Some sources were assessed from abstracts and publisher records rather than full proofs. The annotations describe relevance and limits, not a systematic review or a proof of novelty. Books are identified by author/title/year; links point to publications or publisher records where available.

## 1. Closest direct predecessors — start here

| Reference | Contribution and boundary |
| --- | --- |
| Nickerson & Boyd (1980), [The Use and Value of Models in Decision Analysis](https://doi.org/10.1287/opre.28.1.139) | Value of a model in terms of the decisions it supports. |
| Besbes, Phillips & Zeevi (2009 online; 2010 issue), [Testing the Validity of a Demand Model: An Operations Perspective](https://doi.org/10.1287/msom.1090.0264) | Operational rather than solely statistical adequacy. Application-specific decision criteria. |
| den Boer & Sierag (2021), [Decision-based model selection](https://doi.org/10.1016/j.ejor.2020.08.025) | Direct precursor: trade-offs among modeling, estimation and optimization errors. Does not by itself give arbitrary counterfactual or physical-structure guarantees. |
| Bankes (1993), [Exploratory Modeling for Policy Analysis](https://doi.org/10.1287/opre.41.3.435) | Explore plausible models rather than consolidate a unique preferred model. Ensemble agreement remains conditional. |
| Cerreia-Vioglio et al. (2025 online; 2026 issue), [Making Decisions Under Model Misspecification](https://doi.org/10.1093/restud/rdaf046) | Formalizes decision-making with structured models recognized as approximations. Addresses uncertainty beyond choosing a preferred model. |
| Peherstorfer, Willcox & Gunzburger (2018), [Survey of Multifidelity Methods in Uncertainty Propagation, Inference, and Optimization](https://doi.org/10.1137/16M1082469) | Central engineering methodology for heterogeneous fidelity and cost. High-fidelity targets often need separate real-world validation. |
| Beraja (2023), [A Semistructural Methodology for Policy Counterfactuals](https://doi.org/10.1086/720982) | Counterfactual equivalence without unique structural identification, for a specified economic model class and policy changes. |
| Christensen & Connault (2023), [Counterfactual Sensitivity and Robustness](https://doi.org/10.3982/ECTA17232) | Counterfactual bounds under changes in latent distributions, holding specified structure fixed. |
| Beckers, Eberhardt & Halpern (2020 proceedings), [Approximate Causal Abstractions](https://proceedings.mlr.press/v115/beckers20a.html) | Approximate causal consistency between levels of granularity; not a guarantee of underlying model truth. |
| Willems (2000), [Modelling Dynamical Systems Using Manifest and Latent Variables](https://doi.org/10.1016/S0378-4754(00)00209-3) | Behavior-first descriptions, interconnected modules and latent-variable elimination. |

## 2. Epistemic limits, information sufficiency and optimal recovery

| Reference | Relevance |
| --- | --- |
| Knight (1921), *Risk, Uncertainty and Profit* | Distinction between measurable risk and deeper uncertainty. |
| Wald (1950), *Statistical Decision Functions* | Decision rules and risk under incomplete information. |
| Blackwell (1953), [Equivalent Comparisons of Experiments](https://doi.org/10.1214/aoms/1177729032) | Decision-theoretic ordering of information structures. |
| Savage (1954), *The Foundations of Statistics* | Subjective probability and decision theory. |
| Simon (1955), *A Behavioral Model of Rational Choice* | Bounded rationality and satisficing. |
| Howard (1966), *Information Value Theory* | Value of information measured through decisions. |
| Traub & Woźniakowski (1980), *A General Theory of Optimal Algorithms*; Traub, Wasilkowski & Woźniakowski (1988), *Information-Based Complexity* | Partial, noisy and costly information; radius of information and complexity lower bounds. See the [1987 Nature overview](https://doi.org/10.1038/328029a0), distinct from the 1988 book. |
| Gilboa & Schmeidler (1989), *Maxmin Expected Utility with Non-Unique Prior* | Multiple plausible probability models. |
| Torgersen (1991), *Comparison of Statistical Experiments* | Approximate sufficiency, deficiency and comparison of risks (Le Cam theory). |
| Manski (2003), *Partial Identification of Probability Distributions*; [Identification and Statistical Decision Theory](https://doi.org/10.1017/S0266466624000197) (2024 online) | Decisions without point identification; evidence may not resolve consequences even with unlimited observations. |
| Sims (2003), *Implications of Rational Inattention* | Cost of information processing. |

**Synthesis:** query-induced equivalence and information-radius bounds are foundational. Classical sufficiency usually assumes a specified experiment or model class; extending the question family does not create information absent from evidence.

## 3. Structural uncertainty and model credibility

| Reference | Relevance |
| --- | --- |
| Box (1976), [Science and Statistics](https://doi.org/10.1080/01621459.1976.10480949) | Parsimony and usefulness of imperfect models. |
| White (1982), *Maximum Likelihood Estimation of Misspecified Models* | Estimation when the assumed model is incorrect. |
| Smith & Doyle (1992), *Model Validation: A Connection Between Robust Control and Identification* | Testing whether an uncertain model family is compatible with measured behavior. |
| Oreskes, Shrader-Frechette & Belitz (1994), [Verification, Validation, and Confirmation of Numerical Models in the Earth Sciences](https://doi.org/10.1126/science.263.5147.641) | Limits of conclusively validating open-system models. |
| Barlas (1996), *Formal Aspects of Model Validity and Validation in System Dynamics* | Structural and behavior-oriented validity tests. |
| Kennedy & O'Hagan (2001), [Bayesian Calibration of Computer Models](https://doi.org/10.1111/1467-9868.00294) | Calibration, uncertainty and model discrepancy. |
| Brynjarsdóttir & O'Hagan (2014), [Learning about physical parameters: the importance of model discrepancy](https://doi.org/10.1088/0266-5611/30/11/114007) | Discrepancy can confound physical parameter inference. |
| Yao et al. (2018), [Using Stacking to Average Bayesian Predictive Distributions](https://doi.org/10.1214/17-BA1091) | Combining predictions in M-open settings; predictive stacking is not decision or causal certification. |
| Oberkampf & Roy (2010), *Verification and Validation in Scientific Computing* | Verification, validation and numerical uncertainty. |
| National Research Council (2012), [Assessing the Reliability of Complex Models](https://www.nationalacademies.org/read/13395) | Comprehensive model credibility and UQ foundations. |
| [NASA-STD-7009](https://standards.nasa.gov/standard/NASA/NASA-STD-7009) and ASME V&V 40-2018 | Intended-use and risk-informed credibility assessment; not automatic mathematical certificates. |
| Marchau, Walker, Bloemen & Popper (eds., 2019), [Decision Making under Deep Uncertainty](https://doi.org/10.1007/978-3-030-05252-2) | Open-access survey of robust decision making, adaptive pathways and info-gap approaches. |

## 4. Economic structure, marginal signals and counterfactuals

| Reference | Relevance |
| --- | --- |
| Haavelmo (1944), *The Probability Approach in Econometrics* | Structural probabilistic relationships and hypothetical interventions. |
| Samuelson (1947), *Foundations of Economic Analysis* | Comparative statics and economic optimization. |
| Koopmans (ed., 1951), *Activity Analysis of Production and Allocation* | Physical activity sets, production and dual values. |
| Marschak (1953), *Economic Measurements for Policy and Prediction*; Heckman (2010), [Building Bridges Between Structural and Program Evaluation Approaches to Evaluating Policy](https://pmc.ncbi.nlm.nih.gov/articles/PMC3130312/) | Marschak's Maxim: identify the structural information necessary for the policy question, not every parameter. |
| Shephard (1953), *Cost and Production Functions*; (1970), *Theory of Cost and Production Functions* | Cost–technology duality under appropriate regularity. |
| Gorman (1953), *Community Preference Fields* | Conditions for exact economic aggregation. |
| Lucas (1976), [Econometric Policy Evaluation: A Critique](https://doi.org/10.1016/S0167-2231(76)80003-6) | Policy changes can invalidate historically estimated reduced forms. |
| Fuss & McFadden (eds., 1978), [Production Economics: A Dual Approach to Theory and Applications](https://eml.berkeley.edu/~mcfadden/prodecon1.html) | Production, cost and profit functions, substitution and economic restrictions. |
| Topkis (1978), *Minimizing a Submodular Function on a Lattice*; Milgrom & Shannon (1994), [Monotone Comparative Statics](https://doi.org/10.2307/2951479) | Structural conditions for directional responses. |
| Varian (1982), *The Nonparametric Approach to Demand Analysis*; (1984), *The Nonparametric Approach to Production Analysis* | Economic restrictions and revealed behavior without a fixed functional form. |
| Chambers (1988), *Applied Production Analysis: A Dual Approach* | Applied economic duality and elasticities. |
| Milgrom & Segal (2002), [Envelope Theorems for Arbitrary Choice Sets](https://doi.org/10.1111/1468-0262.00296) | Conditions for interpreting value-function derivatives. |
| O'Neill et al. (2005), *Efficient Market-Clearing Prices in Markets with Nonconvexities* | Distinguishes marginal values from prices in nonconvex markets. |
| Barnichon & Mesters (2023), [A Sufficient Statistics Approach for Macro Policy](https://doi.org/10.1257/aer.20220581) | Forecasts and impulse responses sufficient for policy evaluation under specified assumptions. |

Economic duality and comparative statics connect feasible opportunities, values and responses. They require regularity and institutional assumptions. Convex duality cannot recover all nonconvex feasibility information, and a multiplier is not automatically a market price.

## 5. Optimization stability, opportunity sets and robust certification

| Reference | Relevance |
| --- | --- |
| Rockafellar (1970), *Convex Analysis*; Schneider (2014, 2nd ed.), *Convex Bodies: The Brunn–Minkowski Theory* | Convex conjugacy, support functions and Hausdorff distance. |
| Robinson (1980), [Strongly Regular Generalized Equations](https://doi.org/10.1287/moor.5.1.43) | Stability of solution mappings. |
| Fiacco (1983), *Introduction to Sensitivity and Stability Analysis in Nonlinear Programming* | Optimization sensitivity. |
| Müller (1997), *Integral Probability Metrics and Their Generating Classes of Functions* | Distribution discrepancy relative to a class of queries or objectives. |
| Rockafellar & Wets (1998), *Variational Analysis* | Set and function convergence, generalized derivatives and stability. |
| Mak, Morton & Wood (1999), *Monte Carlo Bounding Techniques for Determining Solution Quality in Stochastic Programs* | Statistical optimality-gap bounds under sampling assumptions. |
| Bonnans & Shapiro (2000), *Perturbation Analysis of Optimization Problems* | Parametric sensitivity of values and solutions. |
| Papadimitriou & Yannakakis (2000), *On the Approximability of Trade-offs and Optimal Access of Web Sources* | Approximation of entire Pareto curves. |
| Bertsimas & Sim (2004), [The Price of Robustness](https://doi.org/10.1287/opre.1030.0065) | Cost–robustness trade-offs. |
| Smith & Winkler (2006), [The Optimizer's Curse](https://doi.org/10.1287/mnsc.1050.0451) | Selection-induced optimism in uncertain estimates. |
| Campi & Garatti (2008), [The Exact Feasibility of Randomized Solutions of Uncertain Convex Programs](https://doi.org/10.1137/07069821X) | Finite-sample feasibility under scenario assumptions. |
| Ben-Tal, El Ghaoui & Nemirovski (2009), *Robust Optimization* | Robust feasible and optimal decisions. |
| Mohajerin Esfahani & Kuhn (2018), [Data-Driven Distributionally Robust Optimization Using the Wasserstein Metric](https://doi.org/10.1007/s10107-017-1172-1) | Tractable reformulations and performance guarantees under assumptions. |
| Blanchet & Murthy (2019), [Quantifying Distributional Model Risk via Optimal Transport](https://doi.org/10.1287/moor.2018.0936) | Robust evaluation of probabilistic model risk. |
| Royset (2020), [Stability and Error Analysis for Optimization and Generalized Equations](https://doi.org/10.1137/19M1251424) | Quantitative approximation and stability, beyond smooth convex settings. |
| Long, Sim & Zhou (2023), [Robust Satisficing](https://ideas.repec.org/a/inm/oropre/v71y2023i1p61-82.html) | Acceptable performance targets and fragility. |
| Kuhn, Shafiee & Wiesemann (2025), [Distributionally Robust Optimization](https://doi.org/10.1017/S0962492924000084) | Broad modern mathematical survey. |

## 6. Physical abstraction, dynamical systems and multifidelity management

| Reference | Relevance |
| --- | --- |
| Kalman (1960), *On the General Theory of Control Systems* | Observability, controllability and minimal realizations. |
| Willems (1972), *Dissipative Dynamical Systems* | Physical structure and dissipation. |
| Gevers & Ljung (1986), *Optimal Experiment Designs with Respect to the Intended Model Application* | Application-oriented identification. |
| Polderman & Willems (1998), *Introduction to Mathematical Systems Theory: A Behavioral Approach* | Admissible trajectories and interconnection. |
| Alexandrov et al. (1998), *A Trust Region Framework for Managing the Use of Approximation Models in Optimization* | Adaptive model management. |
| Ljung (1999), *System Identification: Theory for the User*, 2nd ed. | Inference of dynamics from observations. |
| Gevers (2005), *Identification for Control: From the Early Achievements to the Revival of Experiment Design*; Hjalmarsson (2005), *From Experiment Design to Closed-Loop Control* | Identification judged by downstream control. |
| Bombois et al. (2006), *Least Costly Identification Experiment for Control* | Minimum information cost for required control performance. |
| Girard & Pappas (2007), *Approximation Metrics for Discrete and Continuous Systems* | Approximate behavioral equivalence and compositionality. |
| Raue et al. (2009), [Structural and Practical Identifiability Analysis of Partially Observed Dynamical Models by Exploiting the Profile Likelihood](https://pubmed.ncbi.nlm.nih.gov/19505944/) | Identifiability, experiments and reduction. |
| Duindam et al. (eds., 2009), *Modeling and Control of Complex Physical Systems: The Port-Hamiltonian Approach* | Modular physical interconnection, conservation and dissipation. |
| Allaire & Willcox (2014), *A Mathematical and Computational Framework for Multifidelity Design and Analysis with Computer Models* | Combining models and directing fidelity improvements. |
| Benner, Gugercin & Willcox (2015), [A Survey of Projection-Based Model Reduction Methods for Parametric Dynamical Systems](https://doi.org/10.1137/130932715) | Reduction across varying parameters. |
| Peherstorfer & Willcox (2016), *Data-driven operator inference for nonintrusive projection-based model reduction* | Learned reduced operators. |
| Qian et al. (2017), [A Certified Trust Region Reduced Basis Approach to PDE-Constrained Optimization](https://doi.org/10.1137/16M1081981) | Certified model-relative optimization accuracy. |
| Kandasamy et al. (2017), [Multi-Fidelity Bayesian Optimisation with Continuous Approximations](https://proceedings.mlr.press/v70/kandasamy17a.html) | Continuous fidelity selection for expensive optimization. |
| Poloczek, Wang & Frazier (2017), *Multi-Information Source Optimization* | Biased/noisy information sources and acquisition cost. |
| Attia, Alexanderian & Saibaba (2018), *Goal-Oriented Optimal Design of Experiments for Large-Scale Bayesian Linear Inverse Problems* | Acquisition targeted at downstream quantities of interest. |
| Coulson, Lygeros & Dörfler (2019), *Data-Enabled Predictive Control: In the Shallows of the DeePC* | Trajectory-based control under structural and excitation assumptions. |

## 7. Causal validity, transport and abstraction

| Reference | Relevance |
| --- | --- |
| Rubin (1974), *Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies* | Potential outcomes. |
| Balke & Pearl (1997), *Bounds on Treatment Effects from Studies with Imperfect Compliance* | Partial identification of effects. |
| Pearl (2000; 2009 second ed.), *Causality* | Structural causal mechanisms, interventions and counterfactuals. |
| Bareinboim & Pearl (2013), [Meta-Transportability of Causal Effects](https://proceedings.mlr.press/v31/bareinboim13a.html) | Integration of evidence across environments. |
| Peters, Bühlmann & Meinshausen (2016), [Causal Inference by Using Invariant Prediction](https://doi.org/10.1111/rssb.12167) | Invariance across environments. |
| Rubenstein et al. (2017), [Causal Consistency of Structural Equation Models](https://proceedings.mlr.press/r15/rubenstein-17a.html) | Exact transformations across abstraction levels. |
| Peters, Janzing & Schölkopf (2017), *Elements of Causal Inference* | Structural mechanisms and invariance. |
| Kallus & Zhou (2018), *Confounding-Robust Policy Improvement* | Conditional policy improvement under sensitivity assumptions. |
| Beckers & Halpern (2019), *Abstracting Causal Models* | Causal abstraction definitions. |
| Hernán & Robins (2020), [Causal Inference: What If](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/) | Free practical reference on causal identification. |
| Correa, Lee & Bareinboim (2022), [Counterfactual Transportability: A Formal Approach](https://proceedings.mlr.press/v162/correa22a.html) | Counterfactual transport. |
| Zennaro, Turrini & Damoulas (2023), [Quantifying Consistency and Information Loss for Causal Abstraction Learning](https://doi.org/10.24963/ijcai.2023/638) | Abstraction error and information loss. |

## 8. Decision-oriented learning and generalization across objectives

| Reference | Relevance |
| --- | --- |
| Dayan (1993), *Improving Generalization for Temporal Difference Learning: The Successor Representation* | Separate predictions of occupancy from reward. |
| Brill (1979), *The Use of Optimization Models in Public-Sector Planning*; DeCarolis (2011), *Using Modeling to Generate Alternatives to Expand Our Thinking on Energy Futures* | Explore diverse near-optimal decisions rather than one brittle optimum. |
| Donti, Amos & Kolter (2017), [Task-based End-to-end Model Learning in Stochastic Optimization](https://arxiv.org/abs/1703.04529) | Downstream optimization loss as a training target. |
| Barreto et al. (2017), *Successor Features for Transfer in Reinforcement Learning* | Reuse behavior information across reward functions. |
| Bertsimas & Kallus (2020), [From Predictive to Prescriptive Analytics](https://doi.org/10.1287/mnsc.2018.3253) | Data-driven prescriptions. |
| Grimm et al. (2020), *The Value Equivalence Principle for Model-Based Reinforcement Learning* | Models need preserve relevant value updates, not all dynamics. |
| Jin et al. (2020), [Reward-Free Exploration for Reinforcement Learning](https://proceedings.mlr.press/v119/jin20d.html) | Information acquisition before reward specification, under MDP assumptions. |
| Elmachtoub & Grigas (2022), [Smart Predict, then Optimize](https://doi.org/10.1287/mnsc.2020.3922) | Decision regret as a learning loss. |
| Mandi et al. (2024), [Decision-Focused Learning: Foundations, State of the Art, Benchmark and Future Opportunities](https://doi.org/10.1613/JAIR.1.15320) | Review of decision-focused methods. |

These methods are useful implementation components. Most have specified downstream labels, reward families, constraints or environments; they do not independently solve structural uncertainty or establish counterfactual validity.

## 9. Selected recent research (2025–2026)

The following closely matched records were rechecked against publisher or proceedings pages during repository preparation.

| Reference | Relevance and limitation |
| --- | --- |
| Elmachtoub, Lam, Lan & Zhang (2025), [Dissecting the Impact of Model Misspecification in Data-Driven Optimization](https://proceedings.mlr.press/v258/elmachtoub25a.html) | Compare integrated estimation/optimization with estimate-then-optimize under misspecification; advantages depend on assumptions. |
| Elmachtoub, Kroer, Lam & Zhang (2025), [The Bias-Variance Tradeoff in Data-Driven Optimization: A Local Misspecification Perspective](https://proceedings.nips.cc/paper_files/paper/2025/hash/679af5aecb2524a3a3a039be12c13fae-Abstract-Conference.html) | Refines comparisons in nearly specified settings. |
| Yeh et al. (2025), [End-to-End Conformal Calibration for Optimization Under Uncertainty](https://arxiv.org/abs/2409.20534) (TMLR; linked preprint) | Decision-oriented calibration of robust uncertainty sets; depends on calibration and deployment assumptions. |
| Ren, Mohajerin Esfahani & Georghiou (2025), [Inverse Optimization via Learning Feasible Regions](https://proceedings.mlr.press/v267/ren25d.html) | Learn constraints and feasible regions from input–decision observations; does not eliminate inverse identification ambiguities. |
| Xia & Bareinboim (2025), [Causal Abstraction Inference under Lossy Representations](https://proceedings.mlr.press/v267/xia25a.html) | Translate causal questions despite abstraction loss; retained intervention semantics matter. |
| Felekis, Damoulas & Giampouras (2026), [Distributionally Robust Causal Abstractions](https://proceedings.mlr.press/v306/felekis26a.html) | Interventional consistency under distributional ambiguity in the specified abstraction setting. |
| Nartallo-Kaluarachchi et al. (2026), [Interpretable attribution of decision-relevant uncertainty in AI](https://www.nature.com/articles/s42256-026-01340-7) | Identifies uncertainty modes that matter for decisions, rather than ranking uncertainty exclusively by variance. [Reproducibility materials](https://zenodo.org/records/22904515). |

## 10. Research positioning

Seven complementary foundations should guide the project: partial identification and statistical decision theory; information-based complexity and optimal recovery; behavioral and structure-preserving systems modeling; economic duality and optimization stability; causal abstraction and counterfactual analysis; robust decision-based model selection; and multifidelity model management.

Established results do not imply that the combined master problem is new or tractable. A publishable contribution would need a precise restriction of the general setting and a new characterization, computable certificate, algorithm or well-controlled empirical result. Especially promising are query-family error bounds, robust lifting, compositional propagation of subsystem errors, and information acquisition targeted to unresolved economic or physical conclusions. Forward/backward citation analysis in the chosen application remains necessary before claiming novelty.

## 11. Targeted second-pass literature: information, implementability and structural fidelity

Added December 11, 2026, following a targeted search of publisher, institutional and preprint records. The following sources are especially relevant to the refinements in [refined foundations](refined-foundations.md) and [research agenda](research-agenda.md). Publication years refer to journal issue years where known, not crawl dates. These are relevance assessments, not exhaustive full-text audits.

| Reference | Why it matters | Boundary / research implication |
| --- | --- | --- |
| Livstone, Dahleh & Farrell (1994), *A Framework for Robust Control Based Model Invalidation*, American Control Conference | Uses performance-oriented plant experiments to challenge a model set. [Author-hosted paper](https://www.mit.edu/~dahleh/pubs/livstone01.pdf) | The experiments and performance objective are specified; extend to heterogeneous query families. |
| Claeskens & Hjort (2003), [The Focused Information Criterion](https://doi.org/10.1198/016214503000000819); (2008), *Model Selection and Model Averaging* | A model adequate for one estimand may be inadequate for another; risk under local misspecification informs selection. | Local statistical model-selection setting, not an arbitrary physical/economic uncertainty set. Useful baseline for query-dependent fidelity. |
| Bui-Thanh, Willcox, Ghattas & van Bloemen Waanders (2007), [Goal-oriented, model-constrained optimization for reduction of large-scale systems](https://doi.org/10.1016/j.jcp.2006.10.026) | Optimizes the projection basis for relevant outputs over dynamic and parameter variations while respecting governing equations. | Known governing-model setting. Extend to multiple objective and response families plus uncertainty about the equations themselves. |
| Rougier & Goldstein (2014), [Climate Simulators and Climate Projections](https://doi.org/10.1146/annurev-statistics-022513-115652) | Statistical treatment of tuning, simulator discrepancies, model criticism and history matching. | A best simulator input need not correspond to the true physical parameter. Evidence against a simulator must not be dismissed as noise. |
| Williamson et al., [Identifying and removing structural biases in climate models with history matching](https://nora.nerc.ac.uk/id/eprint/509284/) | Uses history matching to investigate whether changing model parameters can correct systematic structural biases. | Relevance: distinguish parameter calibration from structural repair. History matching requires justified discrepancy and observation bounds; it does not prove coverage of every missing mechanism. |
| Reissig, Weber & Rungger (2017), [Feedback Refinement Relations for the Synthesis of Symbolic Controllers](https://doi.org/10.1109/TAC.2016.2593947) | Conditions for transferring abstract controllers to concrete plants through implementable feedback interfaces. | Very close to robust lifting; guarantees depend on the specified plant/abstraction relation, observation and transition assumptions. |
| Rungger & Zamani (2018), [Compositional Construction of Approximate Abstractions of Interconnected Control Systems](https://arxiv.org/abs/1507.05014) (linked preprint) | Simulation functions and small-gain conditions propagate subsystem approximation bounds. | Strong precedent for compositional fidelity; extend from behavior/controller refinement to economic response and structural uncertainty where possible. |
| van Waarde, Eising, Trentelman & Camlibel (2020), [Data Informativity: A New Perspective on Data-Driven Analysis and Control](https://doi.org/10.1109/TAC.2020.2966717) | **Direct conceptual predecessor:** all systems unfalsified by data must share a property or admit one common controller for a specified task. | Most developed results concern particular control-system classes. Our generalization must add typed economic/physical/counterfactual queries and explicit representation costs, not simply rename informativity. |
| van Waarde, Eising, Camlibel & Trentelman (2023), [The Informativity Approach: To Data-Driven Analysis and Control](https://doi.org/10.1109/MCS.2023.3310305) | Tutorial with noisy/noiseless examples, robust analysis, control and quadratic matrix inequalities. | Priority reading for constructing tractable evidence sets and common-policy certificates. |
| Vayanos, Georghiou & Yu (online 2025; issue 2026), [Robust Optimization with Decision-Dependent Information Discovery](https://doi.org/10.1287/mnsc.2021.00160) | Jointly determines which uncertain quantities to observe and which subsequent decisions to take. | Particularly relevant to acquisition as a decision. Revelation of uncertain quantities is not automatically identification of unknown structural mechanisms. |
| Ghirri, Marinacci, Berger & Tavoni (2026), [Decision-making under model misspecification: an application to climate policy](https://doi.org/10.1007/s10203-026-00579-4) | Application separating risk, model ambiguity and model misspecification in climate-policy trade-offs. | Relevant example of acknowledging uncertainty beyond a set of preferred models. It does not establish universal physical fidelity. |

### Updated reading priority

Read van Waarde et al. (2020, 2023) alongside Manski and optimal recovery before designing the uncertainty model; Reissig et al. (2017) before claiming implementable abstraction; Bui-Thanh et al. (2007) and Rungger & Zamani (2018) before claiming novel fidelity allocation or reduction; Claeskens & Hjort (2003) alongside den Boer & Sierag (2021) before proposing task-dependent model selection; and Vayanos et al. (2025/2026) before claiming novelty in joint acquisition and decision-making.

The important distinction exposed by this literature is between the information sufficient for a target task, the ability of a constrained representation to retain that information, and the ability of an executable algorithm to use it. Existing results substantially overlap this proposed framework. A defensible contribution requires a precise new characterization or guarantee for a specified system/query class rather than broader terminology.

### Further targeted search directions

- Le Cam two-point minimax lower bounds and experiment comparison: finite-sample limitations even without exact observational equivalence.
- Goal-oriented adaptive reduction and derivative-aware surrogates: certified response fidelity and parameter-domain coverage.
- Alternating simulation, feedback refinement and output-feedback abstractions: common executable implementations under partial observations.
- Robust model invalidation, history matching and discrepancy extrapolation: evidence-supported structural alternatives.
- Multistage decision-dependent information discovery: the complexity and value of adaptive acquisition.

These are targeted follow-up topics, not claims that the corresponding literatures are exhausted.

## Third-stage extension

See [gap-driven literature review](gap-driven-literature.md) and [gap-closure theory](gap-closure-theory.md) for a focused expansion on structural misspecification, falsification and breakdown frontiers, dynamic information preservation, common implementability, adaptive evidence acquisition and computable certification.

## December 12 targeted audit

See [research audit](research-audit.md) for rechecked records and a direct novelty correction. Javdani, Chen, Karbasi, Krause, Bagnell & Srinivasa (2014), [Near Optimal Bayesian Active Learning for Decision Making](https://proceedings.mlr.press/v33/javdani14.html), already formulate overlapping decision regions and hyperedge cutting; this is a direct antecedent to our finite conflict-based evidence design. Hoffman (1952), parametric LP and polyhedral projection are core antecedents for the behavioral quotient and uncertain-matrix repair results in [constructive theory IV](behavior-and-certificates.md). The audit is targeted, not a complete re-verification of every citation in the historical bibliography.

## Consolidation: relational refinement and dynamic scientific capability

[Research synthesis](research-synthesis.md) connects the finite relation-key result to lossless projection/join, [counterexample-guided abstraction refinement (Clarke et al., 2000)](https://doi.org/10.1007/10722167_15) and [completeness of abstract interpretations (Giacobazzi et al., 2000)](https://www.research.unipd.it/handle/11577/1365861). These are close foundations, not new concepts introduced here. A targeted December 12 recheck confirmed publisher/proceedings metadata for Vayanos et al., Bonhomme & Weidner, Felekis et al., Nartallo-Kaluarachchi et al., and Ghirri et al.; see the synthesis. This does not verify every historical bibliography annotation or establish publication priority.

## Focused follow-up: task-directed construction and network experiments

[Refinement literature](refinement-literature.md) records verified bibliographic links and close antecedents in implicit hitting-set algorithms, CEGAR, scenario reduction and approximation, robust knapsack, relational joins, structured elimination, data informativity, goal-oriented experiments and model invalidation. It also identifies the December 2026 exact regret-uncertainty transformation preprint as a particularly close comparator. The new Propositions 23–25 specialize established principles to declared joint scientific contracts; neither the general algorithms nor publication priority are claimed as new. The note is a targeted abstract/record-level review, not a comprehensive recheck of every older bibliography entry.

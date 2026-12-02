# Author Signature Strengths & Calibration Examples (Prof. WaiChing Sun)

This reference is calibrated directly against four authentic manuscripts and grant summaries authored by Prof. WaiChing Sun:
1. **Theoretical / SciML Paper (`main.tex`)**: Phan, Du, Clayton, and Sun, *"Projected neural additive models are universal approximators"*.
2. **Computational Mechanics & DRL Revision (`diffmain.tex`)**: Wang and Sun, *"A non-cooperative meta-modeling game for automated third-party calibrating, validating, and falsifying constitutive laws"* (including real revision diffs).
3. **NSF CAREER Project Summary**: *"Deep-reinforcement-learning-enhanced computational failure mechanics across multiple scales"*.
4. **Poromechanics / Frost Weathering Project Summary**: *"Phase field modeling of ice-segregation induced fracture and thawing plasticity in frozen porous rock with unfrozen water"*.

When drafting or editing, **preserve all five authentic strengths below** while eliminating bloated multi-clause syntax and LLM structural tics.

---

## 1. Five Authentic Strengths to Preserve

1. **Conceptual Reframing & Bold Structural Abstractions**:
   Prof. Sun repeatedly steps back from implementation details to recast an engineering problem as a clean mathematical structure:
   - Constitutive modeling idealized as a *directed multi-graph* (information-flow network) navigated by finite modeling actions in a meta-modeling game (NSF CAREER).
   - Third-party constitutive validation recast as a *non-cooperative Nash equilibrium game* between protagonist and adversary experimentalist AI agents (`diffmain.tex`), introduced by direct rhetorical questions (`\subsection{Why adversarial game?}`).
   - *Rule*: Never flatten a bold conceptual analogy or reframing question into generic passive prose.

2. **Physical-Threshold & Mechanism-First Framing Before Formalism**:
   In physical summaries, open with the governing competing mechanisms before naming PDEs or numerical methods:
   - *Frozen Rock Summary*: Explains **when** frost cracks propagate—only when temperature is *not too cold* to cut off thin-film unfrozen water supply, *yet cold enough* to build crystallization pressure inside micro-cracks—before introducing the meso-scale THMC phase-field model.
   - *Rule*: Lead with competing physical scales, driving forces, or thresholds in plain mechanics language before naming neural networks or phase-field discretizations.

3. **Intellectual Candor, High-Stakes Motivation & Community Blind-Spot Critique**:
   Prof. Sun explicitly frames why robustness matters and refuses to hide limitations:
   - Connects validation to *"high-risk and high-regret engineering applications"* (`diffmain.tex`).
   - Calls out literature blind spots candidly: research communities disproportionately publish limited success stories while neglecting failure regimes (`diffmain.tex`), and baseline code/formulas can contain implementation bugs (documented transparently in `main.tex` Table 5 notes).
   - Lists numbered limitations alongside concrete hyperparameters and experimental conditions (`diffmain.tex` Conclusion).
   - *Rule*: Never sanitize critical comparisons, negative/unresolved findings, or model assumptions into promotional hype.

4. **Progressive Mathematical Scaffolding (`Lemma` $\to$ `Example` $\to$ `Theorem` $\to$ `Remark`)**:
   In mathematical exposition (`main.tex`), Prof. Sun builds intuition step-by-step:
   - Proves the 2D monomial property concretely via a Vandermonde matrix (`Lemma 1`), immediately illustrates lower-rank cases (`Example 1`, connecting $\chi_1 \chi_2$ and $(\chi_1 + \chi_2)^2$ to dimensionality reduction), lifts to arbitrary dimensions by induction (`Theorem 1`), proves Stone–Weierstrass density (`Theorem 2`), and closes with a crisp practical justification of compact data domains.
   - *Rule*: Place motivating intention and concrete examples adjacent to formal theorems rather than burying the reader in unmotivated abstraction.

5. **Natural Human Burstiness (Empirical Cadence)**:
   Empirical analysis of `main.tex` and `diffmain.tex` shows a median sentence length of 22–23 words with wide natural variation (**SD = 13–18 words**, ranging from 5-word transitions like *"This completes the proof."* or *"So, Theorem 2 applies."* to 25-word mechanistic explanations).
   - *Rule*: Break 40–60 word multi-clause sentences into two crisp sentences, **while keeping short 6–12 word punchlines** so the prose never degrades into uniform 18-word LLM rhythm.

---

## 2. Four Calibrated Before $\to$ After Refinements

### Example A — Frozen Porous Rock Project Summary (Preserving Physical Thresholds)
- **Raw Draft (Strength: crisp physical threshold; Weakness: 58-word sentence + minor collocations `vulnerable for`, `Consequentially`)**:
  > *"Porous media such as rock, soil and concrete are vulnerable for fracture within a particular range of temperature... Taking advantage of a high-quality micro-CT images taken during the formation of ice lenses in a chalk specimen provided by our collaborators (see letter of collaboration), we will introduce a meso-scale model in which the anisotropic fracture developed orthogonal to the heat flux will be modeled by a phase field model such that the thermo-hydro-mechanical-chemical effect due to crystallization can be captured both within the fracture and inside the host matrix during the onset, propagation and coalescence of fractures. Consequentially, the proposed work is important for understanding the effect of climate on frost weathering..."*
- **Calibrated Revision (Retains physical thresholds & collaborator data; splits overloaded clauses; 17.4 words/sent mean, SD 6.1)**:
  > *"Porous media such as rock, soil, and concrete are vulnerable to fracture within a narrow temperature window. That window depends strongly on pore sizes and overburden pressure. Inside frozen rock, cracks propagate only when temperatures remain warm enough to sustain thin-film water transport, yet cold enough to generate crystallization pressure. While early analyses attributed frost damage solely to water-to-ice expansion, tomographic evidence shows that ice segregation and thermal shock drive crack growth. To capture these mechanisms, we will develop a meso-scale computational poromechanics model coupling the solid skeleton, pore air, and ice crystals. Informed by collaborators' micro-CT observations of ice lenses in chalk, a phase-field formulation will resolve anisotropic fractures growing orthogonal to the heat flux. The model tracks thermo-hydro-mechanical-chemical crystallization effects inside both cracks and the surrounding host matrix. Validation against Army Research Laboratory experiments will establish its predictive range under realistic 3D thermal gradients and confining pressures. These capabilities directly advance climate-driven weathering predictions and freeze-resistant structural materials."*

### Example B — NSF CAREER Project Summary (Preserving Directed Multi-Graph & Game Analogy)
- **Raw Draft (Strength: bold multi-graph + AlphaGo Zero meta-modeling game + Harlem mentoring; Weakness: 48–56 word multi-clause sentences)**:
  > *"By conceptualizing a constitutive law (theoretical or data-driven) as a directed multi-graph, i.e. a flow network of information, we idealize the process of writing a constitutive law as a combination of action operated on the directed multi-graph. With a reward function defined as a function of accuracy, robustness, speed and consistency, we then invent a meta-modeling game whose goal is to maximize the rewards with the finite actions (e.g. shape of yield surface, hardening rules, damage, nonlocality, refinement criterion) against constraints (e.g. material-frame indifference, thermodynamic laws)."*
- **Calibrated Revision (Preserves exact conceptual leap + AlphaGo Zero + Harlem plan; crisp sentence splits, zero LLM tics)**:
  > *"We conceptualize any constitutive law—whether analytical or data-driven—as a directed multi-graph of information flow. Designing a constitutive model then becomes selecting a sequence of discrete actions on that graph, including yield surface shape, hardening rules, damage evolution, and nonlocality. A reward function scores candidate models on accuracy, robustness, speed, and consistency against material-frame indifference and thermodynamic constraints. Building on Deep Q-learning from AlphaGo Zero, the agent learns through self-play to discover hybrid mathematical-recurrent models. Validation is embedded directly inside the game reward. We couple these discovered models into hierarchical surrogates and concurrent multi-phase-field simulations targeting crack tips and shear bands. Integrated educational activities use machine learning as a concrete analog to teach modeling, calibration, and validation. Through a West Harlem summer boot camp and tiered mentoring, underrepresented high school students, teachers, and graduate researchers will work side by side at the human-technology frontier."*

### Example C — Journal Introduction & High-Stakes Critique (`diffmain.tex`)
- **Authentic Author Diff Pattern (`diffmain.tex`)**:
  In his own revisions, Prof. Sun tightened vague phrases into risk-aware mechanics prose (*"high-risk and high-regret engineering applications"*, replacing generic *"interpolation"* with *"extrapolation capability with unseen data"* and epistemic uncertainty).
- **Calibrated Refinement (Preserves candid critique of literature publication bias; fixes *"bare more risks"* and 40+ word sentences)**:
  > *"High-regret engineering applications demand constitutive models that remain accurate on unseen loading paths with minimal calibration data. Yet quantifying model reliability outside calibration regimes remains difficult. Overfitting allows neural surrogates to match calibration tests closely while failing catastrophically under extrapolation \citep{wang2016identifying, gupta2019open}. Third-party users therefore bear substantial risk when applying black-box models without knowing parameter sensitivities. Compounding this technical challenge, scientific incentives reward publishing successful benchmarks while rarely documenting failure regimes \citep{pack2014sandia, boyce2016second}."*

### Example D — Mathematical Proof Exposition (`main.tex` Section 3)
- **Strength to Preserve**: Clean transitions between formal proofs, physical/ML meaning, and explicit acknowledgment of non-uniqueness leading to optimization:
  > *"Even this two-dimensional case reveals non-uniqueness in the linear projection $\LinTrans$. In machine learning applications, we can exploit that freedom to optimize low-dimensional feature spaces. Example~\ref{ex:two_dim} illustrates when the projected dimension $\projDim$ drops below both $p + q + 1$ and the input dimension $\inputDim$."*

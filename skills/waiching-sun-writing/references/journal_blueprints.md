# Journal Manuscript Structural Blueprints

This reference codifies the section-by-section rhetorical architecture for Prof. WaiChing Sun's journal articles across:
- **Computational Mechanics & Solids Journals**: *Computer Methods in Applied Mechanics and Engineering (CMAME)*, *Journal of the Mechanics and Physics of Solids (JMPS)*, *International Journal for Numerical Methods in Engineering (IJNME)*, *Journal of Computational Physics (JCP)*.
- **Geomechanics & Poromechanics Journals**: *International Journal for Numerical and Analytical Methods in Geomechanics (IJNAMG)*, *Acta Geotechnica*, *Water Resources Research (WRR)*, *Computers and Geotechnics*.

---

## 1. Abstract Blueprint (The 4-Move High-Density Structure)

Target length: **160–240 words** in a single cohesive paragraph. Never use vague promises (*"Results will be discussed"*).

1. **Move 1 — Context & Fundamental Bottleneck (1–2 sentences)**:
   Identify the physical system (e.g., fluid-infiltrated porous media, history-dependent elastoplastic solids, architected metamaterials) and pinpoint why existing modeling paradigms fail (e.g., loss of thermodynamic admissibility, prohibitive cost of nested $\text{FE}^2$ homogenization, coordinate-system dependence).
2. **Move 2 — Proposed Theoretical/Computational Framework (2–3 sentences)**:
   State what is formulated (*"In this work, we introduce/formulate..."*). Specify the exact mathematical foundation (e.g., Lie-group representation, variational phase-field operator split, thermodynamics-informed neural network with Sobolev training, multi-agent reinforcement learning game).
3. **Move 3 — Theoretical Guarantees & Algorithmic Mechanism (1–2 sentences)**:
   State what properties are preserved *by construction* (e.g., material frame indifference, non-negative internal dissipation, inf-sup stability, mesh objectivity).
4. **Move 4 — Verification & Validation Payoff (1–2 sentences)**:
   Summarize the verification benchmarks and boundary-value problems solved, highlighting quantitative gains in accuracy, stability, or speedup.

---

## 2. Introduction Blueprint (The 5-Stage Funnel)

Target length: **6–10 paragraphs** (~1,000–1,600 words).

1. **Stage 1 — Physical Motivation & Engineering Significance (Paragraphs 1–2)**:
   Open with the physical phenomenon and engineering/geophysical applications (e.g., fault reactivation, subsurface $\text{CO}_2$ sequestration, hydraulic fracturing, impact-resistant metamaterials). Explain why multiphysics or multiscale coupling governs the macroscopic response.
2. **Stage 2 — Critical Taxonomy of Existing Approaches (Paragraphs 3–5)**:
   Group the literature into **conceptual schools of thought** rather than a chronological list:
   - *School A* (e.g., classical phenomenological constitutive models): fast and interpretable, but rely on predefined yield/potential surfaces and struggle with complex microstructural evolution.
   - *School B* (e.g., direct multiscale homogenization such as $\text{FE}\times\text{FE}$ or $\text{FE}\times\text{DEM}$): physically faithful, but computationally intractable for large-scale 3D boundary-value problems.
   - *School C* (e.g., black-box data-driven surrogates): fast at inference, but often violate frame indifference, thermodynamic constraints, or lose ellipticity inside nonlinear PDE solvers.
3. **Stage 3 — The Exact Knowledge Gap (Paragraph 6)**:
   Synthesize the tension between Schools A, B, and C into a sharp technical statement of what is missing.
4. **Stage 4 — Proposed Approach & Core Contributions (Paragraphs 7–8)**:
   Begin with *"To overcome these limitations, we propose..."* or *"In this study, we introduce..."*. Clearly enumerate the 3–4 main contributions (either in a tight prose sequence or an itemized list when writing for *CMAME* / *IJNME*).
5. **Stage 5 — Roadmap & Notation Paragraph (Final 1–2 Paragraphs)**:
   - Organization roadmap: *"The remainder of this paper is organized as follows. Section 2 presents... Section 3 details... Section 4 provides verification and numerical examples... Finally, Section 5 summarizes the main conclusions."*
   - Standard tensor notation paragraph (see `math_and_mechanics_notation.md`).

---

## 3. Flexible, Narrative-Aligned Formulation & Methodology Architecture

Rather than forcing a rigid section count across every paper, design the section hierarchy so that the narrative is logically sound, easy for a CMAME reader to follow, and faithful to both the author's intent and the underlying software architecture:

- **Principle 1 — Clean Scale & Module Separation**:
  Organize the formulation sections so that global governing equations (continuum balance laws or multibody equations of motion), geometric/kinematic or data-to-model representations (e.g., $\mu$CT-to-chart pipelines, manifold parameterizations), and local constitutive/contact mechanics are presented in a logical, non-circular sequence without forward-reference tangles.
- **Principle 2 — Intentional Theorems, Propositions & Derivation Placement**:
  - Introduce `proposition`, `theorem`, `lemma`, or `corollary` environments **when necessary for understanding** a structural mathematical guarantee (e.g., linear/angular momentum conservation, thermodynamic consistency, frame indifference, Lipschitz bounds).
  - Follow the narrative pattern of landmark computational mechanics papers: **explain the physical and mathematical intention first, state the necessary theorem or governing relation, and then provide the proof or derivation where needed**.
  - **Main Text vs. Appendix Split**: Keep detailed derivations that are essential to understanding the core ideas and narrative in the **main text**. When multi-step proofs or secondary algebraic derivations are not key to following the core narrative, move them to an **Appendix** if they remain helpful for verification/completeness, or **remove them entirely** if they are unnecessary for the target CMAME audience.
- **Principle 3 — Mandatory Global–Local Schematic & Self-Contained Algorithm Block**:
  - Include at least one **visual global–local workflow schematic** (e.g., TikZ diagram) that clearly separates offline calibration/preprocessing from the online time-stepping or Newton-iteration loop.
  - Include at least one **self-contained `\begin{algorithm}` block** with explicit `Require:` (inputs), `Ensure:` (outputs), and step-by-step operations cross-referencing exact equation numbers (`Eq. (X)`).

---

## 4. Two-Tier Verification, Physics Applications & Honest-Claims Ledger

Whether organized as a single section or split into dedicated **Numerical Verification** and **Application to Physics / Mechanics** sections, enforce the following calibrated standards:

1. **Two-Tier V&V Requirement**:
   - **Tier 1 (Analytical / Method Verification)**: Include at least one benchmark against an analytical or closed-form solution (verifying conservation laws, patch tests, convergence rates, or scaling exponents).
   - **Tier 2 (Complex 3D Boundary-Value Application)**: Include at least one realistic 3D boundary-value problem demonstrating emergent physical behavior.
   - **Head-to-Head Baseline Ablations (Recommended)**: Where applicable, compare competing representations or solvers under identical geometry and boundary conditions to isolate the mechanism responsible for accuracy or stability gains.
2. **Strict Honest-Claims, Statistical Scatter & Boundary Diagnostics Ledger**:
   - Report **ensemble mean $\pm$ standard deviation** across random seeds whenever stochastic packings, microstructures, or initializations influence the response.
   - State **explicit protocol-validity rejection criteria** whenever any run in an ensemble is excluded (e.g., servo instability, wedging, solver divergence).
   - Provide **dedicated boundary-condition and modeling limitation diagnostics** (e.g., quantifying how rigid platens vs. a flexible membrane, finite REV size, or penalty compliance affect macroscopic observables), and state candidly when differences between methods fall within ensemble scatter.
3. **Full Performance & Amortization Ledger (Main Text or Appendix)**:
   - For frameworks with offline calibration or neural training, report: (i) offline calibration/training cost table, (ii) online per-step wall time plus a hardware-normalized throughput metric (e.g., Cundall number $C = N_T B / T_{\mathrm{wall}}$), (iii) kernel optimization speedup breakdown with quantitative parity error, and (iv) explicit break-even threshold.
   - **Reader-Burden Rule**: To avoid overburdening the main physics narrative, detailed training cost tables, kernel micro-benchmarks, and break-even algebra may be placed in an **Appendix** with a concise summary in the main text.
4. **Prose Rule for Interpreting Plots & Tables**:
   - Never write *"Figure 5 shows that the red line is close to the black dots."* Every figure and table must be discussed in a self-contained paragraph block ($\ge 120$ words) explaining what is plotted, the physical mechanism, and the quantitative takeaway.

---

## 5. Conclusion Blueprint

Target length: **2–4 paragraphs**.
1. **Paragraph 1 (Synthesis)**: Restate the core theoretical and computational framework developed and the fundamental mechanics/SciML bottleneck it resolves.
2. **Paragraph 2 (Key Quantitative Findings)**: Summarize the verified numerical and physical findings with exact metrics that match the Abstract and body sections identically.
3. **Paragraph 3 (Candid Limitations & Future Directions)**: Explicitly identify current modeling or boundary assumptions and state concrete extensions in progress.

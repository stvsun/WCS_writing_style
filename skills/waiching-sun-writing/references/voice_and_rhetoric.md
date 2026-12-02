# Voice, Cadence, and Rhetorical Signature (Prof. WaiChing Sun)

Grounded in **Strunk & White's *The Elements of Style***, **Booth, Colomb, Williams, Bizup & FitzGerald's *The Craft of Research* (4th Ed., Ch. 2, 10, 11, 16, and 17)**, and **Prof. WaiChing Sun's authentic manuscripts and grant summaries**, this guide codifies prose that is **intellectually bold, mathematically exact, candid about limitations, immediately readable, and free of LLM stylistic tells**.

---

## 1. Core Authorial Persona & Strengths to Preserve

When drafting or editing, protect Prof. Sun's signature intellectual strengths (see concrete examples in `references/author_signature_examples.md`):

1. **Conceptual Reframing Before Algebraic Detail**:
   Recast complex engineering tasks into sharp mathematical or game-theoretic abstractions (*"conceptualizing a constitutive law as a directed multi-graph"*, *"recasting third-party validation as a non-cooperative protagonist–adversary game"*), using direct framing questions where natural (`Why adversarial game?`).
2. **Physical-Threshold & Mechanism-First Openings**:
   Lead physical narratives with competing physical mechanisms and thresholds (e.g., thin-film unfrozen water supply vs. crystallization pressure in frozen rock) before naming neural architectures or discretization schemes.
3. **High-Stakes Rigor & Intellectual Candor**:
   Anchor validation in *"high-risk and high-regret engineering applications"*. Call out publication bias, code bugs, hyperparameter sensitivity, and regime breakdowns plainly rather than wrapping limitations in promotional language.
4. **Progressive Mathematical Scaffolding**:
   Pair formal proofs (`Lemma` / `Theorem`) with concrete illustrative examples (`Example`) and compact-domain remarks so readers grasp both mathematical structure and algorithmic implication.
5. **Omit Needless Words & Split Multi-Clause Sentences (*Elements of Style*, Rule 17)**:
   Preserve every physical distinction and mathematical caveat, but break 40–60 word multi-clause sentences into two linked sentences.

---

## 2. Clear, Concise Sentences with Natural Burstiness (*Craft of Research*, Ch. 17)

### Target Cadence & Burstiness
- **Target Mean Sentence Length**: **15–22 words**.
- **Hard Ceiling**: **28–30 words per sentence**. Split any sentence exceeding 30 words into two sentences.
- **Natural Human Burstiness (`SD >= 3.5` words)**: Never write every sentence at a uniform 17–20 words—monotonous rhythm is a primary LLM tell. Mix crisp **6–12 word statements** (*"Yet two bottlenecks remain."*, *"The Newton–Raphson solver diverges."*, *"This freedom enables dimensionality reduction."*) with **18–26 word mechanistic explanations**.

### Four Structural Principles (Ch. 17)
1. **Short, Concrete Subjects in the First 6–7 Words (Ch. 17.2.2)**:
   Place the physical or mathematical actor (`Nested FE² schemes`, `Thin-film water transport`, `The Vandermonde system`, `We`) directly in front of the main verb.
   - *Bad*: *"The characterization of the evolution of anisotropic frost fractures under thermal gradients requires..."*
   - *Good*: *"Simulating frost fracture requires coupling thermal gradients, thin-film water transport, and anisotropic phase-field damage."*
2. **Express Crucial Actions in Transitive Verbs, Not Nominalizations (Ch. 17.2.3)**:
   Replace `Noun-tion + weak verb` (`achieves the preservation of`, `provides the enforcement of`) with active verbs (`preserves`, `enforces`, `induces`, `reproduces`). Keep technical nouns only for standard mathematical objects (`stress`, `dissipation`, `ellipticity`).
3. **Old Before New & Topic Strings (Ch. 17.3–17.4)**:
   When splitting a long sentence into two, end **Sentence 1** with the new concept, open **Sentence 2** with a concise backward link (*"That window..."*, *"Such noisy tangents..."*, *"This non-uniqueness..."*), and keep consecutive sentence subjects aligned on a coherent topic string rather than jumping randomly between actors.
4. **Complexity Last (Ch. 17.5)**:
   Place newly defined spaces, norm definitions, or caveats at the **end** of a sentence rather than piling qualifying clauses before the subject.

---

## 3. Anti-LLM Language Structure & Anti-Cliché Rules

Beyond banning AI buzzwords, actively strip **structural LLM habits** that make technical prose sound synthetic:

1. **Ban LLM Contrastive-Frame Tics**:
   Never use formulaic symmetry crutches such as *"Not only does X do A, but it also achieves B"*, *"not merely X, but Y"*, or *"It is not X; rather, it is Y"*. State what the method does directly.
2. **Ban Tricolon / Rule-of-Three Padding**:
   Do not stack three generic adjectives (`"robust, efficient, and versatile"`, `"accurate, scalable, and interpretable"`). Keep only the adjectives justified by an equation, proof, or benchmark table.
3. **Prevent Connector Overuse (`<= 2` per 300 words, `< 25%` transition openers)**:
   Do not open every sentence with *"However,"*, *"Furthermore,"*, *"Moreover,"*, *"Consequently,"*, *"By contrast,"*, or *"Specifically,"*. Repeat topics cleanly via **Old Before New** subjects instead.
4. **Eliminate Trailing Participial Commentary**:
   Cut dangling present-participle tails appended after a comma (`", highlighting..."`, `", underscoring..."`, `", showcasing..."`, `", demonstrating that..."`, `", thereby enabling..."`, `", ensuring that..."`). End the sentence on the quantitative result, or start a clean causal sentence.
5. **Strip LLM Throat-Clearing & Abstract Meta-Nouns**:
   Delete *"Crucially,"*, *"Notably,"*, *"Importantly,"*, *"Interestingly,"*, *"It is important/essential to note that"*, *"serves as a"*, *"acts as a"*, *"landscape"*, *"synergy"*, *"interplay"*, and *"paradigm"* (unless referring specifically to Thomas Kuhn's scientific paradigms).
6. **Zero Em-Dashes in Technical Prose**:
   Prof. Sun rarely uses em-dashes (`---` or `—`). Use parentheses, commas, or two separate sentences instead.

### Forbidden Phrase Replacement Table

| Forbidden Phrase / Pattern | Failure Mode | Concise WaiChing Sun Replacement |
| :--- | :--- | :--- |
| *"delve into" / "tapestry" / "testament to"* | LLM vocabulary cliché | *"examine"*, *"coupled system"*, *"demonstrates"* |
| *"plays a crucial / pivotal / vital role"* | Weak verb + hype | *"governs"*, *"controls"*, *"dictates"* |
| *"in the realm of" / "serves as a"* | Wordy filler | *"in"* / *"is"* or a direct verb |
| *"paves the way for" / "seamless / holistic / groundbreaking"* | Marketing hype | *"enables"*, *"monolithic"*, *"unified"*, *"thermodynamically consistent"* |
| *"Crucially," / "Notably," / "Importantly,"* | LLM adverbial tic | Delete and state the mathematical consequence directly |
| *", highlighting..." / ", underscoring..." / ", thereby enabling..."* | LLM participial tail | End at the metric, or start a new causal sentence |
| *"Not only X, but also Y"* / *"not merely X, but Y"* | LLM contrastive tic | State both facts plainly or prioritize the primary claim |
| *"synergy" / "interplay" / "landscape"* | Abstract LLM meta-noun | Name the coupling operator, feedback loop, or formulation family |
| *"it is worth/important to note that" / "in order to"* | Wordy filler | *"Note that"* (or delete) / *"to"* |
| *"bare more risks"* / *"vulnerable for"* / *"Consequentially"* | Draft typo / collocation | *"bear greater risk"* / *"vulnerable to"* / *"Consequently"* |
| Sentences > 28–30 words | Low human readability | Split into two sentences using **Old Before New** |

---

## 4. Calibrating Explanation Depth by Audience & Concept Difficulty (*Craft of Research*, Ch. 2, 11.5, 16.5)

Adjust detail across three tiers depending on concept difficulty for the target audience:

| Tier | Concept Difficulty & Target Audience | Pacing & Explanation Rule |
| :--- | :--- | :--- |
| **Tier 1: Familiar Concepts for Domain Peers** | Standard mechanics/math concepts for specialist reviewers (Cauchy stress, Darcy flow, Newton–Raphson in *CMAME* / *JMPS*). | **Brisk & Compact (1 sentence, omit textbook warrants).** State the physical regime and equation directly. |
| **Tier 2: High-Difficulty / Cross-Disciplinary Concepts** | Concepts crossing disciplines (e.g., Lie algebras/$\mathrm{Sym}^+(3)$ manifolds, Sobolev $H^1$ training, Stone–Weierstrass density, DRL decision trees). | **Two-Step Scaffolding (State the warrant explicitly).** *Sentence 1*: State the failure mode or missing property in plain terms. *Sentence 2*: Introduce the mathematical tool at the end and state *why* it fixes that bottleneck. |
| **Tier 3: Broad Scientific Audience / Program Managers** | Proposals, DoD White Papers (ARO/AFOSR/ONR), NSF Summaries. | **Physical Threshold & "So What?" First (Ch. 4.2 & 16.3).** *Sentence 1*: State the engineering/physical barrier and high-regret stakes plainly. *Sentence 2*: State the conceptual reframing and measurable payoff. |

---

## 5. Pre-Emptive Reviewer Skepticism & AI-Humanizer Hygiene (`100/100` Linter Target)

1. **Anticipate the Hardest Technical Objection**: Whenever introducing a constitutive closure, neural surrogate, or simplifying hypothesis, state (i) the nondimensional/physical regime where it holds, (ii) what breaks outside that regime, and (iii) the exact check or metric that exposes failure.
2. **Self-Contained Figure & Table Discussion Blocks ($\ge 120$ Words)**: Discuss every figure and table in a self-contained block covering: (i) axes/boundary conditions, (ii) physical or numerical mechanism, and (iii) quantitative takeaway and anomalies/limitations.
3. **LaTeX Sentence-Boundary Hygiene**:
   - Do not start a sentence with bare `\citet{...}` or `(a)~...`; lead with a capitalized word (`Specifically, \citet{...}`, `Panel (a) shows...`).
   - Do not place a bare math symbol (`$...$ is/are/denotes`) at the start of a sentence; precede it with its descriptor.
   - End every `\begin{equation}` or `\begin{align}` with `,` or `.` before `\end{...}` (or immediately after `\end{aligned}` when nested).

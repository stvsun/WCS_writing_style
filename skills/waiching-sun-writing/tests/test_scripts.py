"""Unit tests for style_linter.py and corpus_analyzer.py."""

import io
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile


SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import corpus_analyzer  # noqa: E402
import style_linter  # noqa: E402


class TestStyleLinter(unittest.TestCase):
    """Test cases for anti-LLM structure, cadence, and LaTeX checks."""

    def test_clean_sun_prose_scores_100(self) -> None:
        clean_tex = r"""
\documentclass{article}
\begin{document}
Nested multiscale homogenization schemes resolve pore-scale grain kinematics faithfully across heterogeneous porous media.
Yet solving a micromechanical boundary-value problem at every quadrature point makes three-dimensional field simulations computationally intractable.
Under quasi-static isothermal conditions, linear momentum balance for the homogenized porous mixture takes the standard form
\begin{equation}
\nabla \cdot \boldsymbol{\sigma}' + \rho \boldsymbol{g} = \boldsymbol{0},
\end{equation}
where $\boldsymbol{\sigma}'$ is the Biot effective Cauchy stress tensor, $\rho$ is the mixture mass density, and $\boldsymbol{g}$ is gravitational acceleration.
This thermodynamically consistent constitutive formulation preserves frame indifference by construction.
\end{document}
"""
        report = style_linter.lint_text(clean_tex, is_tex=True)
        self.assertTrue(report["passed"])
        self.assertEqual(report["score"], 100)
        self.assertEqual(report["error_count"], 0)
        self.assertEqual(report["warning_count"], 0)

    def test_percentage_preserves_plain_text_and_following_sentence(self) -> None:
        abstract = (
            "The measured load drops by 5% when the second crack forms. "
            "We repeat the test with a finer mesh."
        )
        metrics = style_linter.lint_text(abstract, is_tex=False)["metrics"]
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertEqual(metrics["mean_sentence_length_words"], 9.5)

    def test_tex_percentage_and_comment(self) -> None:
        tex = (
            "The measured load drops by 5\\% when the second crack forms. "
            "% This line contains a discarded sentence.\n"
            "We repeat the test with a finer mesh."
        )
        metrics = style_linter.lint_text(tex, is_tex=True)["metrics"]
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertEqual(metrics["mean_sentence_length_words"], 9.5)

    def test_flags_anti_llm_patterns(self) -> None:
        bad_md = (
            "Crucially, this work delves into the synergy of neural networks, "
            "highlighting improved accuracy. "
            "Not only does it run faster, but it also improves stability."
        )
        report = style_linter.lint_text(bad_md, is_tex=False)
        cats = {issue["category"] for issue in report["issues"]}
        self.assertIn("ai_cliche", cats)
        self.assertIn("llm_meta_noun", cats)
        self.assertIn("llm_throat_clearing", cats)
        self.assertIn("ai_participial_tail", cats)
        self.assertIn("llm_contrast_tic", cats)
        self.assertFalse(report["passed"])

    def test_flags_long_sentence_and_unpunctuated_equation(self) -> None:
        tex = (
            "\\begin{document}\n"
            "This overly long sentence packs many subordinate clauses and mathematical qualifiers "
            "into one continuous stream so that readers lose track of the concrete subject "
            "long before reaching the main verb near the final period.\n"
            "The momentum equation reads\n"
            "\\begin{equation}\n"
            "\\nabla \\cdot \\boldsymbol{\\sigma} = \\boldsymbol{0}\n"
            "\\end{equation}\n"
            "where $\\boldsymbol{\\sigma}$ is the stress.\n"
            "\\end{document}\n"
        )
        report = style_linter.lint_text(tex, is_tex=True)
        cats = {issue["category"] for issue in report["issues"]}
        self.assertIn("long_sentence", cats)
        self.assertIn("equation_punctuation", cats)

    def test_flags_low_burstiness_and_transition_overuse(self) -> None:
        uniform_sents = [
            "However, our coupled poromechanical formulation computes the macroscopic effective stress tensor across three-dimensional domains accurately today."
        ] * 10
        report = style_linter.lint_text(" ".join(uniform_sents), is_tex=False)
        cats = {issue["category"] for issue in report["issues"]}
        self.assertIn("low_burstiness", cats)
        self.assertIn("transition_overuse", cats)


class TestCorpusAnalyzer(unittest.TestCase):
    """Test cases for regex-based docx extraction, LaTeX macros, and stylometrics."""

    def test_extract_text_from_docx_in_memory(self) -> None:
        xml_payload = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            "<w:body>"
            "<w:p><w:r><w:t>First paragraph &amp; equation.</w:t></w:r></w:p>"
            "<w:p><w:r><w:t>Second paragraph.</w:t></w:r></w:p>"
            "</w:body>"
            "</w:document>"
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            docx_path = Path(tmpdir) / "sample.docx"
            with zipfile.ZipFile(docx_path, "w") as zf:
                zf.writestr("word/document.xml", xml_payload)
            extracted = corpus_analyzer.extract_text_from_docx(docx_path)
            self.assertEqual(extracted, "First paragraph & equation.\n\nSecond paragraph.")

    def test_parse_latex_macros_and_metrics(self) -> None:
        tex = r"""
\newcommand{\bsigma}{\boldsymbol{\sigma}}
\begin{document}
We test the formulation. Consequently, the residual drops rapidly across four iterations.
\end{document}
"""
        macros = corpus_analyzer.parse_latex_macros(tex)
        self.assertEqual(len(macros), 1)
        self.assertEqual(macros[0]["name"], "\\bsigma")
        sents = corpus_analyzer.clean_prose_for_sentences(tex, is_tex=True)
        metrics = corpus_analyzer.compute_text_metrics(sents, tex)
        self.assertEqual(metrics["sentence_count"], 2)
        self.assertGreater(metrics["sentence_length_stdev"], 0.0)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Corpus Analyzer CLI for the `waiching-sun-writing` skill.

Extracts empirical writing style signatures, section-level rhetorical patterns,
LaTeX macro definitions, theorem/remark environment usage, and before/after
revision diffs from local or shared folders designated by Prof. WaiChing Sun.

Usage:
    python3 scripts/corpus_analyzer.py ingest --paths <dir1> [<dir2> ...] --output manifest.json
    python3 scripts/corpus_analyzer.py extract-latex --manifest manifest.json --output latex_profile.json
    python3 scripts/corpus_analyzer.py analyze-style --manifest manifest.json --output style_profile.json
    python3 scripts/corpus_analyzer.py compare-drafts --before student.tex --after final.tex --output diff_report.json
"""

import argparse
from collections import Counter, defaultdict
import difflib
import html
import json
from pathlib import Path
import re
import statistics
import subprocess
import sys
import zipfile
from typing import Any, Dict, List


SUPPORTED_EXTENSIONS = {".tex", ".sty", ".bib", ".docx", ".pdf", ".md", ".txt"}
PDFTOTEXT_TIMEOUT_SECS = 30
CLASSIFY_SAMPLE_CHARS = 8000
MIN_SENTENCE_WORDS = 4
MAX_SENTENCE_WORDS = 120
SHORT_BUCKET_UPPER = 15
MEDIUM_BUCKET_UPPER = 30
COMPLEX_BUCKET_UPPER = 45
WORDS_PER_1K = 1000.0
TOP_TRANSITIONS_LIMIT = 20
TOP_STARTERS_LIMIT = 10
TOP_PACKAGES_LIMIT = 40
TOP_ENVS_LIMIT = 40
TOP_REMARKS_LIMIT = 25
SAMPLE_DIFF_LIMIT = 30
ROUND_DIGITS = 2
BUCKET_ROUND_DIGITS = 3

PROPOSAL_KEYWORDS = {
    "proposal",
    "whitepaper",
    "white_paper",
    "heilmeier",
    "aro",
    "afosr",
    "onr",
    "nsf",
    "doe",
    "career",
    "cmmi",
    "ascr",
    "bes",
    "broader_impacts",
    "intellectual_merit",
    "project_description",
    "project_summary",
    "thrust",
    "baa",
    "foa",
}

JOURNAL_KEYWORDS = {
    "cmame",
    "jmps",
    "ijnme",
    "ijnamg",
    "jcp",
    "elsarticle",
    "manuscript",
    "paper",
    "acta_geotechnica",
    "wrr",
    "comp_geotech",
}

TRANSITION_PHRASES = [
    "However,",
    "In contrast,",
    "On the other hand,",
    "Specifically,",
    "In particular,",
    "Consequently,",
    "Therefore,",
    "Furthermore,",
    "Moreover,",
    "Meanwhile,",
    "Nevertheless,",
    "Nonetheless,",
    "To address this",
    "To overcome this",
    "To circumvent this",
    "To remedy this",
    "Notice that",
    "Note that",
    "It is worth noting that",
    "It should be noted that",
    "Here,",
    "Herein,",
    "In this work,",
    "In this study,",
    "In this paper,",
    "For instance,",
    "For example,",
    "As a result,",
    "By contrast,",
]

POST_EQUATION_STARTERS = [
    "where",
    "with",
    "in which",
    "Here,",
    "Note that",
    "Notice that",
    "Consequently,",
    "Thus,",
    "Hence,",
]


def extract_text_from_docx(path: Path) -> str:
    """Extract plain text paragraphs from a .docx file without XML parsing."""
    try:
        with zipfile.ZipFile(path, "r") as zf:
            if "word/document.xml" not in zf.namelist():
                return ""
            xml_text = zf.read("word/document.xml").decode("utf-8", errors="replace")
    except Exception as exc:
        sys.stderr.write(f"[WARN] Failed to read docx {path}: {exc}\n")
        return ""

    paragraphs: List[str] = []
    for p_block in re.findall(r"<w:p(?:\s[^>]*)?>(.*?)</w:p>", xml_text, re.DOTALL):
        runs = re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", p_block, re.DOTALL)
        joined = html.unescape("".join(runs)).strip()
        if joined:
            paragraphs.append(joined)
    return "\n\n".join(paragraphs)


def extract_text_from_pdf(path: Path) -> str:
    """Extract text from PDF if pdftotext is available on the system."""
    try:
        res = subprocess.run(
            ["pdftotext", str(path), "-"],
            capture_output=True,
            text=True,
            timeout=PDFTOTEXT_TIMEOUT_SECS,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
    except FileNotFoundError:
        pass
    except Exception as exc:
        sys.stderr.write(f"[WARN] pdftotext failed on {path}: {exc}\n")
    return ""


def _read_document_text(fpath: Path, ext: str) -> str:
    """Read raw text from supported document extensions."""
    if ext in {".tex", ".sty", ".bib", ".md", ".txt"}:
        try:
            return fpath.read_text(encoding="utf-8", errors="replace")
        except Exception as exc:
            sys.stderr.write(f"[WARN] Could not read {fpath}: {exc}\n")
            return ""
    if ext == ".docx":
        return extract_text_from_docx(fpath)
    if ext == ".pdf":
        return extract_text_from_pdf(fpath)
    return ""


def strip_latex_comments(tex: str) -> str:
    """Remove unescaped LaTeX comments while preserving line structure."""
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


def classify_document(path: Path, raw_text: str) -> str:
    """Classify a document into journal_manuscript, grant_proposal, macro_package, etc."""
    ext = path.suffix.lower()
    if ext == ".sty":
        return "macro_package"
    if ext == ".bib":
        return "bibliography"

    path_lower = str(path).lower()
    sample_lower = raw_text[:CLASSIFY_SAMPLE_CHARS].lower()

    if any(k in path_lower for k in ("student", "draft_v1", "before", "rough")):
        return "student_draft"

    proposal_hits = sum(
        1 for kw in PROPOSAL_KEYWORDS if kw in path_lower or kw in sample_lower
    )
    journal_hits = sum(
        1 for kw in JOURNAL_KEYWORDS if kw in path_lower or kw in sample_lower
    )

    if (
        "intellectual merit" in sample_lower
        or "broader impacts" in sample_lower
        or "research thrust" in sample_lower
        or "white paper" in sample_lower
        or proposal_hits > journal_hits + 1
    ):
        return "grant_proposal"
    return "journal_manuscript"


def _scan_target_path(
    target: Path, records: List[Dict[str, Any]], category_counts: Counter
) -> None:
    """Scan a file or directory tree and append ingested document metadata."""
    files_to_scan = [target] if target.is_file() else sorted(target.rglob("*"))
    for fpath in files_to_scan:
        if not fpath.is_file():
            continue
        ext = fpath.suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue
        if any(part.startswith(".") for part in fpath.parts):
            continue

        raw_text = _read_document_text(fpath, ext)
        doc_type = classify_document(fpath, raw_text)
        category_counts[doc_type] += 1
        records.append(
            {
                "path": str(fpath),
                "filename": fpath.name,
                "extension": ext,
                "category": doc_type,
                "size_bytes": fpath.stat().st_size,
                "char_count": len(raw_text),
            }
        )


def cmd_ingest(args: argparse.Namespace) -> int:
    """Ingest and classify files from user-designated paths."""
    records: List[Dict[str, Any]] = []
    category_counts: Counter = Counter()

    for raw_p in args.paths:
        target = Path(raw_p).expanduser().resolve()
        if not target.exists():
            sys.stderr.write(f"[WARN] Path does not exist: {target}\n")
            continue
        _scan_target_path(target, records, category_counts)

    manifest = {
        "input_paths": [str(Path(p).expanduser().resolve()) for p in args.paths],
        "total_files": len(records),
        "category_counts": dict(category_counts),
        "files": records,
    }

    out_path = Path(args.output).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Success! Ingested {len(records)} files. Manifest written to: {out_path}")
    return 0


def parse_latex_macros(tex: str) -> List[Dict[str, Any]]:
    """Extract custom macro definitions from LaTeX source."""
    macros: List[Dict[str, Any]] = []
    patterns = [
        (
            "newcommand",
            re.compile(
                r"\\(?:newcommand|renewcommand|providecommand)\*?\{\\([a-zA-Z]+)\}(?:\[(\d+)\])?(?:\[[^\]]*\])?\{([^\n]+)\}"
            ),
        ),
        (
            "DeclareMathOperator",
            re.compile(r"\\DeclareMathOperator\*?\{\\([a-zA-Z]+)\}\{([^\n]+)\}"),
        ),
        (
            "def",
            re.compile(r"\\def\\([a-zA-Z]+)\{([^\n]+)\}"),
        ),
    ]
    for kind, pat in patterns:
        for match in pat.finditer(tex):
            if kind == "newcommand":
                name, nargs, body = match.group(1), match.group(2) or "0", match.group(3)
            else:
                name, nargs, body = match.group(1), "0", match.group(2)
            macros.append(
                {
                    "kind": kind,
                    "name": f"\\{name}",
                    "nargs": int(nargs),
                    "body": body.strip(),
                    "raw": match.group(0).strip(),
                }
            )
    return macros


def _collect_tex_metadata(
    cleaned: str,
    packages: Counter,
    macro_map: Dict[str, Dict[str, Any]],
    macro_usage: Counter,
    env_counts: Counter,
    remark_intros: List[str],
) -> None:
    """Collect packages, macros, environments, and remark openings from cleaned LaTeX."""
    for pkg_match in re.finditer(r"\\usepackage(?:\[[^\]]*\])?\{([^}]+)\}", cleaned):
        for pkg in pkg_match.group(1).split(","):
            packages[pkg.strip()] += 1

    for macro in parse_latex_macros(cleaned):
        mname = macro["name"]
        if mname not in macro_map:
            macro_map[mname] = macro
        macro_usage[mname] += 1

    for env_match in re.finditer(r"\\begin\{([a-zA-Z*]+)\}", cleaned):
        env_counts[env_match.group(1)] += 1

    for rem_match in re.finditer(
        r"\\begin\{remark\}(?:\[[^\]]*\])?\s*([^\n]{20,220})", cleaned, re.IGNORECASE
    ):
        remark_intros.append(rem_match.group(1).strip())


def cmd_extract_latex(args: argparse.Namespace) -> int:
    """Extract LaTeX macros, theorem environments, and package usage from corpus."""
    manifest_path = Path(args.manifest).expanduser().resolve()
    if not manifest_path.exists():
        sys.stderr.write(f"[ERROR] Manifest file not found: {manifest_path}\n")
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    macro_map: Dict[str, Dict[str, Any]] = {}
    macro_usage: Counter = Counter()
    env_counts: Counter = Counter()
    packages: Counter = Counter()
    remark_intros: List[str] = []

    tex_files = [
        f for f in manifest.get("files", []) if f.get("extension") in {".tex", ".sty"}
    ]
    cleaned_sources: List[str] = []

    for item in tex_files:
        fpath = Path(item["path"])
        if not fpath.exists():
            continue
        cleaned = strip_latex_comments(fpath.read_text(encoding="utf-8", errors="replace"))
        cleaned_sources.append(cleaned)
        _collect_tex_metadata(
            cleaned, packages, macro_map, macro_usage, env_counts, remark_intros
        )

    for cleaned in cleaned_sources:
        for mname in macro_map:
            hits = len(re.findall(re.escape(mname) + r"(?![a-zA-Z])", cleaned))
            macro_usage[mname] += hits

    sorted_macros = sorted(
        [
            {**info, "usage_count": macro_usage[name]}
            for name, info in macro_map.items()
        ],
        key=lambda x: x["usage_count"],
        reverse=True,
    )

    profile = {
        "tex_files_analyzed": len(tex_files),
        "top_packages": dict(packages.most_common(TOP_PACKAGES_LIMIT)),
        "environment_counts": dict(env_counts.most_common(TOP_ENVS_LIMIT)),
        "macros": sorted_macros,
        "sample_remark_openings": remark_intros[:TOP_REMARKS_LIMIT],
    }

    out_path = Path(args.output).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(profile, indent=2), encoding="utf-8")
    print(f"Success! Extracted {len(sorted_macros)} macros from {len(tex_files)} files to: {out_path}")
    return 0


def clean_prose_for_sentences(text: str, is_tex: bool = True) -> List[str]:
    """Convert raw LaTeX or Markdown into clean prose sentences for stylometric analysis."""
    if is_tex:
        text = strip_latex_comments(text)
        doc_match = re.search(
            r"\\begin\{document\}(.*?)\\end\{document\}", text, re.DOTALL
        )
        if doc_match:
            text = doc_match.group(1)
        text = re.sub(
            r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?)\}.*?\\end\{\1\}",
            " [DISPLAY_EQ] ",
            text,
            flags=re.DOTALL,
        )
        text = re.sub(r"\\\[.*?\\\]", " [DISPLAY_EQ] ", text, flags=re.DOTALL)
        text = re.sub(r"\$\$.*?\$\$", " [DISPLAY_EQ] ", text, flags=re.DOTALL)
        text = re.sub(r"\$[^$]+\$", "[MATH]", text)
        text = re.sub(
            r"\\(?:section|subsection|subsubsection|paragraph|caption|label|ref|eqref|cite|citep|citet)\*?\{[^}]*\}",
            " ",
            text,
        )
        text = re.sub(r"\\begin\{[^}]+\}|\\end\{[^}]+\}", " ", text)
        text = re.sub(r"\\[a-zA-Z]+\*?\{([^}]*)\}", r"\1", text)
        text = re.sub(r"\\[a-zA-Z]+", " ", text)

    raw_sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z\[])", re.sub(r"\s+", " ", text))
    return [
        s.strip()
        for s in raw_sentences
        if MIN_SENTENCE_WORDS <= len(s.strip().split()) <= MAX_SENTENCE_WORDS
    ]


def _map_section_category(title: str) -> str:
    """Map a LaTeX section heading to a canonical academic section category."""
    if "intro" in title:
        return "introduction"
    if any(k in title for k in ("formul", "constitut", "theor", "govern", "model", "framework", "kinemat")):
        return "formulation"
    if any(k in title for k in ("numer", "examp", "verif", "valid", "experim", "result", "bench")):
        return "numerical_examples"
    if any(k in title for k in ("conclu", "summar", "discuss", "closing")):
        return "conclusion"
    if any(k in title for k in ("thrust", "task", "object", "approach", "method", "plan")):
        return "proposal_technical"
    return "other"


def split_into_sections(text: str, is_tex: bool = True) -> Dict[str, str]:
    """Split a document into canonical academic sections."""
    sections: Dict[str, List[str]] = defaultdict(list)
    if not is_tex:
        sections["full_text"].append(text)
        return {k: "\n\n".join(v) for k, v in sections.items()}

    text = strip_latex_comments(text)
    abs_match = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", text, re.DOTALL)
    if abs_match:
        sections["abstract"].append(abs_match.group(1))

    sec_pattern = re.compile(r"\\section\*?\{([^}]+)\}")
    matches = list(sec_pattern.finditer(text))
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        cat = _map_section_category(match.group(1).lower())
        sections[cat].append(text[start:end])

    return {k: "\n\n".join(v) for k, v in sections.items()}


def compute_text_metrics(sentences: List[str], raw_text: str) -> Dict[str, Any]:
    """Compute sentence length statistics, transition frequencies, and voice markers."""
    if not sentences:
        return {"sentence_count": 0}

    lengths = [len(s.split()) for s in sentences]
    transitions: Counter = Counter()
    for s in sentences:
        lower_s = s.lower()
        for phrase in TRANSITION_PHRASES:
            if lower_s.startswith(phrase.lower()):
                transitions[phrase] += 1

    post_eq_counts: Counter = Counter()
    for match in re.finditer(
        r"\\end\{(?:equation\*?|align\*?|gather\*?)\}\s*([a-zA-Z]+(?:\s+[a-zA-Z]+)?)",
        raw_text,
    ):
        token = match.group(1).strip()
        for starter in POST_EQUATION_STARTERS:
            if token.startswith(starter):
                post_eq_counts[starter] += 1

    all_words = " ".join(sentences).lower().split()
    total_words = max(len(all_words), 1)
    we_count = sum(1 for w in all_words if w in {"we", "our", "us"})
    passive_hits = len(
        re.findall(
            r"\b(?:is|are|was|were|be|been|being)\s+[a-z]+ed\b",
            " ".join(sentences).lower(),
        )
    )

    n_sents = len(lengths)
    buckets = {
        "short_lt_15": round(sum(1 for ln in lengths if ln < SHORT_BUCKET_UPPER) / n_sents, BUCKET_ROUND_DIGITS),
        "medium_15_to_30": round(
            sum(1 for ln in lengths if SHORT_BUCKET_UPPER <= ln <= MEDIUM_BUCKET_UPPER) / n_sents,
            BUCKET_ROUND_DIGITS,
        ),
        "complex_31_to_45": round(
            sum(1 for ln in lengths if MEDIUM_BUCKET_UPPER < ln <= COMPLEX_BUCKET_UPPER) / n_sents,
            BUCKET_ROUND_DIGITS,
        ),
        "long_gt_45": round(sum(1 for ln in lengths if ln > COMPLEX_BUCKET_UPPER) / n_sents, BUCKET_ROUND_DIGITS),
    }

    return {
        "sentence_count": n_sents,
        "word_count": total_words,
        "sentence_length_mean": round(statistics.mean(lengths), ROUND_DIGITS),
        "sentence_length_median": round(statistics.median(lengths), ROUND_DIGITS),
        "sentence_length_stdev": round(statistics.stdev(lengths), ROUND_DIGITS) if n_sents > 1 else 0.0,
        "sentence_length_buckets": buckets,
        "first_person_plural_per_1k_words": round(we_count * WORDS_PER_1K / total_words, ROUND_DIGITS),
        "passive_markers_per_1k_words": round(passive_hits * WORDS_PER_1K / total_words, ROUND_DIGITS),
        "top_transitions": dict(transitions.most_common(TOP_TRANSITIONS_LIMIT)),
        "post_equation_starters": dict(post_eq_counts.most_common(TOP_STARTERS_LIMIT)),
    }


def cmd_analyze_style(args: argparse.Namespace) -> int:
    """Analyze corpus stylometrics across document categories and canonical sections."""
    manifest_path = Path(args.manifest).expanduser().resolve()
    if not manifest_path.exists():
        sys.stderr.write(f"[ERROR] Manifest file not found: {manifest_path}\n")
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    by_category_sentences: Dict[str, List[str]] = defaultdict(list)
    by_category_raw: Dict[str, List[str]] = defaultdict(list)
    by_section_sentences: Dict[str, List[str]] = defaultdict(list)
    by_section_raw: Dict[str, List[str]] = defaultdict(list)

    for item in manifest.get("files", []):
        cat = item.get("category", "journal_manuscript")
        if cat in {"bibliography", "macro_package"}:
            continue
        fpath = Path(item["path"])
        if not fpath.exists():
            continue
        ext = item.get("extension", "")
        raw = _read_document_text(fpath, ext)
        if not raw.strip():
            continue

        is_tex = ext == ".tex"
        by_category_sentences[cat].extend(clean_prose_for_sentences(raw, is_tex=is_tex))
        by_category_raw[cat].append(raw)

        for sec_name, sec_body in split_into_sections(raw, is_tex=is_tex).items():
            by_section_sentences[sec_name].extend(clean_prose_for_sentences(sec_body, is_tex=is_tex))
            by_section_raw[sec_name].append(sec_body)

    category_profiles = {
        cat: compute_text_metrics(sents, "\n".join(by_category_raw[cat]))
        for cat, sents in by_category_sentences.items()
    }
    section_profiles = {
        sec: compute_text_metrics(sents, "\n".join(by_section_raw[sec]))
        for sec, sents in by_section_sentences.items()
    }

    output_data = {
        "files_analyzed": len(manifest.get("files", [])),
        "by_category": category_profiles,
        "by_section": section_profiles,
    }

    out_path = Path(args.output).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(output_data, indent=2), encoding="utf-8")
    print(f"Success! Style profile written to: {out_path}")
    return 0


def cmd_compare_drafts(args: argparse.Namespace) -> int:
    """Compare an early student draft against Prof. Sun's revised version."""
    before_path = Path(args.before).expanduser().resolve()
    after_path = Path(args.after).expanduser().resolve()
    if not before_path.exists() or not after_path.exists():
        sys.stderr.write("[ERROR] Both --before and --after files must exist.\n")
        return 1

    before_raw = before_path.read_text(encoding="utf-8", errors="replace")
    after_raw = after_path.read_text(encoding="utf-8", errors="replace")

    before_sents = clean_prose_for_sentences(
        before_raw, is_tex=(before_path.suffix.lower() == ".tex")
    )
    after_sents = clean_prose_for_sentences(
        after_raw, is_tex=(after_path.suffix.lower() == ".tex")
    )

    matcher = difflib.SequenceMatcher(None, before_sents, after_sents)
    replacements: List[Dict[str, Any]] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            replacements.append(
                {
                    "before": " ".join(before_sents[i1:i2]),
                    "after": " ".join(after_sents[j1:j2]),
                }
            )

    report = {
        "before_file": str(before_path),
        "after_file": str(after_path),
        "before_metrics": compute_text_metrics(before_sents, before_raw),
        "after_metrics": compute_text_metrics(after_sents, after_raw),
        "replacement_count": len(replacements),
        "sample_transformations": replacements[:SAMPLE_DIFF_LIMIT],
    }

    out_path = Path(args.output).expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Success! Draft comparison written to: {out_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Corpus Analyzer for Prof. WaiChing Sun's Writing Skill."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_ingest = sub.add_parser("ingest", help="Scan and classify corpus files.")
    p_ingest.add_argument(
        "--paths",
        nargs="+",
        required=True,
        help="One or more local directory or file paths to scan.",
    )
    p_ingest.add_argument(
        "--output",
        required=True,
        help="Output JSON manifest file path.",
    )
    p_ingest.set_defaults(func=cmd_ingest)

    p_latex = sub.add_parser(
        "extract-latex", help="Extract LaTeX macros and environments from manifest."
    )
    p_latex.add_argument("--manifest", required=True, help="Input manifest JSON.")
    p_latex.add_argument("--output", required=True, help="Output LaTeX profile JSON.")
    p_latex.set_defaults(func=cmd_extract_latex)

    p_style = sub.add_parser(
        "analyze-style", help="Compute section and category stylometrics from manifest."
    )
    p_style.add_argument("--manifest", required=True, help="Input manifest JSON.")
    p_style.add_argument("--output", required=True, help="Output style profile JSON.")
    p_style.set_defaults(func=cmd_analyze_style)

    p_diff = sub.add_parser(
        "compare-drafts",
        help="Compare a student rough draft against Prof. Sun's revised version.",
    )
    p_diff.add_argument("--before", required=True, help="Path to student/initial draft.")
    p_diff.add_argument("--after", required=True, help="Path to revised final version.")
    p_diff.add_argument("--output", required=True, help="Output JSON diff report.")
    p_diff.set_defaults(func=cmd_compare_drafts)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

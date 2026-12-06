from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import nbformat
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
STUDENT_ID_PATTERN = re.compile(r"(?<!\d)(?:22|23|24|25)2\d{5}(?!\d)")
STUDENT_NAMES = ("LUONG HAI LONG", "TRAN TAN DAT")

PAIRS = (
    ("labs/lab-01/dsp-lab-01.ipynb", "labs/lab-01/dsp-lab-01.pdf", 21),
    ("labs/lab-02/dsp-lab-02.ipynb", "labs/lab-02/dsp-lab-02.pdf", 20),
    ("labs/lab-03/dsp-lab-03.ipynb", "labs/lab-03/dsp-lab-03.pdf", 34),
    ("labs/lab-04/dsp-lab-04.ipynb", "labs/lab-04/dsp-lab-04.pdf", 18),
    ("labs/lab-05/dsp-lab-05.ipynb", "labs/lab-05/dsp-lab-05.pdf", 20),
    ("labs/lab-06/dsp-lab-06.ipynb", "labs/lab-06/dsp-lab-06.pdf", 15),
    ("labs/lab-07/dsp-lab-07.ipynb", "labs/lab-07/dsp-lab-07.pdf", 20),
    ("exam-review/rapid-review/dsp-rapid-review.ipynb", "exam-review/rapid-review/dsp-rapid-review.pdf", 14),
)

WORKED_PAPERS = (
    ("exam-review/worked-papers/OnTapDSP01_Solved.pdf", 6),
    ("exam-review/worked-papers/OnTapDSP02_Solved.pdf", 6),
    ("exam-review/worked-papers/OnTapDSP03_Solved.pdf", 6),
)

AUDIO_FILES = (
    "labs/lab-03/180960__kleeb__gunshot.wav",
    "labs/lab-04/180960__kleeb__gunshot.wav",
    "labs/lab-05/violin_original.wav",
    "labs/lab-05/violin_noise.wav",
    "labs/lab-05/violin_filtered_fir.wav",
    "labs/lab-06/violin_original.wav",
    "labs/lab-06/violin_noise.wav",
    "labs/lab-06/violin_filtered_iir.wav",
    "labs/lab-07/violin_original.wav",
    "labs/lab-07/voice.wav",
)


def ascii_fold(value: str) -> str:
    value = value.upper().replace("Đ", "D")
    return "".join(
        character
        for character in unicodedata.normalize("NFKD", value)
        if not unicodedata.combining(character)
    )


def validate_notebook(path: Path) -> dict[str, int]:
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code" and cell.source.strip()]
    errors = [
        output
        for cell in code_cells
        for output in cell.get("outputs", [])
        if output.get("output_type") == "error"
    ]
    unexecuted = [cell for cell in code_cells if cell.get("execution_count") is None]
    source = ascii_fold("\n".join(cell.source for cell in notebook.cells))
    check_public_content(path, source, json.dumps(notebook.metadata))
    for student_name in STUDENT_NAMES:
        assert student_name in source, f"Missing student name {student_name}: {path}"
    assert not errors, f"Notebook contains error output: {path}"
    assert not unexecuted, f"Notebook contains unexecuted code cells: {path}"
    return {"cells": len(notebook.cells), "code_cells": len(code_cells), "errors": 0, "unexecuted": 0}


def check_public_content(path: Path, *fields: str) -> None:
    assert not any(STUDENT_ID_PATTERN.search(value) for value in (path.name, *fields)), (
        f"Check {path.parent.name} for student identifiers before publication"
    )


def validate_pdf(path: Path, expected_pages: int, require_authors: bool) -> dict[str, int]:
    reader = PdfReader(path)
    text = "".join(page.extract_text() or "" for page in reader.pages)
    assert len(reader.pages) == expected_pages, f"Unexpected page count: {path}"
    assert len(text) > 1000, f"PDF text layer is too short: {path}"
    assert "\ufffd" not in text, f"Replacement character found: {path}"
    xmp = reader.xmp_metadata
    xmp_text = xmp.stream.get_data().decode("utf-8", errors="replace") if xmp else ""
    check_public_content(path, text, str(reader.metadata), xmp_text)
    if require_authors:
        normalized = ascii_fold(text)
        for student_name in STUDENT_NAMES:
            assert student_name in normalized, f"Missing student name {student_name}: {path}"
    return {"pages": len(reader.pages), "text_characters": len(text), "replacement_characters": 0}


def main() -> None:
    report: dict[str, object] = {"status": "PASS", "notebooks": {}, "pdfs": {}, "audio_files": {}}
    for notebook_name, pdf_name, pages in PAIRS:
        notebook_path = ROOT / notebook_name
        pdf_path = ROOT / pdf_name
        assert notebook_path.is_file(), f"Missing notebook: {notebook_path}"
        assert pdf_path.is_file(), f"Missing PDF: {pdf_path}"
        report["notebooks"][notebook_name] = validate_notebook(notebook_path)
        report["pdfs"][pdf_name] = validate_pdf(pdf_path, pages, require_authors=True)

    for pdf_name, pages in WORKED_PAPERS:
        pdf_path = ROOT / pdf_name
        assert pdf_path.is_file(), f"Missing worked paper: {pdf_path}"
        report["pdfs"][pdf_name] = validate_pdf(pdf_path, pages, require_authors=False)

    for audio_name in AUDIO_FILES:
        audio_path = ROOT / audio_name
        assert audio_path.is_file() and audio_path.stat().st_size > 0, f"Missing audio fixture: {audio_path}"
        report["audio_files"][audio_name] = {"bytes": audio_path.stat().st_size}

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in ("README.md", "NOTICE.md"):
        path = ROOT / name
        check_public_content(path, unquote(path.read_text(encoding="utf-8")))
    assert "ghpvc" not in readme.lower() and "profile views" not in readme.lower(), "Profile counter belongs only in the profile README"
    targets = re.findall(r'!?\[[^\]]*\]\(([^)]+)\)|(?:href|src)="([^"]+)"', readme)
    for markdown_target, html_target in targets:
        target = markdown_target or html_target
        if target.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        local_target = unquote(target.split("#", 1)[0])
        assert (ROOT / local_target).exists(), f"Broken README link: {target}"

    for svg_name in ("assets/dsp-lab-hero.svg", "assets/dsp-lab-motion.svg"):
        svg = (ROOT / svg_name).read_text(encoding="ascii")
        assert not re.search(r"<(?:path|line|polyline)\b", svg), f"Line element found in {svg_name}"

    qa_dir = ROOT / "qa"
    qa_dir.mkdir(exist_ok=True)
    output = qa_dir / "validation-report.json"
    output.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="ascii")

    notebook_count = len(report["notebooks"])
    pdf_count = len(report["pdfs"])
    total_pages = sum(item["pages"] for item in report["pdfs"].values())
    print(f"PASS: {notebook_count} notebooks, {pdf_count} PDFs, {total_pages} PDF pages, {len(AUDIO_FILES)} audio files")


if __name__ == "__main__":
    main()

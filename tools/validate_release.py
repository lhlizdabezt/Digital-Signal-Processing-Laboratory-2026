from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote

import nbformat
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
STUDENT_IDS = ("22207056", "24207008")
STUDENT_NAMES = ("LUONG HAI LONG", "TRAN TAN DAT")

PAIRS = (
    ("labs/lab-02/DSP2026 Lab2 22207056 24207008.ipynb", "labs/lab-02/DSP2026 Lab2 22207056 24207008.pdf", 20),
    ("labs/lab-03/DSP2026 Lab3 22207056 24207008.ipynb", "labs/lab-03/DSP2026 Lab3 22207056 24207008.pdf", 34),
    ("labs/lab-04/DSP2026 Lab4 24207008 22207056.ipynb", "labs/lab-04/DSP2026 Lab4 24207008 22207056.pdf", 18),
    ("labs/lab-05/DSP2026 Lab5 24207008 22207056.ipynb", "labs/lab-05/DSP2026 Lab5 24207008 22207056.pdf", 20),
    ("labs/lab-06/DSP2026 Lab6 22207056 24207008.ipynb", "labs/lab-06/DSP2026 Lab6 22207056 24207008.pdf", 15),
    ("exam-review/rapid-review/DSP2026 LabOnTap 22207056 24207008.ipynb", "exam-review/rapid-review/DSP2026 LabOnTap 22207056 24207008.pdf", 14),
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
)


def ascii_fold(value: str) -> str:
    replacements = str.maketrans(
        {
            "Ư": "U",
            "Ơ": "O",
            "Đ": "D",
            "Ấ": "A",
            "Ầ": "A",
            "Ậ": "A",
            "Á": "A",
            "À": "A",
            "Ả": "A",
            "Ã": "A",
            "Ạ": "A",
            "Ê": "E",
            "Ế": "E",
            "Ề": "E",
            "Ệ": "E",
            "É": "E",
            "È": "E",
            "Ẻ": "E",
            "Ẽ": "E",
            "Ẹ": "E",
            "Í": "I",
            "Ì": "I",
            "Ỉ": "I",
            "Ĩ": "I",
            "Ị": "I",
            "Ó": "O",
            "Ò": "O",
            "Ỏ": "O",
            "Õ": "O",
            "Ọ": "O",
            "Ô": "O",
            "Ố": "O",
            "Ồ": "O",
            "Ộ": "O",
            "Ú": "U",
            "Ù": "U",
            "Ủ": "U",
            "Ũ": "U",
            "Ụ": "U",
            "Ý": "Y",
            "Ỳ": "Y",
            "Ỷ": "Y",
            "Ỹ": "Y",
            "Ỵ": "Y",
            "–": "-",
            "—": "-",
        }
    )
    return value.upper().translate(replacements)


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
    for student_id in STUDENT_IDS:
        assert student_id in source, f"Missing student ID {student_id}: {path}"
    for student_name in STUDENT_NAMES:
        assert student_name in source, f"Missing student name {student_name}: {path}"
    assert not errors, f"Notebook contains error output: {path}"
    assert not unexecuted, f"Notebook contains unexecuted code cells: {path}"
    return {"cells": len(notebook.cells), "code_cells": len(code_cells), "errors": 0, "unexecuted": 0}


def validate_pdf(path: Path, expected_pages: int, require_identity: bool) -> dict[str, int]:
    reader = PdfReader(path)
    text = "".join(page.extract_text() or "" for page in reader.pages)
    assert len(reader.pages) == expected_pages, f"Unexpected page count: {path}"
    assert len(text) > 1000, f"PDF text layer is too short: {path}"
    assert "\ufffd" not in text, f"Replacement character found: {path}"
    if require_identity:
        for student_id in STUDENT_IDS:
            assert student_id in text, f"Missing student ID {student_id}: {path}"
    return {"pages": len(reader.pages), "text_characters": len(text), "replacement_characters": 0}


def main() -> None:
    report: dict[str, object] = {"status": "PASS", "notebooks": {}, "pdfs": {}, "audio_files": {}}
    for notebook_name, pdf_name, pages in PAIRS:
        notebook_path = ROOT / notebook_name
        pdf_path = ROOT / pdf_name
        assert notebook_path.is_file(), f"Missing notebook: {notebook_path}"
        assert pdf_path.is_file(), f"Missing PDF: {pdf_path}"
        report["notebooks"][notebook_name] = validate_notebook(notebook_path)
        report["pdfs"][pdf_name] = validate_pdf(pdf_path, pages, require_identity=True)

    for pdf_name, pages in WORKED_PAPERS:
        pdf_path = ROOT / pdf_name
        assert pdf_path.is_file(), f"Missing worked paper: {pdf_path}"
        report["pdfs"][pdf_name] = validate_pdf(pdf_path, pages, require_identity=False)

    for audio_name in AUDIO_FILES:
        audio_path = ROOT / audio_name
        assert audio_path.is_file() and audio_path.stat().st_size > 0, f"Missing audio fixture: {audio_path}"
        report["audio_files"][audio_name] = {"bytes": audio_path.stat().st_size}

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "ghpvc" not in readme.lower() and "profile views" not in readme.lower(), "Profile counter belongs only in the profile README"
    for target in re.findall(r"!?(?:\[[^\]]*\])\(([^)]+)\)", readme):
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

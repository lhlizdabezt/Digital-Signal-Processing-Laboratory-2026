from __future__ import annotations

import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    "labs/lab-01/DSP2025 Lab1 22207056 24207008.ipynb",
    "labs/lab-02/DSP2026 Lab2 22207056 24207008.ipynb",
    "labs/lab-03/DSP2026 Lab3 22207056 24207008.ipynb",
    "labs/lab-04/DSP2026 Lab4 24207008 22207056.ipynb",
    "labs/lab-05/DSP2026 Lab5 24207008 22207056.ipynb",
    "labs/lab-06/DSP2026 Lab6 22207056 24207008.ipynb",
    "labs/lab-07/DSP2026 Lab7 22207056 24207008.ipynb",
    "exam-review/rapid-review/DSP2026 LabOnTap 22207056 24207008.ipynb",
)


def execute(path: Path, kernel: str, timeout: int) -> None:
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=timeout,
        kernel_name=kernel,
        resources={"metadata": {"path": str(path.parent)}},
        allow_errors=False,
    )
    client.execute()
    nbformat.validate(notebook)
    nbformat.write(notebook, path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute every published DSP notebook in its own artifact folder.")
    parser.add_argument("--kernel", default="python3", help="Installed Jupyter kernel name")
    parser.add_argument("--timeout", type=int, default=600, help="Per-cell timeout in seconds")
    args = parser.parse_args()

    for index, relative_path in enumerate(NOTEBOOKS, start=1):
        path = ROOT / relative_path
        print(f"[{index}/{len(NOTEBOOKS)}] {relative_path}", flush=True)
        execute(path, args.kernel, args.timeout)
    print(f"PASS: executed {len(NOTEBOOKS)} notebooks with kernel {args.kernel}")


if __name__ == "__main__":
    main()

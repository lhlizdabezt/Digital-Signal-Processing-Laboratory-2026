from __future__ import annotations

import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    "labs/lab-01/dsp-lab-01.ipynb",
    "labs/lab-02/dsp-lab-02.ipynb",
    "labs/lab-03/dsp-lab-03.ipynb",
    "labs/lab-04/dsp-lab-04.ipynb",
    "labs/lab-05/dsp-lab-05.ipynb",
    "labs/lab-06/dsp-lab-06.ipynb",
    "labs/lab-07/dsp-lab-07.ipynb",
    "exam-review/rapid-review/dsp-rapid-review.ipynb",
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

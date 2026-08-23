<p align="center">
  <img src="assets/dsp-lab-hero.svg" alt="Digital Signal Processing Laboratory 2026 portfolio banner" width="100%" />
</p>

<h1 align="center">Digital Signal Processing Laboratory 2026</h1>

<p align="center">
  <a href="https://github.com/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026/actions/workflows/validate.yml"><img src="https://github.com/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026/actions/workflows/validate.yml/badge.svg" alt="Coursework validation status" /></a>
  <a href="https://github.com/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026/releases/latest"><img src="https://img.shields.io/github/v/release/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026?display_name=tag&sort=semver" alt="Latest GitHub release" /></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python 3.12" /></a>
  <a href="https://scipy.org/"><img src="https://img.shields.io/badge/SciPy-Signal%20Processing-8CAAE6?logo=scipy&logoColor=white" alt="SciPy signal processing" /></a>
  <a href="https://jupyter.org/"><img src="https://img.shields.io/badge/Jupyter-Executed%20Notebooks-F37626?logo=jupyter&logoColor=white" alt="Executed Jupyter notebooks" /></a>
</p>

<p align="center">
  Completed laboratory and exam-review work by <strong>Luong Hai Long (22207056)</strong> and <strong>Tran Tan Dat (24207008)</strong>, Faculty of Electronics and Telecommunications, VNUHCM - University of Science.
</p>

<p align="center">
  <img src="assets/dsp-lab-motion.svg" alt="Animated line-free DSP spectrum bars" width="100%" />
</p>

## Project scope

This repository presents the complete working path from discrete-time systems to practical FIR and IIR audio filtering. Each laboratory folder contains the executed Jupyter notebook, its searchable PDF report, and any audio files required to reproduce the signal-processing examples.

The repository documentation is written in US English. The submitted notebooks and reports retain the course language and lecturer-aligned notation used for the original assignments.

| Study | Engineering focus | Notebook | Report | Evidence |
|---|---|---|---|---|
| Lab 2 | Discrete-time LTI systems, convolution, and time-domain properties | [IPYNB](labs/lab-02/DSP2026%20Lab2%2022207056%2024207008.ipynb) | [PDF](labs/lab-02/DSP2026%20Lab2%2022207056%2024207008.pdf) | 53 cells, 18 executed code cells, 20 pages |
| Lab 3 | DTFT/DFT, spectra, Parseval verification, and gunshot-audio analysis | [IPYNB](labs/lab-03/DSP2026%20Lab3%2022207056%2024207008.ipynb) | [PDF](labs/lab-03/DSP2026%20Lab3%2022207056%2024207008.pdf) | 67 cells, 27 executed code cells, 34 pages |
| Lab 4 | Frequency response, `scipy.signal.freqz`, and LTI audio filtering | [IPYNB](labs/lab-04/DSP2026%20Lab4%2024207008%2022207056.ipynb) | [PDF](labs/lab-04/DSP2026%20Lab4%2024207008%2022207056.pdf) | 33 cells, 11 executed code cells, 18 pages |
| Lab 5 | FIR window design, Kaiser design, frequency response, and violin-noise removal | [IPYNB](labs/lab-05/DSP2026%20Lab5%2024207008%2022207056.ipynb) | [PDF](labs/lab-05/DSP2026%20Lab5%2024207008%2022207056.pdf) | 38 cells, 15 executed code cells, 20 pages |
| Lab 6 | Butterworth, Chebyshev I/II, Elliptic IIR design, and audio filtering | [IPYNB](labs/lab-06/DSP2026%20Lab6%2022207056%2024207008.ipynb) | [PDF](labs/lab-06/DSP2026%20Lab6%2022207056%2024207008.pdf) | 31 cells, 11 executed code cells, 15 pages |
| Rapid review | FFT, frequency response, FIR, IIR, and three reference exam codes | [IPYNB](exam-review/rapid-review/DSP2026%20LabOnTap%2022207056%2024207008.ipynb) | [PDF](exam-review/rapid-review/DSP2026%20LabOnTap%2022207056%2024207008.pdf) | 23 cells, 14 executed code cells, 14 pages |

Three compact solved papers are available under [`exam-review/worked-papers`](exam-review/worked-papers). They cover reference codes 01, 02, and 03 without adding unverified questions.

## Visual evidence

<table>
  <tr>
    <td width="33%"><img src="assets/previews/lab-02-cover.png" alt="Lab 2 report cover" width="100%" /></td>
    <td width="33%"><img src="assets/previews/lab-03-cover.png" alt="Lab 3 report cover" width="100%" /></td>
    <td width="33%"><img src="assets/previews/lab-04-cover.png" alt="Lab 4 report cover" width="100%" /></td>
  </tr>
  <tr>
    <td align="center">Time-domain LTI systems</td>
    <td align="center">Fourier-domain analysis</td>
    <td align="center">Frequency-response analysis</td>
  </tr>
  <tr>
    <td width="33%"><img src="assets/previews/lab-05-cover.png" alt="Lab 5 FIR report cover" width="100%" /></td>
    <td width="33%"><img src="assets/previews/lab-06-cover.png" alt="Lab 6 IIR report cover" width="100%" /></td>
    <td width="33%"><img src="assets/previews/rapid-review-cover.png" alt="DSP rapid-review report cover" width="100%" /></td>
  </tr>
  <tr>
    <td align="center">FIR design</td>
    <td align="center">IIR design</td>
    <td align="center">Exam review</td>
  </tr>
</table>

## Repository map

```text
.
|-- labs/
|   |-- lab-02/                Discrete-time LTI systems
|   |-- lab-03/                Fourier analysis and gunshot audio
|   |-- lab-04/                Frequency-response analysis
|   |-- lab-05/                FIR design and violin filtering
|   `-- lab-06/                IIR design and violin filtering
|-- exam-review/
|   |-- rapid-review/          Executed review notebook and report
|   `-- worked-papers/         Solved reference papers 01-03
|-- assets/previews/           Rendered report evidence
|-- tools/validate_release.py  Deterministic release audit
`-- qa/validation-report.json  Latest local validation record
```

## Run locally

1. Clone the repository and enter the project directory.

   ```bash
   git clone https://github.com/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026.git
   cd Digital-Signal-Processing-Laboratory-2026
   ```

2. Create a virtual environment.

   ```bash
   python -m venv .venv
   ```

3. Activate it and install the dependencies.

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   Linux or macOS:

   ```bash
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

4. Start JupyterLab.

   ```bash
   jupyter lab
   ```

5. Open a notebook from its own laboratory folder. Audio-processing notebooks resolve `.wav` files relative to that folder.

6. Run the release audit.

   ```bash
   python tools/validate_release.py
   ```

To rebuild every saved notebook output before the audit, run:

```bash
python tools/execute_notebooks.py --kernel python3
```

## Verification record

The current release passed the following checks before publication:

- 6 structurally valid notebooks with 245 cells and 96 executed code cells.
- 0 notebook error outputs and 0 unexecuted non-empty code cells.
- 9 searchable PDFs with 139 pages and no Unicode replacement characters.
- Student names and IDs found in every submitted notebook and report.
- 8 required input/output audio files present and non-empty.
- Line-free SVG visuals use ASCII-safe English text with separate text and animation zones.

The validation script checks structure, saved execution state, PDF text layers, page counts, identity metadata, and required audio fixtures. It does not claim numerical equivalence across every future SciPy release.

## FAQ

### Why are the notebooks not translated?

They are submitted coursework. Their language and notation are preserved to match the lecturer's requirements. Repository-level documentation is in US English.

### Why are the lecturer textbooks not included?

They are source material, not student-authored portfolio artifacts. The repository contains only the completed work and the files needed to reproduce it.

### Why do some filenames list the student IDs in a different order?

The filenames preserve the final submitted artifact names. Both students and both IDs are verified inside each notebook and report.

### Can I reuse the solutions?

Use them for study and comparison only. Follow your institution's academic-integrity rules and do not submit this work as your own.

## Authors and contact

| Item | Details |
|---|---|
| Primary maintainer | [Luong Hai Long](https://github.com/lhlizdabezt), student ID 22207056 |
| Coursework teammate | Tran Tan Dat, student ID 24207008 |
| Faculty | Faculty of Electronics and Telecommunications |
| University | VNUHCM - University of Science |
| Work email | [luonghailong.work@gmail.com](mailto:luonghailong.work@gmail.com) |
| Student email | [22207056@student.hcmus.edu.vn](mailto:22207056@student.hcmus.edu.vn) |
| Phone | [+84 988 114 708](tel:+84988114708) |
| LinkedIn | [linkedin.com/in/lhlizdabezt](https://www.linkedin.com/in/lhlizdabezt) |
| Facebook | [facebook.com/wageseadrake](https://www.facebook.com/wageseadrake) |
| Instagram | [instagram.com/lhlizdabezt](https://www.instagram.com/lhlizdabezt) |
| YouTube | [youtube.com/@lhlizdabezt](https://www.youtube.com/@lhlizdabezt) |
| TikTok | [tiktok.com/@wageseadrake](https://www.tiktok.com/@wageseadrake) |

## Release and reuse boundaries

Download the latest checked package from [GitHub Releases](https://github.com/lhlizdabezt/Digital-Signal-Processing-Laboratory-2026/releases/latest). See [NOTICE.md](NOTICE.md) for attribution and academic-integrity boundaries.

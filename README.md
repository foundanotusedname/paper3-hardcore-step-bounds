# Quantitative Realizability Bounds for the Continuum Hard-Core Step Pair Correlation

**Preprint archive · v2.0.0**

The shared Two-Point Realizability repository hosts the maintained manuscript and Lean project. This repository archives individual releases for the paper's Zenodo record.

[Maintained paper](https://github.com/foundanotusedname/two-point-realizability/tree/main/papers/hardcore-step-bounds) · [Versioned source](https://github.com/foundanotusedname/two-point-realizability/tree/v2.0.0/papers/hardcore-step-bounds) · [v2.0.0 DOI](https://doi.org/10.5281/zenodo.25334368) · [Zenodo versions](https://doi.org/10.5281/zenodo.25257394)

[Read the PDF](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Bibliography](paper/refs.bib) · [Formal proofs](formalization/README.md) · [Integer certificate](scripts/strictA.json)

The continuum hard-core step pair correlation is realizable at normalized intensity $\eta=0.52536$ in every dimension, at $0.63358$ in dimension two, and at $0.60371$ in dimension three. On the line, the unrestricted unnormalized intensity satisfies $\rho_*<0.498248833196225$. The moments on $433$ bins already exclude intensity $1/2$.

The target second factorial measure is $\rho^2\mathbf 1_{\{|x-y|>1\}}\,dx\,dy$. Here $\eta=\rho V_d$ with $V_d=|B_d(0,1)|$, and $\eta_d^*$ is the supremum over stationary simple realizations.

| Result | Statement |
| --- | --- |
| Theorem 1 | A fixed mass budget and monotone iteration give an isotropic Poisson blocking realization with exact first and second factorial moments. |
| Proposition 2 | The optimized Fernández–Procacci–Scoppola sufficient criterion is below $0.524$ for $d\ge2$ and converges to $1/e$. |
| Theorem 3 | The optimum $U_d$ in the independent Poisson blocking class is $c_*+H_0m_0(1-m_0)^2 A_d+O((4/(3\sqrt3))^d)$, with $0.5253752166<c_*<0.5253752167$. |
| Theorem 4 | Taking the supremum over all stationary realizations on the line gives $\rho_*\le(1-\delta_*)/2<0.498248833196225$ and $\eta_1^*<0.99649766639245$. The finite inequality holds for every window of $N\ge66$ bins with the target moments. |

## Formal proofs

The [Lean 4.19.0 / Mathlib4 v4.19.0 project](formalization/README.md) contains the declarations for all three theorems and the FPS proposition, with their transitive source dependencies. The proof index covers the actual Poisson construction, the feasible class, and the exact finite-window certificate and line limit.

## Reproduce the finite checks

Use Python 3.9 or later and Lean **4.19.0** with Lake. Only the Python and Lean standard libraries are used. No additional packages or remote data are required once the toolchain is installed. Run from the extracted archive root with Lean and Lake on your PATH.

```sh
python -X utf8 -B reproduce.py
```

On Windows a portable toolchain can be selected directly. Adjust the path to its bin directory.

```powershell
py -X utf8 -B reproduce.py --bin 'C:\Lean\lean-4.19.0-windows\bin'
```

The command runs the arithmetic checks and compiles the five Lean modules in a fresh temporary directory. It refreshes [the Python log](scripts/verify.log) and [the Lean axiom report](lean/logs/axioms.txt). To run only one part, use `python -X utf8 -B scripts/verify.py` or `python -X utf8 -B lean/verify.py`. The latter also accepts `--bin`. Use Python's default assertion mode.

## Verification scope

The [finite Lean log](lean/logs/axioms.txt) reports the axiom dependencies of the 45 finite certificates. The [Python checks](scripts) evaluate the budgets and root brackets, rebuild the 62 lag coefficients and check sample words.

For the finite certificate take $N\ge66$, $p=\rho/3$ and $\delta=1-6p$. The target moments give

$$
36\,\mathbb E\mathcal F_N=N(73150\delta^2+14020\delta-50)+21630(1-\delta)^2.
$$

The quadratic functional $\mathcal F_N$ is nonnegative on every binary word. The seam term accounts for pairs that cross the cyclic boundary. At $\rho=1/2$ the prescribed moments would give $\mathbb E\mathcal F_{512}=-1985/18$ and $\mathbb E\mathcal F_{433}=-5/9$. Both exclude the endpoint.

## Build the preprint

The archived PDF was built with Tectonic and its integrated BibTeX engine. From the repository root run

```sh
cd paper
tectonic --untrusted main.tex
```

Tectonic may fetch standard TeX resources on a first build. For TeX Live, run `pdflatex main.tex`, `bibtex main`, then `pdflatex main.tex` twice. In Overleaf upload both files from `paper/` ending in `.tex` and `.bib`, set `main.tex` as the main document and use pdfLaTeX. The bibliography style is standard `plain`.

## Citation and license

> foundanotusedname (2026). *Quantitative Realizability Bounds for the Continuum Hard-Core Step Pair Correlation*. Preprint, version 2.0.0.

[Tagged paper archive](https://github.com/foundanotusedname/paper3-hardcore-step-bounds/releases/tag/v2.0.0) · [Zenodo versions](https://doi.org/10.5281/zenodo.25257394) · [Citation metadata](CITATION.cff)

The manuscript uses CC BY 4.0, and the code uses MIT. [License](LICENSE)

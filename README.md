# Quantitative Realizability Bounds for the Continuum Hard-Core Step Pair Correlation

[Read the preprint](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Bibliography](paper/refs.bib) · [Integer certificate](scripts/strictA.json)

**Version 1.0.0 · 16 December 2026**

How dense can a stationary simple process be if pairs at distance at most one are forbidden and the pair correlation equals one at all greater distances? The target second factorial measure is exactly $\rho^2 \mathbf 1_{\{|x-y|>1\}}\,dx\,dy$, with no mass at contact. Higher correlations are unrestricted. We use $V_d=|B_d(0,1)|$, $\eta=\rho V_d$ and $\phi=2^{-d}\eta$. The unrestricted supremum is $\eta_d^*$.

| Result | Claim | Scope |
| --- | --- | --- |
| Theorem 1 | $\eta_d^*\ge 0.52536$, with $0.63358$ in dimension two and $0.60371$ in dimension three | All dimensions, exact Poisson thinning construction |
| Proposition 2 | $L_d^{\mathrm{FPS}} < 0.524$ for $d\ge2$, with limit $1/e$ | The optimized Fernández–Procacci–Scoppola sufficient criterion alone |
| Theorem 3 | $U_d=c_*+H_0m_0(1-m_0)^2 A_d+O((4/(3\sqrt3))^d)$, where $c_*\approx0.52537522$ | Optimal within the independent blocking class $\mathcal M_d$ |
| Theorem 4 | $\rho_*\le (1-\delta_*)/2<0.498248833196225$ and $\eta_1^*<0.99649766639245$ | Every stationary realization on the line |

The model optimum $U_d$ is a lower bound on $\eta_d^*$. The comparison in Proposition 2 leaves the critical density of Shearer's process open in higher dimensions. Kuna, Lebowitz and Speer already discussed improvements over $1/e$ and outlined the strict one-dimensional obstruction. The paper gives a quantitative comparison and an explicit separating polynomial.

> **AI-assisted research disclosure.** Under the author's direction, large language model agents were used extensively for mathematical exploration, proof drafting, literature auditing, and generation of Lean 4 and Python verification code. Lean 4.19.0 checks the finite algebraic and combinatorial certificates identified in the verification table. Most of the proofs, including all analytic and infinite-volume arguments, remain pen-and-paper proofs. The author welcomes independent expert scrutiny and feedback.

## Reproduce the checks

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

| Files | Executable checks | Mathematical arguments in the paper |
| --- | --- | --- |
| [EuclidA](lean/TwoPoint/EuclidA.lean) | Integer mass iteration under a supplied update bound, compensation and three rational budgets | Poisson construction, Mecke identities, real-variable estimates, existence of a fixed point |
| [Law](lean/TwoPoint/Law.lean), [OrderA](lean/TwoPoint/OrderA.lean), [BandA](lean/TwoPoint/BandA.lean) | Finite sums, eleven fourth roots of unity, prefix comparison, separation given shift balance and successor invariance | Associating rows to words and proving the shifts and permutations |
| [LineA](lean/TwoPoint/LineA.lean) | Conditional polynomial implications, rational comparisons, seam arithmetic and scaled deficit | Binning, expected coefficients for general real probabilities and the limit in window size |
| [stepA.py](scripts/stepA.py), [fps.py](scripts/fps.py) | Rational bounds for logarithms, overlaps, the three budgets, the FPS comparison and the limiting optimum | Monotonicity in dimension, sharp Young bounds, asymptotic optimization |
| [strictA.py](scripts/strictA.py) | Reconstructs all 62 lag coefficients and checks the JSON, window expectations, root bracket and 925 sample words | The pointwise proof for every binary word |

Lean checks all 45 named theorems. The audit permits only `propext`, `Classical.choice` and `Quot.sound` in their dependencies. The proofs of the continuous point process theorems are in the preprint.

For the finite certificate take $N\ge66$, $p=\rho/3$ and $\delta=1-6p$. The target moments give

$$
36\,\mathbb E\mathcal F_N=N(73150\delta^2+14020\delta-50)+21630(1-\delta)^2.
$$

The polynomial is nonnegative on every binary word. The seam term counts all overlapping windows. At $\rho=1/2$ the prescribed moments would give $\mathbb E\mathcal F_{512}=-1985/18$ and $\mathbb E\mathcal F_{433}=-5/9$. Both exclude the endpoint.

## Build the preprint

The archived PDF was built with Tectonic and its integrated BibTeX engine. From the repository root run

```sh
cd paper
tectonic --untrusted main.tex
```

Tectonic may fetch standard TeX resources on a first build. For TeX Live, run `pdflatex main.tex`, `bibtex main`, then `pdflatex main.tex` twice. In Overleaf upload both files from `paper/` ending in `.tex` and `.bib`, set `main.tex` as the main document and use pdfLaTeX. The bibliography style is standard `plain`.

## Citation and release

> foundanotusedname (2026). *Quantitative Realizability Bounds for the Continuum Hard-Core Step Pair Correlation*. [Version 1.0.0](https://github.com/foundanotusedname/paper3-hardcore-step-bounds/releases/tag/v1.0.0). [GitHub repository](https://github.com/foundanotusedname/paper3-hardcore-step-bounds).

See [CITATION.cff](CITATION.cff) for machine-readable citation information and [.zenodo.json](.zenodo.json) for the preprint metadata. Running `python -X utf8 -B reproduce.py --package` verifies the code and recreates `release_v1.zip` with the current PDF and an explicit list of source and log files. The archive itself is excluded from version control.

The [license](LICENSE) covers code under MIT and the manuscript under CC BY 4.0.

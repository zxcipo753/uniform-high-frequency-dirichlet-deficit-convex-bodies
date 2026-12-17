# A Uniform High-Frequency Dirichlet Deficit and Three-Dimensional Pólya Bounds on Convex Bodies

**Peiwei Wu** · [ORCID 0009-0008-3096-1669](https://orcid.org/0009-0008-3096-1669)  
**Qian Peng** (corresponding author) · [ORCID 0009-0009-2486-2485](https://orcid.org/0009-0009-2486-2485) · [qianpeng@student.unimelb.edu.au](mailto:qianpeng@student.unimelb.edu.au)

[Read the manuscript](main.pdf) · [LaTeX source](main.tex) · [Repository](https://github.com/zxcipo753/uniform-high-frequency-dirichlet-deficit-convex-bodies) · [Citation](CITATION.cff)

Preprint · 2026-12-17 · Version 1.0.0 · MIT license

## Results and scope

Let $N(k)$ count Dirichlet eigenvalues at most $k^2$, with multiplicity. For a bounded open convex body in $\mathbb R^d$, write $V,S,r,D$ for volume, surface area, inradius and diameter, and $L_j=\omega_j/(2\pi)^j$ for the Weyl constant.

- **Theorem A (1.1).** For fixed $d\ge 2$, as $kr\to\infty$, the error after subtracting the first two Weyl terms is at most $(1/8+o(1))L_{d-1}Sk^{d-1}$, uniformly in the body. The full two-term asymptotic holds along sequences converging after normalization to a body with a null set of periodic rays, including a polytope. No convergence rate is prescribed.
- **Theorem B (1.2).** In dimension three, $kD\ge D_0$ implies $N(k)\le (L_3Vk^3-cSk^2)_+$ for absolute constants. Strict Dirichlet Pólya follows above a body-independent index and at every frequency for sufficiently elongated bodies.
- **Theorem C (10.1).** In $d\ge 3$, equation (28) gives a surface deficit when the body contains a sufficiently large two-dimensional disk in wavelength units. Equation (30) characterizes the corresponding diameter estimate by a strict order-$1/2$ Riesz bound in dimension $d-1$.
- **Stability.** Strict all-frequency Pólya is open in Hausdorff distance, giving nearly round examples in every $d\ge 2$. In dimension three a single relative dilation factor works around all right convex prisms.

These are proposed proofs, not a claim of independent verification. The manuscript does not settle all frequencies for arbitrary three-dimensional convex bodies.

## Planar input

Section 9 uses only the ordinary planar convex Dirichlet Pólya inequality. It follows from the simply connected planar theorem of [Quanyu Tang and Zuoqin Wang](https://arxiv.org/abs/2610.13139) or from the self-contained proof in Sections 2–3 of the companion preprint by Peiwei Wu and Qian Peng, [*A uniform perimeter deficit for the Dirichlet counting function on planar convex domains*](https://doi.org/10.5281/zenodo.25319549), with outer approximation. Neither Theorem A nor Theorem C uses a planar Pólya result.

## Build and diagnostic

Run from the repository root with Tectonic and Python 3. The bibliography is part of `main.tex`; the script uses only the Python standard library.

```sh
tectonic main.tex
python3 verify/transport_checks.py
```

The [diagnostic](verify/transport_checks.py) compares hard-sphere phase rates with the Weyl derivative and bounds the integrated operator norm of an undressed plane-wave Gram generator. At the first eigenvalue the certified upper bounds are **0.849334 turns** for the ball and **0.964699 turns** for the cube. Neither reaches one full turn. The script does not test the theorems or enter their proofs.

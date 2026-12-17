# A Uniform High-Frequency Dirichlet Deficit and Three-Dimensional Pólya Bounds on Convex Bodies

**Peiwei Wu** · [ORCID 0009-0008-3096-1669](https://orcid.org/0009-0008-3096-1669)  
**Qian Peng** (corresponding author) · [ORCID 0009-0009-2486-2485](https://orcid.org/0009-0009-2486-2485) · [qianpeng@student.unimelb.edu.au](mailto:qianpeng@student.unimelb.edu.au)

[Read the manuscript](main.pdf) · [LaTeX source](main.tex) · [Repository](https://github.com/zxcipo753/uniform-high-frequency-dirichlet-deficit-convex-bodies) · [Citation](CITATION.cff)

Preprint · 2026-12-17 · Version 1.1.0 · MIT license

## Results and scope

Let $N(k)$ count Dirichlet eigenvalues at most $k^2$, with multiplicity. For a bounded open convex body in $\mathbb R^d$, write $V,S,r,D$ for volume, surface area, inradius and diameter, and $L_j=\omega_j/(2\pi)^j$ for the Weyl constant.

- **Theorem A (1.1).** For fixed $d\ge 2$, as $kr\to\infty$, the error after subtracting the first two Weyl terms is at most $(1/8+o(1))L_{d-1}Sk^{d-1}$, uniformly in the body without smoothness, curvature or eccentricity bounds. The full two-term asymptotic holds along sequences converging after normalization to a body with a null set of periodic rays, including a polytope. No convergence rate is prescribed.
- **Theorem B (1.2).** In dimension three, $kD\ge D_0$ implies $N(k)\le (L_3Vk^3-cSk^2)_+$ for absolute constants. Strict Dirichlet Pólya follows above a body-independent index and at every frequency for sufficiently elongated bodies.
- **Theorem C (10.1).** In $d\ge 3$, equation (28) gives a surface deficit when the body contains a sufficiently large two-dimensional disk in wavelength units. Equation (30) characterizes the corresponding diameter estimate by a strict order-$1/2$ Riesz bound in dimension $d-1$.
- **Stability.** Strict all-frequency Pólya is open in Hausdorff distance. In dimension three a single relative dilation factor works around all right convex prisms, even along degenerating families. The perturbed bodies need not be products.

These are proposed proofs, not a claim of independent verification. The manuscript does not settle all frequencies for arbitrary three-dimensional convex bodies.

## Precedents and proof dependencies

[Safarov and Filonov](https://doi.org/10.1007/s10688-010-0039-5) obtained the $1/8$ error coefficient for a fixed smooth domain using inverse periods and exclusion of three-reflection orbits. Theorem A extends this estimate uniformly over convex bodies by a different proof. At order zero it removes the logarithm in the uniform error estimate of [Frank and Larson, Theorem 5.2](https://doi.org/10.1002/cpa.70019) and determines the sign. The prism result concerns uniform stability, not strictness on individual products; compare [Jiang and Lin, Theorem 2.3](https://doi.org/10.1002/cpa.70058).

**Appendix A** proves the inclusive planar convex Dirichlet Pólya inequality needed for Theorem B, the three-dimensional transverse criterion and the prism argument. It develops the transport of [Tang and Wang](https://arxiv.org/abs/2610.13139), the approximation argument of [Baur](https://arxiv.org/abs/2612.01944) and the reverse-order phase selection of our [planar companion](https://doi.org/10.5281/zenodo.25321093), including smooth outer approximation. Theorems A and C do not use the planar inequality. No theorem relies on an unrefereed preprint. The optional nearly round examples use the published [ball theorem](https://doi.org/10.1007/s00222-023-01198-1).

## Build and diagnostic

Run from the repository root with Tectonic and Python 3. The bibliography is part of `main.tex`; the script uses only the Python standard library.

```sh
tectonic main.tex
python3 verify/transport_checks.py
```

**Appendix B** derives the exact obstruction checked by the [diagnostic](verify/transport_checks.py). At the first eigenvalue the integrated operator norm of the raw plane-wave Gram generator is at most **0.849334 turns** for the ball and **0.964699 turns** for the cube. Neither reaches one full turn. The separate hard-sphere phase-rate comparison is numerical only. The script does not test the theorems or enter their proofs.

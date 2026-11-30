# Symmetric lattice walks with identical returns and different shapes

[![Repository verification](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/symmetric-lattice-walks-different-shapes/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666177-blue)](https://doi.org/10.5281/zenodo.24666177)

Can all origin-return probabilities determine the shape of a symmetric lattice walk? For each r at least two, signed triangular digit sets give a family of uniform, aperiodic walks in three dimensions with the same returns and pairwise affinely inequivalent step polytopes.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/abs/2610.08348) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

The two green polygons are the top and bottom faces for the signs + and −. The gold dots are middle-layer steps. Switching to two positive signs makes each green face a triangle without changing any return probability.

## Verification

The partial Lean check covers zero-height balance and uniqueness of parity-ordered side sums. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)

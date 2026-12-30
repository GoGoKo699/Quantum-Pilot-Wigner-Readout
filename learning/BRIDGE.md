# From a vacuum beam splitter to a random transmission

Use Christian Weedbrook et al., [*Gaussian Quantum Information*, arXiv:1110.3234v1](https://arxiv.org/pdf/1110.3234v1), published in [Reviews of Modern Physics 84, 621 (2012)](https://doi.org/10.1103/RevModPhys.84.621). Section and equation numbers here refer to the linked preprint. The review gives the optical and discrimination tools. Our source can be non-Gaussian, and our fading average need not be a Gaussian channel.

## Three stops in the review

| Read | Extract | Apply |
|---|---|---|
| II.B.1–2, equations (27)–(30) | Geometric thermal statistics, Poisson coherent counts and coherent overlaps | Compare a [flagged number mixture](../science/limits.md) with a classically sampled coherent pulse. |
| II.B.6, II.E.4 and V.B, especially (116) | The beam splitter, number detection and a vacuum loss port | Derive the conditional count laws below before averaging over transmission. |
| III.A.1 and III.A.3 | Binary discrimination and fidelity | Convert a large [purification overlap](../science/converse.md) into a lower bound on the number of shots. |

## Make the translation

The review's loss parameter $`\tau`$ is our power transmission $`\eta`$. With the other port in vacuum, a creation operator contributes amplitudes $`\sqrt\eta`$ and $`\sqrt{1-\eta}`$ to the two outputs, up to a choice of port phase. Expanding the normalized nth power gives the joint amplitude for $`y`$ transmitted and $`n-y`$ lost,

```math
\sqrt{\binom ny}\,\eta^{y/2}(1-\eta)^{(n-y)/2}.
```

At fixed transmitted count, distinct input numbers have orthogonal lost counts. Tracing the lost port therefore gives binomial thinning of the input probabilities. A coherent input instead splits into a product of coherent outputs. Equation (29) then gives a Poisson count of mean $`\eta|\alpha|^2`$ for input amplitude $`\alpha`$.

The signal and pilot counts are independent **given** the transmission and fixed inputs. Without this conditioning they can be correlated. With one photon in each mode, both survive with probability one third, although each survives with probability one half. This discrepancy is exactly the information a reference pulse supplies.

For the proof, use root fidelity, equal to the modulus of the inner product for pure states. Square-root conventions matter when comparing formulas with a squared fidelity. The Wigner function here uses complex amplitude coordinates normalized so that the vacuum has value $`2/\pi`$ at the origin.

Continue with the [worked example](TUTORIAL.md), the [milestones](MILESTONES.md), or the [precise experiment](../science/README.md).

## Reading parity under hidden uniform loss

Use [Weedbrook et al., *Gaussian Quantum Information*](https://arxiv.org/abs/1110.3234v1), §§II.A–C, II.E and V.B alongside the existing milestones. Average over transmission before differentiating the radial characteristic function. Compare measuring an integral of Weyl operators with sampling a single quadrature in each shot.

[Work through the argument](../science/squeezed-uniform-loss.md).

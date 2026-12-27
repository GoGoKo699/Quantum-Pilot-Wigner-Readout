# What is inherited and what the pilot changes

## Fixed attenuation and a hidden draw

[Royer](https://doi.org/10.1103/PhysRevA.15.449) relates the Wigner function to displaced parity. [Photon-Loss-Certification](https://github.com/GoGoKo699/Photon-Loss-Certification/blob/37e26c5b3702ca73c660e5d501d7baf77a66c4de/science/model.md) treats known fixed attenuation and an interval for one common unknown efficiency. We reuse its [binomial pair, positivity proof and thinning identity](https://github.com/GoGoKo699/Photon-Loss-Certification/blob/37e26c5b3702ca73c660e5d501d7baf77a66c4de/science/limits.md). [Tao's preprint](https://hexagonmath.org/pdf/2612.05847v1) studies a related prescribed-point sign promise using counts. [Lossy-Oscillator-Readout](https://github.com/GoGoKo699/Lossy-Oscillator-Readout/blob/9299f10e9b8820f7a07c51533965f03d32dff845/science/inversion.md) prices readout with a hard input cutoff and a fixed channel.

Here the random attenuation is redrawn each shot. Averaging a fixed-channel sample complexity over transmission would assume knowledge of the draw, and replacing it by the mean channel parameter gives the wrong order. See the [ceiling example](../science/limits.md).

## Statistics of the counts

Without a pilot the output from each number state is uniform over the integers from zero to that number. [Jankowski and Wellner, equations (1.1)–(1.2)](https://arxiv.org/pdf/0910.3221#page=2) give the discrete uniform mixture representation and its exact finite-difference inverse. [Giguelay, Property 2](https://arxiv.org/pdf/1608.06541#page=6) treats related higher-order differences. The vacuum identity itself is classical. Here the pilot supplies transmission moments with a degree selected by the signal count. That choice controls the variance using only a first moment of the unknown input.

## Measuring loss versus measuring the source

[Semenov et al.](https://arxiv.org/pdf/1111.0734) analyze atmospheric homodyne detection with monitored transmission and postselection. [Klen and Semenov](https://arxiv.org/abs/2305.10570) compare atmospheric models including empirical beta fits. Uniform transmission is an exactly specified model here. An atmospheric deployment would require a separate check of the near-transparent tail and the common transmission assumption.

[Nair](https://arxiv.org/abs/1804.02211) studies loss-parameter information and distances between fixed loss channels with energy-constrained probes. [Zhou et al.](https://arxiv.org/pdf/2304.05539) study Bayesian estimation of the transmissivity, including a beta prior. These comparisons explain why the pilot state can matter. An estimate of the transmission with low mean squared error does not by itself control the tail-sensitive inverse for another mode.

The additional steps here are the joint count score, averaging the hard pair over input sizes, and aligning hidden transmission distributions conditional on each received count. This last step limits what can be gained by general quantum measurements, energy bursts and adaptive choices even though the pilot outputs need not commute.

## Proof conventions

The [review by Weedbrook et al.](https://arxiv.org/pdf/1110.3234) supplies optical conventions and state discrimination background. The [fidelity inequalities of Fuchs and van de Graaf](https://arxiv.org/abs/quant-ph/9712042) use the root convention in our [converse](../science/converse.md). The purification characterization of fidelity implies monotonicity under a common channel by dilating that channel and retaining the extra environment. Its trace norm formula gives multiplicativity on product states. For continuous optical modes these relations extend by finite-rank approximation in trace norm.

[Bibliography](references.bib) · [Proof guide](../science/README.md)

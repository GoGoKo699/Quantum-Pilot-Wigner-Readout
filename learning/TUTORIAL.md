# Recover one input probability with two detectors

Suppose you want to know how often the source sent exactly one photon. A signal count of one could come from two photons with one lost. A count of two could itself come from a larger input. A second detector gives us a way to cancel all those larger inputs at once.

## Try one photon in the pilot

Let $`Y`$ be the signal count and $`Z`$ the pilot count, either zero or one. Under the [uniform transmission model](../science/README.md), assign a score of three for a single signal photon and a surviving pilot, minus two for two signal photons and a surviving pilot, and zero otherwise.

| Source number | Probability of one signal and one pilot | Probability of two signal and one pilot | Mean score |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1/3 | 0 | 1 |
| 2 | 1/6 | 1/4 | 0 |
| 3 | 1/10 | 3/20 | 0 |

For a two-photon source, the first event has conditional probability $`2t^2(1-t)`$ and the second $`t^3`$ at transmission $`t`$. Their integrals give the third row. More generally, for any input $`n\ge2`$ the two probabilities are

```math
\frac{2}{(n+1)(n+2)},\qquad
\frac{3}{(n+1)(n+2)}.
```

Three times the first cancels twice the second. Averaging this score over the source thus recovers its one-photon population. Pilot failures receive score zero and still count in the denominator.

## Turn the example into parity

For a source supported on zero, one and two, one minus twice the one-photon population already gives the parity. A three-photon input exposes the limitation. The score above averages to zero on that input, so using only this pair would predict parity plus one for a state of parity minus one.

Add the next pair, three and four, and continue through the [energy-dependent cutoff](../science/estimator.md). A single signal count belongs to at most one pair. More pilot photons let higher pairs use a higher transmission power. For a coherent pulse the launched count is uncertain, which limits how high the power can go while controlling variance.

## A check on the interpretation

Imagine that the pilot instead experiences its own independent uniform transmission. With one signal photon the probability of joint survival drops from one third to one quarter. The expected score becomes three quarters. Even measuring both marginal survival probabilities perfectly would miss the error.

Continue to [the 30 milestones](MILESTONES.md) or [the lower-bound construction](../science/sources.md).

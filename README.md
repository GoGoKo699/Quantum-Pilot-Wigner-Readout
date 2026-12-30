# How much reference light reveals a negative Wigner value?

A weak optical signal and a reference pulse travel together. Each shot has a fresh, hidden transmission drawn uniformly between zero and one. **A known photon count in the reference pulse cuts the energy needed to recover the usual sampling rate from inverse-square to inverse-linear in the desired accuracy.** Counting photons in each output separately attains the limit.

The unknown signal has at most one photon **on average**. The target is its parity before loss, equal to $`\pi/2`$ times the Wigner function at the origin. Write $`\epsilon`$ for the parity error. The same rates apply to testing an everywhere nonnegative Wigner function against parity at most $`-\epsilon`$ at the origin.

| Reference sent with the signal | Mean pilot photons per shot | Signal copies needed |
|---|---:|---:|
| Vacuum | 0 | $`\Theta(\epsilon^{-3})`$ |
| Number state | $`\Theta(\epsilon^{-1})`$ | $`\Theta(\epsilon^{-2})`$ |
| Coherent pulse, same energy | $`\Theta(\epsilon^{-1})`$ | $`\Theta(\epsilon^{-5/2})`$ |
| Coherent pulse, higher energy | $`\Theta(\epsilon^{-2})`$ | $`\Theta(\epsilon^{-2})`$ |

At budget $`K`$ mean pilot photons per shot, the optimal copy count at confidence $`2/3`$ is

```math
N_\star=\Theta\!\left(\epsilon^{-2}+\frac{\epsilon^{-3}}{L}\right).
```

Here $`L=1+K`$ for arbitrary quantum pilots and $`L=1+\sqrt K`$ for classically chosen coherent pulses. The bounds allow energy to move between shots, adaptive choices and joint measurements. Every shot counts.

## Why the pulse matters

A rare high photon number can determine the sign. Losing even one photon reverses its parity. A number state lets the receiver recognize that *all* pilot photons survived. A coherent pulse fluctuates in photon number even before loss. Its count is a less precise indicator of the nearly transparent shots.

The estimator uses a different number of pilot photons for each pair of adjacent signal counts. A simple threshold would waste much of the data. The proof also explains why an unavoidable fixed extra loss restores an exponential obstruction.

- **Try it.** Follow the [two-count example](learning/TUTORIAL.md), [background bridge](learning/BRIDGE.md) or [30 milestones](learning/MILESTONES.md).
- **Check the argument.** Start with the [experiment and theorem](science/README.md), [estimator](science/estimator.md), [two sources](science/sources.md) and [adaptive lower bound](science/converse.md).
- **Check the scope.** Read the [physical limits](science/limits.md), [related work](references/RELATED_WORK.md) and [navigation guide](llms.txt).

## Reproduce the checks

Run this command from the repository root with Python 3.9 or later.

```bash
python3 -B verification/check.py
```

The [verification guide](verification/README.md) describes 600 exact score checks, source positivity tests and finite comparisons of purification overlaps.

## Reading parity under hidden uniform loss

At mean photon number at most one and parity magnitude at least ε, a single squeezer per copy with intensity gain at most 1/ε permits O(ε⁻² log²(1/ε)) copies without a pilot. Randomized single-quadrature homodyne requires Ω(ε^(−7/2)) copies.

Inverting the uniformly averaged loss channel recovers those contributions without learning the individual transmissions. See also [Gaussian-Gain-Parity-Readout](https://github.com/GoGoKo699/Gaussian-Gain-Parity-Readout). Oriented squeezing selects the phase-space scales that contribute to input parity.

[Result and argument](science/squeezed-uniform-loss.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

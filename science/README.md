# Parity under shared optical fading

## Experiment

Each of $`N`$ shots supplies an independent copy of the same unknown oscillator state $`\rho`$ with $`\mathrm{Tr}(\rho\hat n)\le1`$. No hard photon cutoff is imposed. Before seeing either output, prepare a separate pilot. A hidden power transmissivity $`\eta`$ is drawn independently and uniformly on $`[0,1]`$ each shot. Conditional on it, both inputs undergo pure loss, with separate vacuum environments. Neither environment nor the realized transmission is supplied. No operation on the source before loss is available.

For photon counts, a number input $`n`$ gives $`Y\sim\mathrm{Bin}(n,\eta)`$. A coherent amplitude $`a`$ becomes $`\sqrt\eta\,a`$. These follow from the vacuum beam splitter in the [optical background](../learning/BRIDGE.md). For general signals, tracing the lost number makes the probability of a given output count depend only on the input diagonal. The target depends on that same diagonal,

```math
\theta=\sum_{n\ge0}(-1)^n\langle n|\rho|n\rangle
=\frac{\pi}{2} W_\rho(0).
```

Use complex amplitude coordinates with vacuum Wigner function $`(2/\pi)e^{-2|z|^2}`$. The two tasks at worst-case success probability at least $`2/3`$ are

1. Estimate $`\theta`$ within additive $`\epsilon`$.
2. Distinguish a Wigner function nonnegative everywhere from $`\theta\le-\epsilon`$. The alternative specifies the origin. No search for an unknown point is included.

## Operations and cost

Arbitrary processing between shots, retained ancillas, randomized choices and a joint final measurement are allowed. A pilot can occupy several modes under the same draw, each with independent vacuum loss. Charge the total expected number of pilot photons launched across the experiment, at most $`NK`$ for **each allowed source**. The cap need hold only under the actual source laws. Bright pulses on a small fraction of shots are permitted. There is no feedback within a shot. The sample count includes all unsuccessful or discarded shots.

- **Quantum pilots.** The input may be entangled with memory, including future pilots. The budget uses the sum of the input number operators.
- **Coherent pilots.** A classical instrument chooses an amplitude vector $`a`$, possibly from the previous quantum memory. Conditional on the classical choice the pilot is the pure coherent state of that amplitude, in product with the remaining memory. Keep the label if desired. Its charge is $`\|a\|^2`$. This covers randomized coherent transmitters. The [thermal example](limits.md) shows why a restriction on the marginal alone would change the theorem.

## Minimax theorem

Let $`N_\star`$ be the minimum fixed number of shots for the chosen task and class. Uniformly for $`K\ge0`$ and all sufficiently small positive $`\epsilon`$, for either task,

```math
N_\star\asymp\epsilon^{-2}+\epsilon^{-3}/L,
\qquad
L=\begin{cases}
1+K & \text{quantum},\\
1+\sqrt K & \text{coherent}.
\end{cases}
```

The comparison constants are absolute. In particular, order $`\epsilon^{-2}`$ shots require and suffice with pilot budget of order at least $`\epsilon^{-1}`$ or $`\epsilon^{-2}`$ respectively. With a free transmission record the same shot floor holds. Such a record can simulate the pilot counts in the upper bound.

## Proof route

1. [Construct a score](estimator.md) for each adjacent pair of counts. Its expectation isolates one odd source population. A second-moment bound uses only the first signal moment.
2. [Build two sources](sources.md) whose transmitted difference is concentrated near unit transmission. One is globally Wigner-positive in the weak sense of nonnegativity.
3. [Align purifications](converse.md) of the hidden transmission. Bound the change of overlap per use and sum under the two physical energy budgets.
4. [Interpret the boundaries](limits.md). Compare pilot records with marginal states, and remove the near-transparent part of the distribution.

[Related work and attribution](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md) · [Overview](../README.md)

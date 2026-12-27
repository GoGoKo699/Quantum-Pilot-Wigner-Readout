# Which part of the experiment buys the advantage?

## A nearly transparent shot

The [two sources](sources.md) hide parity at photon numbers of order $`m\asymp1/\epsilon`$. The factor $`\eta^m`$ confines most of their transmitted difference to a layer of width of order $`1/m`$ below unit transmission. The pilot helps identify that layer without exact knowledge of the transmission.

With $`r`$ known pilot photons, the probability that all survive is $`\eta^r`$. Setting $`r=m`$ yields a response of order one across the relevant layer. For a coherent pilot at mean $`K`$, the squared overlap between its outputs at one and at $`1-1/m`$ is

```math
\exp\!\left[-K\left(1-\sqrt{1-1/m}\right)^2\right].
```

A comparable change needs $`K`$ of order $`m^2`$. This two-point comparison motivates the energy scales. The [adaptive proof](converse.md) establishes their necessity for the mixed experiment, where the actual target is an unknown signal.

At equal pilot budget $`K=1/\epsilon`$, the ratio of optimal coherent to quantum signal counts grows as $`\epsilon^{-1/2}`$. At the common shot floor the ratio of required pilot energies grows as $`\epsilon^{-1}`$. These are different comparisons. Preparing and counting large number states may be expensive. The model quantifies launched photons and signal copies.

## One thermal state, two records

Consider a pilot with thermal photon statistics of mean $`K\ge1`$. It can be prepared by sampling a circular complex Gaussian amplitude with mean squared magnitude $`K`$ and sending the corresponding coherent pulse. Averaging the Poisson probabilities over the resulting exponential intensity gives

```math
\Pr(R=r)=\frac{K^r}{(1+K)^{r+1}}.
```

Uniform phase removes off-diagonal terms. The coherent bound applies even when the sampled amplitude is retained.

Alternatively draw $`R`$ from this same geometric law, send the number state with that count and keep the integer. The pilot marginal is identical. The event $`R\ge\lfloor K\rfloor`$ has probability $`p=(K/(1+K))^{\lfloor K\rfloor}\ge e^{-1}`$, independently of the signal and channel. On this event use the [number-state score](estimator.md) with degree cap $`\lfloor K\rfloor`$ and actual denominator $`(R)_\ell`$. Return the baseline one plus the score correction divided by $`p`$. Off the event return one. This preserves the mean and multiplies the correction's second-moment bound by at most $`1/p`$. All shots and photons count. The quantum rate follows with a classical record of the number.

Thus a positive coherent-state representation of the transmitted marginal alone does not define the coherent class. The preparation record must be specified.

## Why a transmission ceiling matters

Replace uniform fading by any independent draws with $`\eta\le s\lt1`$ almost surely. For the same source pair the per-shot total variation with a free transmission record is at most $`2\epsilon s^m`$, by summing the signed output probabilities. The simulation at the end of the [converse](converse.md) gives

```math
N\ge\frac{1}{6\epsilon s^m}
```

for $`0\lt s\lt1`$. At zero transmission the pair is indistinguishable. Even a known fixed extra signal loss imposes such a ceiling. In that case one may disclose both the original and the effective signal transmission and still simulate the pilot, so shared extra attenuation is unnecessary.

For comparison, without fading a fixed efficiency of one half has this exponential obstruction. Uniform transmission has the same mean and permits polynomial recovery even with a vacuum pilot. Substituting the mean would erase the crucial events. Other densities near one, time correlations, imperfect pilot matching, and inference of the fading law itself are outside the uniform theorem.

[Experiment](README.md) · [Prior results](../references/RELATED_WORK.md)

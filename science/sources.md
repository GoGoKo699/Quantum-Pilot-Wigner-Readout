# Two sources whose difference survives only near full transmission

To lower-bound both tasks, choose two physical states separated by more than twice the estimation tolerance. The receiver may exploit the pilot in any way. We make this difficult by hiding an alternating signal inside a broad distribution of photon numbers.

## Start from a binomial pair

Identify a diagonal state with its photon-number probabilities. Let $`b_r=\mathrm{Bin}(r,1/2)`$ and let $`o_r`$ be that distribution conditioned on an odd outcome. The following identities come from [Photon-Loss-Certification, equations L1–L11](https://github.com/GoGoKo699/Photon-Loss-Certification/blob/37e26c5b3702ca73c660e5d501d7baf77a66c4de/science/limits.md).

For $`r\ge1`$ the two parities are zero and minus one. The difference of probability generating functions is $`((1-z)/2)^r`$ in the order $`b_r-o_r`$. Its derivative at one vanishes for $`r\ge2`$, so those pairs have the same mean $`r/2`$. Under pure loss of transmission $`t`$ the substitution $`z\mapsto1-t+tz`$ multiplies the difference by $`t^r`$.

The state $`b_r`$ has a nonnegative Wigner function at every complex amplitude $`z`$. To see this, insert the number-state Wigner functions into the binomial mixture and expand the Laguerre polynomials. The coefficient of $`x^j/j!`$ in $`\sum_{n=0}^r(-1)^n\binom rn L_n(x)`$ equals $`\binom rj(1-1)^{r-j}`$, so only $`j=r`$ remains. Thus

```math
W_{b_r}(z)=\frac2\pi e^{-2|z|^2}
\frac{(2|z|^2)^r}{r!}.
```

## Spread the hard component

Let $`m=\lfloor1/(256\epsilon)\rfloor\ge2`$. Denote by $`b,o`$ the respective uniform averages over $`r=m,\ldots,2m`$. Let $`h`$ average $`b_r`$ over $`r=1,\ldots,32m`$. Define

```math
\begin{aligned}
\rho_0&=(1-16\epsilon)b_1+8\epsilon h+8\epsilon b,\\
\rho_1&=(1-16\epsilon)b_1+8\epsilon h+4\epsilon(b+o).
\end{aligned}
```

The means of $`h`$ and $`b`$ are $`(32m+1)/4`$ and $`3m/4`$. Each source has mean $`1/2+70\epsilon m-6\epsilon\le1`$. The null is everywhere Wigner nonnegative with zero parity. The alternative has parity $`-4\epsilon`$. A successful estimate separates them by thresholding at $`-2\epsilon`$.

Keep the common first term separate. For hypothesis $`i`$, let $`q_i(y,t)`$ be the output probability of signal count $`y`$ from the remaining terms **including their weights**, at transmission $`t`$. This is also a joint density in $`t`$ because the distribution is uniform. The difference vanishes for $`y\gt2m`$. Otherwise,

```math
q_0-q_1=\frac{4\epsilon(-1)^y}{m+1}
\sum_{r=m}^{2m} t^r b_r(y).
```

For the [overlap proof](converse.md) we need two properties, with $`a=\epsilon/m`$ and positive absolute constants.

- On the entire interval, $`|q_0-q_1|\le C a t^m`$. This follows from $`\sum_{r\ge y}b_r(y)=2`$.
- For $`0\le y\le2m`$ and $`1/2\le t\le1`$, both densities lie between $`c a`$ and $`C a`$.

For the second property set $`p=t/2`$. Then $`b_r`$ thins to $`\mathrm{Bin}(r,p)`$. The weights $`p\Pr(\mathrm{Bin}(r,p)=y)`$ over $`r\ge y`$ sum to one, since they give the time $`r+1`$ of the next success after $`y`$ successes. The mean time is $`(y+1)/p\le8m+4`$. Removing $`r=0`$ costs at most one half. By Markov's inequality removing $`r\gt32m`$ costs at most $`(8m+4)/(32m+2)\lt1/3`$. The remaining mass exceeds one sixth. This gives the lower bound from $`h`$. The full sum before multiplying by $`p`$ is at most four, and $`o_r\le2b_r`$ entrywise, giving the upper bound.

A single binomial component would concentrate near its mean. Spreading the index keeps the change small in **each** count interval. The common broad component supplies a density floor even when the two conditional distributions of transmission must be compared far from their peaks.

[Next, charge an adaptive pilot](converse.md) · [Experiment](README.md)

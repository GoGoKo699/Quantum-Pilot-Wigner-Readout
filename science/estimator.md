# Reading parity from two counts

The signal detector returns $`Y`$. The pilot detector returns $`Z`$. Both count photons. We want the input parity, which is one minus twice the probability of an odd input. The idea is to isolate one odd population using two adjacent output counts.

## 1. Build a weight from the pilot

For each usable integer degree $`\ell`$, construct a statistic $`A_\ell`$ with

```math
\mathbb E[A_\ell\mid\eta]=\eta^\ell,\qquad
\mathbb E[A_\ell^2\mid\eta]\le e\,\eta^\ell .
```

Set $`A_0=1`$, including at zero energy. Write $`(z)_\ell=z(z-1)\cdots(z-\ell+1)`$.

**Number state.** Send $`Q=\lfloor K\rfloor`$ photons. For $`1\le\ell\le Q`$, use $`A_\ell=(Z)_\ell/(Q)_\ell`$. Conditional on transmission, the count is binomial. This ratio is the fraction of ordered subsets of size $`\ell`$ that survived, so it has the desired mean. Its values lie in the unit interval, which also gives the second moment bound.

**Coherent state.** Send amplitude $`\sqrt K`$, giving a Poisson count of mean $`K\eta`$. Now take $`Q=\lfloor\sqrt K\rfloor`$ and $`A_\ell=(Z)_\ell/K^\ell`$ for positive degrees up to $`Q`$. Poisson factorial moments give the mean. Grouping pairs of ordered tuples by their number $`r`$ of common entries gives

```math
\mathbb E[A_\ell^2\mid\eta]
=\sum_{r=0}^{\ell}\binom{\ell}{r}^2
\frac{r!}{K^r}\eta^{2\ell-r}.
```

Indeed, choose the shared slots in both tuples and match them, leaving $`2\ell-r`$ distinct entries. Bounding the combinatorial factor by $`\ell^{2r}/r!`$ gives at most $`\eta^\ell\exp(\ell^2/K)`$. The degree cap controls the noise from the unknown number launched.

## 2. Cancel the contributions from higher levels

Take $`D=\lceil 4/\epsilon\rceil`$. For each positive odd $`j\le D`$ put $`\ell=\min(j,Q)`$ and use

```math
B_j=A_\ell\big[(j+\ell+1)\mathbf 1_{Y=j}
-(j+1)\mathbf 1_{Y=j+1}\big].
```

Given source number $`n`$ and $`y\le n`$, conditional independence and uniform transmission give the beta integral

```math
\mathbb E[A_\ell\mathbf 1_{Y=y}\mid n]
=\int_0^1\binom ny t^{y+\ell}(1-t)^{n-y}\,dt
=\frac{n!(y+\ell)!}{y!(n+\ell+1)!}.
```

For $`n\gt j`$, multiplying by the two coefficients gives equal magnitudes. At $`n=j`$ only the first term survives, with expectation one. At $`n\lt j`$ both vanish. Thus $`B_j`$ estimates exactly the input population at $`j`$, including when the input has unbounded support. With no pilot this reduces to the classical [uniform-mixture inversion](../references/RELATED_WORK.md).

The single-shot score is $`S=1-2\sum_j B_j`$. Only one pair can contribute for any observed count. For zero or an out-of-range pair, return one. For other counts, take the odd member of the pair and evaluate its weight. Average all scores. The only bias comes from omitted odd levels, at most $`2\Pr(n\gt D)\le2/(D+1)`$ by the energy promise.

## 3. Control variance without a second signal moment

Group odd indices by $`d\le j\lt 2d`$ for powers of two $`d`$. Conditional on input number $`n`$, a group vanishes if $`d\gt n`$. Within a group, the coefficients are bounded by $`C d`$, the signal events are disjoint, and at fixed transmission the pilot is independent of the signal count. The sum of the conditional second moments is therefore at most

```math
C d^2\int_0^1 t^{\min(d,Q)}\,dt
\le C\left(d+\frac{d^2}{1+Q}\right).
```

Here and below $`C`$ denotes an absolute constant that may change. Disjointness also holds across groups, so no cross terms occur in the square of the sum. The two geometric sums stop at $`\min(n,D)`$. Consequently

```math
\mathbb E[(S-1)^2\mid n]
\le C n\left(1+\frac D{1+Q}\right).
```

Average over the input and apply Chebyshev's inequality to independent shots with tolerance $`\epsilon/2`$ around the score mean. Since $`1+Q\asymp L`$, the [claimed sample size](README.md) suffices. For the test, use accuracy $`\epsilon/3`$ and declare the alternative below $`-\epsilon/2`$.

The signal counter needs counts through $`D+1`$ and an overflow outcome. The coherent pilot count is unbounded in this ideal model. The theorem counts shots and launched energy, without assuming a bound on the precision or cost of computing a factorial ratio.

[Next, find sources that force this cost](sources.md) · [Worked example](../learning/TUTORIAL.md)

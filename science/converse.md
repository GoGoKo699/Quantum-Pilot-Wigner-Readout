# Why adaptive pilots cannot improve the orders

The two [source states](sources.md) differ only in a weak component. For them the signal output is diagonal, so its photon count can be copied into a hidden register without changing what the receiver sees. The pilot output can still be quantum. We compare two purifications of the entire shot, choosing a common coordinate for the hidden transmission. This prevents us from accidentally giving the receiver that transmission for free.

Write $`a=\epsilon/m`$ as on the preceding page. Constants denoted by $`C`$ are universal. Use the root fidelity $`F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$. A particular purification overlap gives a lower bound on it. At the end, two error probabilities at most $`1/3`$ require trace distance at least $`1/3`$, hence $`F\le\sqrt{8/9}`$ by the [fidelity inequalities](../references/RELATED_WORK.md).

## 1. A change of coordinate in the hidden register

Fix an affected count $`0\le y\le2m`$ and write $`q_i(t)=q_i(y,t)`$. On $`I=[1-w,1]`$, $`0\lt w\le1/2`$, put

```math
M_i=\int_I q_i(t)\,dt,\qquad
H_i(x)=\frac1{M_i}\int_{1-w}^x q_i(t)\,dt.
```

Use inverse functions $`T_i=H_i^{-1}`$. The [density bounds](sources.md) imply $`M_i\asymp aw`$, $`|M_0-M_1|\le Ca/m`$ and

```math
\|H_0-H_1\|_\infty\le\frac C{mw},
\qquad
\delta=\|T_0-T_1\|_\infty\le C/m.
```

Indeed the integrated absolute difference is at most $`Ca/(m+1)`$, and both normalized densities are at least $`c/w`$.

For a differentiable vector amplitude $`g(t)`$ of norm at most one, the branch $`\sqrt{q_i(t)}g(t)`$ in a hidden continuous register can equivalently be represented as $`\sqrt{M_i}\,g(T_i(u))`$ with $`0\le u\le1`$. Tracing out the register gives the same mixture by change of variables. The transformation is an isometry of the register, independent of the pilot input. The squared distance of these two branch vectors is at most

```math
C\frac{a}{m^2 w}
+C\frac{a}{m^2}\int_I\|g'(t)\|^2\,dt.
\qquad (1)
```

To prove (1), first change the square root of the mass. Its squared difference is at most $`(M_0-M_1)^2/M_0`$. Next, Cauchy–Schwarz bounds the squared movement of $`g`$ by $`\delta`$ times the integral of the squared derivative between the two quantiles. For fixed $`t`$ that interval can cover $`t`$ only when $`|T_0(u)-t|\le\delta`$. The measure of such $`u`$ is at most $`C\delta/w`$ by the upper density bound. Exchange the two integrations and multiply by $`M_1\le Caw`$. The squared norm of the sum costs at most twice the sum of the two bounds.

Outside $`I`$ retain the same physical transmission in both purifications. Using $`(\sqrt x-\sqrt y)^2\le|x-y|`$, its squared cost per count is bounded by

```math
Ca\int_0^{1-w}t^m\,dt
\le Ca e^{-mw}/m\le Ca/(m^2w).
\qquad (2)
```

## 2. Quantum input with a retained reference

For a pilot number vector $`\mathbf n`$ with total $`i`$, use the beam-splitter dilation. A lost vector $`\mathbf r`$ leaves $`\mathbf n-\mathbf r`$ at the output with real nonnegative amplitude

```math
\prod_j\left[\sqrt{\binom{n_j}{r_j}}
\,t^{(n_j-r_j)/2}(1-t)^{r_j/2}\right].
```

Copy the loss vector, the signal count and the common or rare mixture label into orthogonal environment registers. Integrate the corresponding amplitudes against the square roots of the joint densities. The common component can be purified identically. Counts above $`2m`$ also agree. These registers are mathematical purifying systems, inaccessible to the receiver.

On branches with any pilot loss, retain the physical transmission throughout. The sum of their squared costs per affected count is bounded by

```math
Ca\int_0^1 t^m(1-t^i)\,dt
\le Ca\,\frac{i}{(m+1)(m+2)}.
```

On the zero-loss branch take $`w=1/2`$ and $`g(t)=t^{i/2}`$ times the unchanged number vector. Its integrated squared derivative is at most $`Ci`$. This is immediate for zero, follows by integrating $`1/(4t)`$ for one, and for $`i\ge2`$ follows from $`i^2/[4(i-1)]`$. This integration is essential under a mean photon budget.

Sum (1), (2) and the loss bound over the $`2m+1`$ counts. Let $`V_0,V_1`$ be the resulting isometries from pilot input to the joint output and environment. Distinct number vectors have zero cross term because the same loss vector and the same remaining numbers determine the input. The diagonal overlaps are real and nonnegative. Hence $`D=I-V_0^\dagger V_1`$ is positive and its diagonal entries are half the squared distances just bounded. With $`\hat n_P`$ the total pilot number operator,

```math
0\le D\le C\frac{\epsilon}{m^2}(I+\hat n_P).
\qquad (3)
```

The inequality is a quadratic-form bound. Expanding in the number basis proves it for any finite-mean input, also tensored with an arbitrary memory. No photon ceiling or second moment is used.

**Adaptive composition.** Purify the protocol's intervening operations identically under the two hypotheses, keeping old environments untouched. Just before a shot let $`u_0,u_1`$ be the two actual normalized pure vectors. The absolute change of the overlap in that shot is at most

```math
|\langle u_0,D u_1\rangle|
\le\frac12\sum_{b=0}^1\langle u_b,D u_b\rangle,
```

with identities on the other registers understood. This follows by applying Cauchy–Schwarz to the positive square root of $`D`$. The common intervening isometries preserve the overlap. Summing (3) from initial overlap one incurs at most $`CN\epsilon(1+K)/m^2`$ in deficit. **Only the two physical histories are charged.** There is no energy assumption on a hypothetical hybrid strategy.

## 3. Classically chosen coherent pulses

Fix an amplitude vector $`\alpha`$ and put $`k=\|\alpha\|^2`$. The output pilot is pure for given $`t`$. Use its state vector $`g(t)=|\sqrt t\,\alpha\rangle`$ directly. The coherent overlap along this ray is $`\exp[-k(\sqrt t-\sqrt s)^2/2]`$, so $`\|g'(t)\|^2=k/(4t)`$. No lost-number register is needed. Equations (1) and (2) over all affected counts give, for the two joint output states conditional on the choice,

```math
1-F_\alpha \le C\frac{\epsilon}{m^2}(w^{-1}+wk).
\qquad (4)
```

Keep the amplitude label. The selection instrument cannot decrease root fidelity. Write $`\sigma_b(\alpha)`$ for its subnormalized memory outputs relative to a common measure on labels, for example the sum of the two label laws. Root fidelity of a classical record and its conditional states is the integral of the block fidelities. This follows from the trace norm on direct sums, or its pointwise integral for classical densities. In each block the new output is a product with that memory, so the block fidelity is multiplied by $`F_\alpha`$.

Thus the decrease per shot is at most the integral of $`1-F_\alpha`$ weighted by the average of the two label probabilities. Indeed the root fidelity of two subnormalized blocks is bounded by the geometric mean of their traces, hence by the arithmetic mean. Later common processing cannot decrease fidelity. Sum (4) using the expected energy on each hypothesis. Taking $`w=1/[2(1+\sqrt K)]`$ gives a deficit at most $`CN\epsilon(1+\sqrt K)/m^2`$. This choice is fixed across histories, even for sporadic bright pulses.

## 4. The floor and the conclusion

If the transmission were disclosed, the single-shot total variation between the two joint signal-count and transmission laws would be at most $`2\epsilon/(m+1)`$. Indeed sum the [signed difference](sources.md) over counts in absolute value and integrate $`t^m`$. Given these classical data one can simulate the true pilot channel on any memory, and supply the diagonal signal. Independent draws have total variation at most the sum of their individual distances. Therefore even with the record one needs $`N=\Omega(m/\epsilon)`$.

Without the record the constant fidelity deficit needed for testing also forces $`N=\Omega(m^2/(\epsilon L))`$. The source pair meets both promises and either task distinguishes it. Since $`m\asymp1/\epsilon`$, combining the two bounds and the [estimator](estimator.md) proves the [theorem](README.md).

[Physical limits and counterexamples](limits.md) · [Finite transport checks](../verification/README.md)

# Reproduce the finite checks

From the repository root, run the [check script](check.py) with Python 3.9 or later. It uses only the standard library, with no network, data files or random seeds.

```bash
python3 -B verification/check.py
```

A successful run prints four lines and exits with status zero. A failing check raises an exception with the affected case.

## What the script measures

- **Number-state pilot.** For a signal with a fixed photon number, the total survivor count is uniform. Given that count, split the survivors between the two inputs by sampling without replacement. This independently generates the joint law for 300 exact score means. Replacing a factorial ratio by an ordinary power gives −59/45 instead of −1 with three photons in each input.
- **Coherent pilot.** Newton differences expand the pilot statistic and its square in binomial coefficients of the observed pilot count. Poisson factorial moments give the resulting polynomials in transmission exactly, including the unbounded count tail. The script checks that the first moment is the required monomial and the second moment is at most three times that monomial. Integrating against each signal count law gives another 300 exact score means.
- **Source pair.** For each of the three sizes 2, 3 and 5, use the largest error in the corresponding floor interval. Check probability, mean energy, the parity gap and all coefficients of the null state's radial Wigner polynomial after removing the positive Gaussian factor. Direct binomial thinning at five transmissions verifies the signed difference and density bounds.
- **Quantile coupling.** In a separate five-point model, condition on a signal count and compute both pilot laws. Couple only the branch in which the pilot loses no photons. Verify both coupling marginals exactly. In 92 cases, compare the purification overlap with the classical affinity of the pilot count distributions. A vacuum pilot gives equality. Dropping the attenuation factor from the branch violates the upper bound for every nonvacuum pilot tested.

The score cutoff is eight. Both estimator sweeps test source numbers from zero through 29, including states above the cutoff, where the truncated target is one. The source pair and coupling checks use transmission values from one half through one in steps of one eighth. Only the overlap comparisons use floating point, with an absolute tolerance of 1e−12 for square roots and sums of at most 17 probabilities or amplitudes.

These checks exercise finite identities. The five-point model tests the coupling construction. The continuous fading law, the asymptotic bounds and the argument for adaptive quantum protocols require the [scientific proofs](../science/README.md).

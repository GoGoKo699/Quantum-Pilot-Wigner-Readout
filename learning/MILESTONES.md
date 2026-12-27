# From an optical count to an adaptive limit

The first eleven questions assemble the optical experiment and the cost model. The remaining nineteen develop the score and explain why no receiver can improve its order. Use the [review bridge](BRIDGE.md) for optical conventions and the [proof guide](../science/README.md) for detailed derivations.

## Background and preliminaries

### M01 · What does a parity meter see?

Separate odd probability from mean energy. Vacuum and two photons have the same parity. This defines the target.

Starting point · [Experiment](../science/README.md)

### M02 · Why specify the origin?

Distinguish one negative value from a global search. Identify which promise implies a nonnegative origin. This turns a sign into a test.

Builds on M01 · [Experiment](../science/README.md)

### M03 · How does a photon disappear?

Expand a vacuum beam splitter and trace the lost port to get the binomial law. This connects an amplitude to a count.

Builds on M01 · [Review sections and translation](BRIDGE.md)

### M04 · Where did the coherences go?

Explain orthogonality of distinct lost numbers at a fixed output count. State what a general receiver could still access. This justifies counting for the construction.

Builds on M03 · [Review sections and translation](BRIDGE.md)

### M05 · How does a laser differ from a number state?

Compare Poisson fluctuations with deterministic launch number under attenuation. This introduces the two pilot statistics.

Builds on M03 · [Review sections and translation](BRIDGE.md)

### M06 · What information does a common path carry?

Calculate the two single-photon survival probabilities and their joint probability. This identifies the correlation used later.

Builds on M03, M05 · [Review sections and translation](BRIDGE.md)

### M07 · Can a single mean replace fading?

Contrast the number of surviving photons under fixed and uniform transmission for a two-photon input. This reveals a missing second moment.

Builds on M06 · [Physical limits](../science/limits.md)

### M08 · Why can a rare event control the sign?

Construct a mixture with unit mean and a component at a large odd number. This connects mean energy to tail bias.

Builds on M01, M04 · [Estimator](../science/estimator.md)

### M09 · What is being charged?

Distinguish expected total energy from a cap on each pulse, and count discarded shots. This defines the set of competitors.

Builds on M05, M06 · [Experiment](../science/README.md)

### M10 · What prevents reliable discrimination?

Use trace distance and root fidelity to bound two possible error rates. This sets up the lower bound.

Builds on M02 · [Converse](../science/converse.md)

### M11 · What exactly must match?

State both promises, the order of access, and the costs that must agree between method and impossibility proof. This assembles the experiment.

Builds on M07, M08, M09, M10 · [Experiment](../science/README.md)

## Narrative and innovation

### M12 · What does a vacuum pilot leave us?

Derive the uniform count distribution given a fixed input number. This reduces inversion to a triangular sum.

Builds on M11 · [Estimator](../science/estimator.md)

### M13 · Why use adjacent counts?

Show how differencing removes contributions from every higher input number. This isolates one odd population.

Builds on M12 · [Estimator](../science/estimator.md)

### M14 · Which weight can a number pulse supply?

Count ordered subsets of surviving photons to estimate a power of transmission. This extends the inversion to weighted data.

Builds on M06, M13 · [Estimator](../science/estimator.md)

### M15 · Why do ordinary powers fail?

Locate repeated indices in the square of a count and explain the resulting bias. This motivates factorial weights.

Builds on M14 · [Exact checks](../verification/README.md)

### M16 · How far can a coherent pulse go?

Sort two ordered tuples by overlap and derive the square-root degree limit for the second-moment bound. This locates the two sufficient energy scales.

Builds on M05, M14, M15 · [Estimator](../science/estimator.md)

### M17 · How does the weight change the cancellation?

Integrate at adjacent signal counts with the same pilot degree and verify the two coefficients. This produces an implementable score.

Builds on M13, M16 · [Estimator](../science/estimator.md)

### M18 · What is lost at the cutoff?

Bound the missing parity contribution and explain why large inputs cannot contaminate low-level means. This separates score truncation from source truncation.

Builds on M08, M17 · [Estimator](../science/estimator.md)

### M19 · Why is a second signal moment unnecessary?

Use disjoint events within dyadic groups and sum two geometric series. This converts the mean constraint to a variance bound.

Builds on M16, M18 · [Estimator](../science/estimator.md)

### M20 · How many shots suffice?

Budget bias and sampling error separately. Turn the estimate into a test with a strict margin. This completes the upper bound.

Builds on M11, M19 · [Estimator](../science/estimator.md)

### M21 · Which adversarial source has a nonnegative Wigner function?

Verify the positive radial polynomial for a half-thinned number state. This builds a physical null.

Builds on M02, M03 · [Source construction](../science/sources.md)

### M22 · Where does the alternating difference go?

Apply the generating-function substitution and show why the difference localizes at high transmission. This identifies a thin informative interval.

Builds on M07, M21 · [Source construction](../science/sources.md)

### M23 · Why mix over two ranges of photon numbers?

Prove the density floor from a waiting-time distribution and bound the change at each count. This makes conditional quantiles stable.

Builds on M08, M22 · [Source construction](../science/sources.md)

### M24 · Why does a perfect record still cost samples?

Simulate the pilot given the transmission and integrate the two-source distance. This establishes the common shot floor.

Builds on M10, M22 · [Converse](../science/converse.md)

### M25 · Can the hidden draws be aligned differently?

Change coordinates on the purifying register, check its marginal and bound quantile displacement. This reduces the apparent information about the source.

Builds on M10, M23 · [Converse](../science/converse.md)

### M26 · Which part of a quantum pilot is expensive?

Bound branches with lost photons and integrate the squared derivative on the surviving branch. This avoids assuming a second pilot moment.

Builds on M09, M25 · [Converse](../science/converse.md)

### M27 · Why can feedback be charged on actual histories?

Derive diagonality of the cross operator and telescope the overlap loss using its positivity. This extends the bound to adaptive strategies.

Builds on M11, M26 · [Converse](../science/converse.md)

### M28 · How can a bright coherent pulse be allowed?

Use the amplitude overlap, optimize one interval width and average over the two label laws. This controls rare bursts under the same budget.

Builds on M05, M25, M27 · [Converse](../science/converse.md)

### M29 · What breaks if the record changes?

Prepare the same thermal marginal in two ways and show how a number label changes the attainable order. This tests the definition of a coherent transmitter.

Builds on M14, M28 · [Physical limits](../science/limits.md)

### M30 · Where does the energy advantage survive?

Combine both lower bounds with the estimator. Compare at equal energy and equal shots, then impose a transmission ceiling. This connects the theorem to an optical constraint.

Builds on M20, M24, M27, M28, M29 · [Physical limits](../science/limits.md)

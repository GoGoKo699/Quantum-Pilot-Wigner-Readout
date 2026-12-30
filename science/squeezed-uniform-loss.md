# Reading parity under hidden uniform loss

**At mean photon number at most one and parity magnitude at least ε, a single squeezer per copy with intensity gain at most 1/ε permits O(ε⁻² log²(1/ε)) copies without a pilot. Randomized single-quadrature homodyne requires Ω(ε^(−7/2)) copies.**

Take independent copies of one optical state with mean photon number at most one and parity magnitude at least ε. Each signal undergoes one zero-displacement squeeze and vacuum attenuation with a fresh hidden uniform transmission. Randomizing the squeeze orientation and matching the receiver axes lets the calculation use photon populations. A radial derivative inverts the averaged loss. Integration by parts transfers that derivative to smooth weights defining one bounded, generally non-Gaussian observable per chosen scale. Two separate quadrature estimates control its second moment using only the mean photon bound. Sampling dyadic scales gives sign error at most one third with O(ε⁻² log²(1/ε)) copies, no pilot and no auxiliary signal. The alternating binomial and cat pairs remain distinguishable after averaging. The logarithmic gap to the inverse-square lower bound and the cost of implementing these measurements remain open.

## How to check the transfer

Average over transmission before differentiating the radial characteristic function. Compare measuring an integral of Weyl operators with sampling a single quadrature in each shot.

Inverting the uniformly averaged loss channel recovers those contributions without learning the individual transmissions. Oriented squeezing selects the phase-space scales that contribute to input parity. The [full proof in Gaussian-Gain-Parity-Readout](https://github.com/GoGoKo699/Gaussian-Gain-Parity-Readout/blob/main/science/squeezed-uniform-loss.md) gives the joint argument.

[Learning guide](../learning/BRIDGE.md) · [Overview](../README.md)

"""Finite checks of the Gaussian occupation-margin and crossover calculations."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.special import entr, zeta


def binary_entropy_sum(occupations):
    """Return Gaussian entropy in nats from a finite occupation spectrum."""
    return np.sum(entr(occupations) + entr(1.0 - occupations))


def covariance_entropy(covariance, region):
    """Evaluate a finite CAR restriction independently by diagonalization."""
    occupations = np.linalg.eigvalsh(covariance[np.ix_(region, region)])
    return binary_entropy_sum(occupations)


def covariance_cmi(covariance, a, b, c):
    return (
        covariance_entropy(covariance, a + b)
        + covariance_entropy(covariance, b + c)
        - covariance_entropy(covariance, b)
        - covariance_entropy(covariance, a + b + c)
    )


def lattice_parameters(margin):
    hopping = (1.0 - 2.0 * margin) / 4.0
    edge = 2.0 * math.asinh(math.sqrt(margin / (4.0 * hopping)))
    return hopping, edge


def interval_entropy(length, margin):
    hopping, _ = lattice_parameters(margin)
    angle = np.arange(1, length + 1) * np.pi / (length + 1)
    occupations = margin + 4.0 * hopping * np.sin(angle / 2.0) ** 2
    return binary_entropy_sum(occupations)


def log_complement_exp(value):
    """Compute log(1 - exp(-value)) without cancellation at either edge."""
    if value < math.log(2.0):
        return math.log(-math.expm1(-value))
    return math.log1p(-math.exp(-value))


def boundary_combination(x, shift):
    return (
        log_complement_exp(2.0 * (3.0 + shift) * x)
        + 2.0 * log_complement_exp(2.0 * (2.0 + shift) * x)
        - 2.0 * log_complement_exp(2.0 * (1.0 + shift) * x)
        - log_complement_exp(2.0 * (5.0 + shift) * x)
    )


def determinant_cmi(length, margin):
    hopping, edge = lattice_parameters(margin)
    lower = length * edge

    def integrand(x):
        return math.sinh(x / length) * boundary_combination(x, 1.0 / length)

    value, _ = quad(integrand, lower, math.inf, epsabs=1e-16)
    return 4.0 * hopping * value / length


def scaled_fixed_margin_ratio(length, margin):
    _, edge = lattice_parameters(margin)

    def integrand(y):
        decay = edge + y / (length + 1)
        x = length * decay
        # At every fixed-margin check x is large enough to use the leading
        # determinant-series factor plus a rigorously bounded short tail.
        rate = math.exp(-2.0 * (length + 1) * decay)
        series = 0.0
        for k in range(1, 11):
            u = math.exp(-2.0 * k * x)
            series += rate ** (k - 1) * (1.0 - u) ** 2 * (u * u + 2.0 * u + 2.0) / k
        return math.sinh(decay) / math.sinh(edge) * math.exp(-2.0 * y) * series

    value, _ = quad(integrand, 0.0, 100.0, epsabs=1e-13)
    return value


def check_exact_lattice():
    errors = []
    for margin, length in [(0.0, 4), (0.0, 50), (0.002, 16), (0.01, 16), (0.05, 6)]:
        hopping, _ = lattice_parameters(margin)
        covariance = np.eye(5 * length) / 2.0
        neighbor = np.arange(5 * length - 1)
        covariance[neighbor, neighbor + 1] = -hopping
        covariance[neighbor + 1, neighbor] = -hopping
        a = list(range(2 * length, 3 * length))
        b = list(range(length, 2 * length)) + list(range(3 * length, 4 * length))
        c = list(range(length)) + list(range(4 * length, 5 * length))
        direct = covariance_cmi(covariance, a, b, c)
        interval = (
            interval_entropy(3 * length, margin)
            + 2.0 * interval_entropy(2 * length, margin)
            - 2.0 * interval_entropy(length, margin)
            - interval_entropy(5 * length, margin)
        )
        determinant = determinant_cmi(length, margin)
        np.testing.assert_allclose([interval, determinant], direct, rtol=1e-8, atol=1e-12)
        errors.extend([abs(interval - direct), abs(determinant - direct)])
    return max(errors)


def check_crossover():
    fixed_ratios = [scaled_fixed_margin_ratio(160, margin) for margin in (0.002, 0.01, 0.05)]
    np.testing.assert_allclose(fixed_ratios, 1.0, rtol=0.04, atol=0.0)

    zero_value, _ = quad(lambda x: x * boundary_combination(x, 0.0), 0.0, math.inf)
    np.testing.assert_allclose(zero_value, zeta(3) * 643.0 / 1800.0, rtol=1e-9)

    joint_ratios = []
    length = 160
    for scale in (0.0, 0.5, 2.0):
        margin = scale**2 / (4.0 * length**2 + 2.0 * scale**2)
        target, _ = quad(lambda x: x * boundary_combination(x, 0.0), scale, math.inf)
        joint_ratios.append(length**2 * determinant_cmi(length, margin) / target)
    np.testing.assert_allclose(joint_ratios, 1.0, rtol=0.04, atol=0.0)
    return fixed_ratios, joint_ratios


def check_local_preparation():
    sites = 8
    bond_covariance = np.zeros((2 * sites, 2 * sites))
    retained = np.zeros((sites, 2 * sites))
    for site in range(sites):
        bond_modes = [2 * site + 1, (2 * site + 2) % (2 * sites)]
        bond_covariance[np.ix_(bond_modes, bond_modes)] = [[0.5, -0.5], [-0.5, 0.5]]
        retained[site, 2 * site : 2 * site + 2] = 1.0 / math.sqrt(2.0)

    mixed = retained @ bond_covariance @ retained.T
    margin = 0.09
    hopping, _ = lattice_parameters(margin)
    output = np.eye(sites) / 2.0 + (1.0 - 2.0 * margin) * (mixed - np.eye(sites) / 2.0)
    expected = np.eye(sites) / 2.0
    for site in range(sites):
        neighbor = (site + 1) % sites
        expected[site, neighbor] = -hopping
        expected[neighbor, site] = -hopping
    np.testing.assert_allclose(output, expected, atol=3e-16, rtol=0.0)
    return np.max(np.abs(output - expected))


def logdet(matrix):
    return np.linalg.slogdet(matrix)[1]


def inverse_square_root(matrix):
    values, basis = np.linalg.eigh(matrix)
    return (basis / np.sqrt(values)) @ basis.conj().T


def check_resolvent_reduction():
    rng = np.random.default_rng(821)
    num_modes = 19
    points = np.arange(num_modes)
    distances = np.abs(points[:, None] - points[None, :])
    raw = (rng.normal(size=distances.shape) + 1j * rng.normal(size=distances.shape))
    local = (raw + raw.conj().T) * np.exp(-0.7 * distances)
    delta = 0.07
    identity = np.eye(num_modes)
    covariance = identity / 2.0 + (0.5 - delta) * local / np.linalg.norm(local, ord=2)
    mu = 0.35
    row_weights = np.abs(covariance) * np.exp(mu * distances)
    j0 = np.max(np.sum(row_weights, axis=1))
    j2 = np.max(np.sum(row_weights * distances**2, axis=1))
    eta = min(mu, math.sqrt(delta / j2))

    a, c = [0, 16], [6, 8, 10]
    distance_to_a = np.min(distances[:, a], axis=1)
    r = np.min(distance_to_a[c])
    errors = []
    for b in ([], [1, 3, 7, 17], list(set(points).difference(a, c))):
        abc = a + b + c
        a_index = list(range(len(a)))
        c_index = list(range(len(a) + len(b), len(abc)))
        for h in (covariance, identity - covariance):
            for t in (0.0001, 0.3, 1.0, 10.0, 1e3):
                ht = h + t * identity
                direct = (
                    logdet(ht[np.ix_(a + b, a + b)])
                    + logdet(ht[np.ix_(b + c, b + c)])
                    - logdet(ht[np.ix_(b, b)])
                    - logdet(ht[np.ix_(abc, abc)])
                )
                compressed = ht[np.ix_(abc, abc)]
                resolvent = np.linalg.inv(compressed)
                y = (
                    inverse_square_root(resolvent[np.ix_(c_index, c_index)])
                    @ resolvent[np.ix_(c_index, a_index)]
                    @ inverse_square_root(resolvent[np.ix_(a_index, a_index)])
                )
                reduced = -logdet(np.eye(len(a)) - y.conj().T @ y)
                np.testing.assert_allclose(reduced, direct, rtol=0.0, atol=2e-13)
                errors.append(abs(reduced - direct))

                weights = np.exp(eta * distance_to_a[abc])
                weighted = weights[:, None] * compressed / weights[None, :]
                hermitian_part = (weighted + weighted.conj().T) / 2.0
                if np.linalg.eigvalsh(hermitian_part)[0] < t + delta / 2.0 - 1e-12:
                    raise AssertionError("Weighted resolvent lost its positive margin")
                y_bound = 2.0 * (j0 + 0.5) * math.exp(-eta * r) / (t + delta / 2.0)
                if np.linalg.norm(y, ord=2) > y_bound:
                    raise AssertionError("Normalized endpoint block exceeded its locality bound")
    return max(errors)


def main():
    determinant_error = check_exact_lattice()
    fixed, joint = check_crossover()
    preparation_error = check_local_preparation()
    resolvent_error = check_resolvent_reduction()
    print(f"Maximum entropy/determinant difference: {determinant_error:.3g}")
    print(f"Maximum complementary-minor difference: {resolvent_error:.3g}")
    print(f"Maximum local preparation covariance difference: {preparation_error:.3g}")
    print("Fixed-margin asymptotic ratios:", " ".join(f"{ratio:.5f}" for ratio in fixed))
    print("Joint crossover ratios:", " ".join(f"{ratio:.5f}" for ratio in joint))


if __name__ == "__main__":
    main()

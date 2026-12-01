"""Check the exponent arithmetic in the roadmap. Python 3, standard library."""
from fractions import Fraction as F

HALF = F(1, 2)


def choose_exponents(beta, max_epsilon, loss):
    if beta <= HALF or max_epsilon <= 0 or loss <= 0:
        raise ValueError("Require beta > 1/2, a positive epsilon ceiling, and positive loss.")
    theta = HALF + min(beta - HALF, HALF) / 2
    # Keep half of the available exponent margin in reserve.
    epsilon = min(max_epsilon / 2, (theta - HALF) / (2 * loss))
    exponent = HALF + loss * epsilon
    assert 0 < epsilon < max_epsilon
    assert HALF < exponent < theta < beta and theta < 1
    return theta, epsilon, exponent


if __name__ == "__main__":
    print("beta  epsilon_ceiling  loss  theta  epsilon  actual_exponent")
    for beta, ceiling, loss in [(F(51, 100), F(1, 50), 9),
                                (F(3, 5), F(1, 50), 9),
                                (F(3, 5), F(1, 10000), 9),
                                (F(5, 4), F(1, 50), 9)]:
        print(beta, ceiling, loss, *choose_exponents(beta, ceiling, loss))

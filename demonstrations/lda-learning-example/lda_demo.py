"""A reproducible, synthetic illustration of two-class LDA."""

import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.model_selection import train_test_split


def make_data(means, covariance, seed, n_per_class=160):
    rng = np.random.default_rng(seed)
    groups = [rng.multivariate_normal(mean, covariance, size=n_per_class)
              for mean in means]
    return np.vstack(groups), np.repeat([0, 1], n_per_class)


def pooled_covariance(x, y):
    """Unbiased within-class covariance (for two or more classes)."""
    centered = np.vstack([x[y == c] - x[y == c].mean(axis=0)
                          for c in np.unique(y)])
    return centered.T @ centered / (len(y) - len(np.unique(y)))


def unit_vector(v):
    return v / np.linalg.norm(v)


def analyse(x, y, seed=17):
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.3, random_state=seed, stratify=y
    )
    means = np.vstack([x_train[y_train == c].mean(axis=0) for c in [0, 1]])
    cov = pooled_covariance(x_train, y_train)
    direction = unit_vector(np.linalg.solve(cov, means[1] - means[0]))
    model = LinearDiscriminantAnalysis(solver="lsqr")
    model.fit(x_train, y_train)
    return {
        "means": means,
        "covariance": cov,
        "direction": direction,
        "model_direction": unit_vector(model.coef_[0]),
        "accuracy": model.score(x_test, y_test),
        "test_n": len(y_test),
    }


def run_example(title, means, cov, seed):
    x, y = make_data(means, cov, seed)
    result = analyse(x, y)
    print(f"\n{title}")
    for key, value in result.items():
        print(f"{key}: {value}")
    return result


if __name__ == "__main__":
    np.set_printoptions(precision=3, suppress=True)
    run_example("Synthetic protein distances", [[3, 5], [4.5, 5.5]],
                [[1.0, 0.75], [0.75, 1.0]], 42)
    run_example("Synthetic manufactured parts (new fit)", [[10, 20], [11, 22]],
                [[1.2, -0.5], [-0.5, 1.6]], 91)

#!/usr/bin/env python3
"""Seeded matched-panel GMV shrinkage experiment; no external data."""
import argparse
import csv
import time
from pathlib import Path
import numpy as np


def weights(cov):
    z = np.linalg.solve(cov, np.ones(cov.shape[0]))
    w = z / np.sum(z)
    if not np.isfinite(w).all() or not np.isclose(w.sum(), 1.0, atol=1e-10):
        raise AssertionError('Invalid budget-one weights')
    return w


def run():
    rng = np.random.default_rng(20261210)
    p, repetitions = 20, 100
    b = np.linspace(.5, 1.5, p)
    equal = np.ones(p) / p
    rows = []
    for rho in (0.0, 0.5):
        sigma = (1-rho)*np.eye(p) + rho*np.outer(b, b)
        chol = np.linalg.cholesky(sigma)
        oracle_w = weights(sigma)
        oracle = float(oracle_w @ sigma @ oracle_w)
        for n in (25, 100, 500):
            sample_risks, shrink_risks = [], []
            for _ in range(repetitions):
                x = rng.standard_normal((n, p)) @ chol.T
                sample = np.cov(x, rowvar=False, ddof=1)
                shrink = .75*sample + .25*np.diag(np.diag(sample))
                ws, wh = weights(sample), weights(shrink)
                vs, vh = float(ws @ sigma @ ws), float(wh @ sigma @ wh)
                if min(vs, vh) < oracle - 1e-10:
                    raise AssertionError('Portfolio variance below oracle')
                sample_risks.append(vs)
                shrink_risks.append(vh)
            sample_risks, shrink_risks = np.array(sample_risks), np.array(shrink_risks)
            delta = shrink_risks - sample_risks
            mean = float(delta.mean())
            halfwidth = 1.96*float(delta.std(ddof=1))/np.sqrt(repetitions)
            rows.append(dict(rho=rho, n=n, p=p, replications=repetitions,
                             sample_mean_variance=float(sample_risks.mean()),
                             shrink_mean_variance=float(shrink_risks.mean()),
                             equal_weight_variance=float(equal @ sigma @ equal),
                             paired_mean_difference=mean,
                             mc95_low=mean-halfwidth, mc95_high=mean+halfwidth,
                             shrink_win_fraction=float(np.mean(delta < 0)),
                             oracle_variance=oracle))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results.csv'))
    args = parser.parse_args()
    started = time.perf_counter()
    rows = run()
    path = args.output
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(f'Wrote {len(rows)} settings to {path}')
    print(f'NumPy {np.__version__}; elapsed_seconds={time.perf_counter()-started:.6f}')


if __name__ == '__main__':
    main()

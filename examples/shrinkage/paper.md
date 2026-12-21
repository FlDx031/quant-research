# Fixed covariance shrinkage helps when samples are short, but not always

**Question.** Does shrinking sample covariances 25% toward their diagonal reduce the true forward variance of a global minimum-variance portfolio? In this simulation it did in five of six settings, but increased risk when a heterogeneous common factor was present and the training sample was long.

**Design.** For 20 assets, let the population covariance be Σ = (1−ρ)I + ρbbᵀ, with loadings evenly spaced from 0.5 to 1.5 and ρ ∈ {0, 0.5}. For each of six (ρ, n) settings, draw 100 independent Gaussian training panels with n ∈ {25, 100, 500}, using seed 20261210. Fit both estimators to the same panel: the demeaned sample covariance S, and C = 0.75S + 0.25diag(S), where diag(S) denotes its diagonal matrix. For A = S or C, solve Az = 1 and set w = z/(1ᵀz), allowing short positions and requiring weights to sum to one. Evaluate wᵀΣw in the population, not on the training panel. The known Σ is used for simulation and evaluation, never to fit or tune the weights. Compare with equal weights without fitting.

| ρ | n | Sample variance | Shrunk variance | Equal weight | Paired Δ [95% MC interval] | Shrunk wins |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 25 | 0.33867 | 0.07644 | 0.05000 | −0.26224 [−0.33069, −0.19378] | 100% |
| 0 | 100 | 0.06259 | 0.05652 | 0.05000 | −0.00607 [−0.00656, −0.00559] | 100% |
| 0 | 500 | 0.05215 | 0.05125 | 0.05000 | −0.00089 [−0.00097, −0.00082] | 100% |
| 0.5 | 25 | 1.20723 | 0.29084 | 0.52500 | −0.91639 [−1.07957, −0.75321] | 100% |
| 0.5 | 100 | 0.25198 | 0.22985 | 0.52500 | −0.02213 [−0.02523, −0.01903] | 89% |
| 0.5 | 500 | 0.20853 | 0.21489 | 0.52500 | +0.00636 [+0.00565, +0.00707] | 4% |

Values are per-draw return variances in squared simulated units. Δ is shrink minus sample, paired within panels. Intervals use ±1.96 sample standard errors of the paired differences and are pointwise Monte Carlo intervals, not a simultaneous guarantee or uncertainty about markets. Wins count strictly lower variance.

**Interpretation.** With 25 observations for 20 assets, estimation noise can dominate the portfolio weights. Shrinkage reduced mean variance by 77% without the factor and 76% with it. With 500 observations and a factor, shrinkage instead raised mean variance by 3.1%, consistent with weakening correlations that were useful to the optimizer. At ρ = 0 equal weights are the population optimum and beat both estimated portfolios, so "better than sample" is not "best." At ρ = 0.5 the factor loadings vary, so equal weights are not the optimum.

**Limits and reproduction.** This compares realized population risk of fitted weights, not the calibration of a covariance forecast or trading performance. There is one fixed shrinkage intensity, one Gaussian family, no costs, and no regime shifts. Run `python experiment.py` from this folder (NumPy 2.3.5 used for the pilot).

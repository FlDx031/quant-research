# Example brief: fixed covariance shrinkage

When does fixed 25% diagonal shrinkage lower out-of-sample risk of an
unconstrained global minimum-variance portfolio?

Use seeded Gaussian synthetic data only. Compare the sample estimator, fixed
25% shrinkage toward its diagonal, and equal-weight portfolios. Use 20 assets,
two factor strengths (0, 0.5), 25/100/500 training observations, and 100 paired
replications per setting. The true covariance is for simulation and evaluation,
not fitting. Report mean true variance, paired differences, pointwise 95%
Monte Carlo intervals and the fraction of trials won. The coefficient on the
factor is not a universal pairwise correlation. Don't generalize to real returns.

`experiment.py`, `expected.csv` and `paper.md` are the reference reproduction.
When testing the agents afresh, ask them not to inspect the reference code or
results until after the first independent run, and write to a new folder.

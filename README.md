# Quantitative Research

A small framework for reproducible quantitative research: define the experiment,
implement it, and independently check the results.

## Reproduce the example

Use Python 3.11 or later in a virtual environment.

```sh
python -m pip install -r requirements.txt
python examples/shrinkage/experiment.py
python -m unittest discover -s tests -v
```

The [example](examples/shrinkage/paper.md) compares covariance estimators for a
minimum-variance portfolio on synthetic data. Fixed shrinkage reduced mean
variance in five of six settings, but increased it by about 3.1% with a common
factor and 500 training observations. This is not a trading performance claim.

## Run a new study

Start with a short brief. The researcher specifies the hypothesis, baseline and
evaluation. The developer implements that specification and records how to rerun
it. The reviewer independently checks the implementation and results. Write the
final note from the reviewed results.

See [the workflow](AGENTS.md) and [example brief](examples/shrinkage/brief.md).
The example needs no credentials or market data. The optional project-local
agent definitions are separate from the Python experiment.

# Agentic Quantitative Research Framework

Run a reproducible quantitative study with **three subagents**: one designs the experiment, one implements it, and one independently checks the results.

| Subagent | Responsibility |
| --- | --- |
| [Quant researcher](.codex/agents/quant_researcher.toml) | Defines the hypothesis, baseline, data assumptions, and evaluation before results are produced. |
| [Quant developer](.codex/agents/quant_developer.toml) | Implements the agreed specification, runs tests, and records how to reproduce the experiment. |
| [Quant reviewer](.codex/agents/quant_reviewer.toml) | Independently reruns the experiment and checks for errors, leakage, and unsupported claims. |

The main session coordinates the handoffs and writes the final research note from the reviewed results. See [the workflow](AGENTS.md) for the details.

## Run a study

Open this repository as a workspace in a client that supports project-local subagents. Start with a brief, or try the [included brief](examples/shrinkage/brief.md):

> Use `$quant-research` to run `examples/shrinkage/brief.md`. Use `quant_researcher` to define the experiment, `quant_developer` to implement it, and `quant_reviewer` to rerun and check it independently. Write the research note from the verified results.

## Reproduce the example without agents

The sample experiment compares covariance estimators for a minimum-variance portfolio on synthetic data. Fixed shrinkage reduced mean variance in five of six settings, but increased it by about 3.1% with a common factor and 500 training observations. See the [research note](examples/shrinkage/paper.md). This is not a trading performance claim.

Use Python 3.11 or later in a virtual environment. No credentials or market data are needed.

```sh
python -m pip install -r requirements.txt
python examples/shrinkage/experiment.py
python -m unittest discover -s tests -v
```

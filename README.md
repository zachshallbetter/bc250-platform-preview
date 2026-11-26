# BC-250 Platform Enablement

This contributor preview provides an offline model of the ASRock AMD BC-250’s power and fan state transitions. You can run all three examples without a board or firmware image.

## Run the preview

From the repository root, use Python 3.12 and a POSIX shell.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python tools/sim_experiment.py experiments/examples/nominal-boot.json
python tools/sim_experiment.py experiments/examples/fan-tach-loss.json
python tools/sim_experiment.py experiments/examples/power-good-timeout.json
```

The JSON output reports the modeled events, assertions, and a trace hash. The two fault scenarios succeed when the model detects the fault and shuts down.

## What the demo covers

The `ready` event marks the end of the synthetic power and fan sequence. Stock firmware execution, memory training, and GPU initialization are separate research milestones. See [simulation notes](docs/SIMULATION.md) and [contributing](CONTRIBUTING.md).

Original preview code and fixtures are available under [Apache-2.0](LICENSE). The demo installs jsonschema separately. Its upstream license applies to that dependency.

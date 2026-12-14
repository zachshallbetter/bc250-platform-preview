# BC-250 Platform Enablement

> **Archived.** This preview is no longer maintained. All BC-250 research, tools and the simulator below now live in [zachshallbetter/bc250-platform](https://github.com/zachshallbetter/bc250-platform). Open issues and discussions there.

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

Run `python -m unittest discover -s tests -v` to check the expected outcome and compare repeat runs for all three scenarios.

## What the demo covers

The `ready` event marks the end of the synthetic power and fan sequence. Stock firmware execution, memory training, and GPU initialization are separate research milestones. See [simulation notes](docs/SIMULATION.md) and [contributing](CONTRIBUTING.md).

See the [roadmap](docs/ROADMAP.md) for the next milestones and the evidence each one needs. Use the [Wiki](https://github.com/zachshallbetter/bc250-platform-preview/wiki) for orientation and [Discussions](https://github.com/zachshallbetter/bc250-platform-preview/discussions) for questions and research ideas.

Original preview code and fixtures are available under [Apache-2.0](LICENSE). The demo installs jsonschema separately. Its upstream license applies to that dependency.

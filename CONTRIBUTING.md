# Contributing

Run the three examples in the [README](README.md). Contributions can add a reproducible fixture, improve the explanation of an existing result, or make the runner easier to use.

Before submitting a change, run `python -m unittest discover -s tests -v` from the repository root.

For a bug, include the scenario, exact command, Python version, expected result, and actual result. If you share a board observation, include the board revision, BIOS version if available, and whether you measured a cold or warm boot. Identify which results were measured and which came from a model.

Use Issues for reproducible bugs and Discussions for questions, early research ideas, or results. Keep raw firmware, private captures, keys, serial numbers, and credentials out of submissions. Use the [private reporting route](SECURITY.md) for vulnerabilities.

The [issue forms](https://github.com/zachshallbetter/bc250-platform-preview/issues/new/choose) cover preview bugs and reproducible board observations. The [roadmap](docs/ROADMAP.md) describes the evidence needed for each milestone.

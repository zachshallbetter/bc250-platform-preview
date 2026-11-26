# Roadmap

The public preview ships an offline power and fan model with three repeatable scenarios. Contributions can start with the [quickstart](../README.md#run-the-preview), even without a BC-250.

| Milestone | Status | Evidence needed |
| --- | --- | --- |
| Synthetic power and fan scenarios | Available | The nominal run reaches model readiness. Fan tach loss and power-good timeout each trigger modeled shutdown. The test suite checks repeatability and the expected final event. |
| Board identity and Linux baseline | Open | Report the board and BIOS revisions where known, PCI identity, kernel, Mesa or other driver versions, and a reproducible graphics or compute test result. Record whether the system started from a cold boot or a restart. |
| Early boot validation | Research | Pair a flash digest with a reset-aligned SPI capture on the same board. To claim emulator agreement, show the matched transaction range and the first divergence or missing event. |
| Later boot and graphics behavior | Research | Record separate evidence for loader handoff, memory training, x86 boot, and GPU initialization. A Linux application or shader test on a working board is a separate compatibility result. |

If you have a board, the first useful public result is a versioned Linux baseline or a minimal graphics test. If you do not, run the [preview checks](../CONTRIBUTING.md) and report a result someone else can reproduce. Use the [board observation form](https://github.com/zachshallbetter/bc250-platform-preview/issues/new/choose) for findings that can be investigated and [Discussions](https://github.com/zachshallbetter/bc250-platform-preview/discussions) for open questions.

# Synthetic power and fan model

The runner consumes one of three JSON manifests and emits an ordered sequence of modeled events.

| Scenario | Expected result |
| --- | --- |
| Nominal boot | The model sees power-good and fan tach, then reaches ready. |
| Fan tach loss | The model detects a missing tach signal and enters shutdown. |
| Power-good timeout | The model detects the missing power-good signal and enters shutdown. |

Ticks are virtual. The model has no timing or electrical calibration. The reported trace SHA-256 lets you compare event sequences between runs with the same inputs. The result describes the fixture’s behavior and should be cited as synthetic evidence.

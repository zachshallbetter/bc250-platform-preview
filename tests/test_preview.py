import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = (
    ("nominal-boot.json", "nominal_boot", "boot", "ready"),
    ("fan-tach-loss.json", "fan_tach_loss", "safety", "shutdown_modeled"),
    ("power-good-timeout.json", "power_good_timeout", "safety", "shutdown_modeled"),
)


class PreviewTests(unittest.TestCase):
    def test_examples_are_deterministic_and_reach_expected_outcomes(self):
        for fixture, scenario, subsystem, event in SCENARIOS:
            with self.subTest(scenario=scenario):
                command = [
                    sys.executable,
                    "tools/sim_experiment.py",
                    f"experiments/examples/{fixture}",
                ]
                first_run = subprocess.check_output(command, cwd=ROOT, timeout=10)
                second_run = subprocess.check_output(command, cwd=ROOT, timeout=10)
                self.assertEqual(first_run, second_run)

                report = json.loads(first_run)
                self.assertEqual(report["scenario"], scenario)
                self.assertEqual(report["classification"]["origin"], "synthetic_model")
                self.assertTrue(report["success"])
                self.assertFalse(report["missing_assertions"])
                self.assertIn("no_hardware_writes", report["assertions"])
                last_event = report["events"][-1]
                self.assertEqual(last_event["subsystem"], subsystem)
                self.assertEqual(last_event["event"], event)

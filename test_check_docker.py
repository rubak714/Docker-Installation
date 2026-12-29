import subprocess
import unittest
from unittest.mock import patch

from check_docker import probe, report


class Checks(unittest.TestCase):
    def test_missing_cli_stops_early(self):
        self.assertEqual(report(lambda args: "missing"), {"CLI": "missing"})

    def test_engine_failure_does_not_hide_plugins(self):
        def simulate(args):
            return "unavailable" if args[0] == "version" else "ok"

        self.assertEqual(report(simulate), {
            "CLI": "ok", "Engine": "unavailable", "Compose": "ok", "Buildx": "ok"
        })

    @patch("check_docker.subprocess.run", side_effect=subprocess.TimeoutExpired("docker", 10))
    def test_timeout(self, _run):
        self.assertEqual(probe(["version"]), "timeout")

    @patch("check_docker.subprocess.run")
    def test_read_only_commands(self, run):
        run.return_value.returncode = 0
        self.assertEqual(list(report().values()), ["ok"] * 4)
        self.assertEqual([call.args[0] for call in run.call_args_list], [
            ["docker", "--version"], ["docker", "version", "--format", "{{.Server.Version}}"],
            ["docker", "compose", "version"], ["docker", "buildx", "version"]
        ])

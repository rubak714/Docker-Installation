"""Read-only checks for a learning VM. Never install or start anything."""

import subprocess
import sys


def probe(args):
    try:
        result = subprocess.run(
            ["docker", *args], capture_output=True, text=True, timeout=10
        )
    except FileNotFoundError:
        return "missing"
    except subprocess.TimeoutExpired:
        return "timeout"
    except OSError:
        return "unavailable"
    return "ok" if result.returncode == 0 else "unavailable"


def report(run=probe):
    results = {"CLI": run(["--version"])}
    if results["CLI"] == "ok":
        results["Engine"] = run(["version", "--format", "{{.Server.Version}}"])
        results["Compose"] = run(["compose", "version"])
        results["Buildx"] = run(["buildx", "version"])
    return results


def main():
    checks = report()
    for name, result in checks.items():
        print(f"{name:8} {result}")
    return int(any(status != "ok" for status in checks.values()))


if __name__ == "__main__":
    sys.exit(main())

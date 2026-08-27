import uuid
import json

from system_info import collect_system_info
from config import AGENT_NAME, AGENT_VERSION


def generate_agent_id():
    return str(uuid.uuid4())


def build_agent_report():
    report = collect_system_info()

    report["agent"] = {
        "name": AGENT_NAME,
        "version": AGENT_VERSION,
        "agent_id": generate_agent_id()
    }

    return report


def display_report(report):
    print("=" * 60)
    print("Spyware Simulation - Safe Telemetry Agent")
    print("=" * 60)

    print(json.dumps(report, indent=4))

    print("=" * 60)


def main():
    report = build_agent_report()
    display_report(report)


if __name__ == "__main__":
    main()
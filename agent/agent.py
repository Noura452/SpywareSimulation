import uuid
import json
import os
import logging
import requests

from system_info import collect_system_info
from config import (
    AGENT_NAME,
    AGENT_VERSION,
    C2_URL,
    REQUEST_TIMEOUT
)


# =========================================================
# Paths
# =========================================================

BASE_DIR = os.path.dirname(__file__)

AGENT_ID_FILE = os.path.join(
    BASE_DIR,
    "agent_id.txt"
)

LOG_FILE = os.path.join(
    BASE_DIR,
    "..",
    "logs",
    "agent.log"
)


# =========================================================
# Logging Setup
# =========================================================

def setup_logging():
    """
    Configure local logging for the safe telemetry agent.
    """

    log_directory = os.path.dirname(LOG_FILE)

    os.makedirs(
        log_directory,
        exist_ok=True
    )

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


# =========================================================
# Agent ID
# =========================================================

def get_agent_id():

    if os.path.exists(AGENT_ID_FILE):

        with open(
            AGENT_ID_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read().strip()

    agent_id = str(uuid.uuid4())

    with open(
        AGENT_ID_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(agent_id)

    return agent_id


# =========================================================
# Build Telemetry Report
# =========================================================

def build_agent_report():

    report = collect_system_info()

    report["agent"] = {
        "name": AGENT_NAME,
        "version": AGENT_VERSION,
        "agent_id": get_agent_id()
    }

    return report


# =========================================================
# Display Telemetry
# =========================================================

def display_report(report):

    print("=" * 60)

    print(
        "Spyware Simulation - Safe Telemetry Agent"
    )

    print("=" * 60)

    print(
        json.dumps(
            report,
            indent=4
        )
    )

    print("=" * 60)


# =========================================================
# Send Telemetry to Local C2
# =========================================================

def send_report(report):

    try:

        response = requests.post(
            C2_URL,
            json=report,
            timeout=REQUEST_TIMEOUT
        )

        if response.status_code == 201:

            print(
                "[+] Telemetry sent successfully"
            )

            logging.info(
                "Telemetry sent successfully to local C2"
            )

            return True

        print(
            f"[-] Server returned HTTP "
            f"{response.status_code}"
        )

        logging.warning(
            "C2 returned HTTP %s",
            response.status_code
        )

        return False

    except requests.Timeout:

        print(
            "[-] C2 request timed out"
        )

        logging.error(
            "C2 request timed out"
        )

        return False

    except requests.ConnectionError:

        print(
            "[-] Could not connect to local C2"
        )

        logging.error(
            "Could not connect to local C2"
        )

        return False

    except requests.RequestException as error:

        print(
            f"[-] C2 request failed: "
            f"{error}"
        )

        logging.error(
            "C2 request failed: %s",
            error
        )

        return False


# =========================================================
# Main
# =========================================================

def main():

    setup_logging()

    logging.info(
        "Agent started"
    )

    report = build_agent_report()

    logging.info(
        "System telemetry collected successfully"
    )

    display_report(report)

    send_report(report)

    logging.info(
        "Agent finished"
    )


if __name__ == "__main__":
    main()
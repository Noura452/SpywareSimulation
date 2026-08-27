import os

from flask import (
    Flask,
    request,
    jsonify,
    render_template
)

from database import (
    initialize_database,
    save_telemetry,
    get_all_telemetry,
    get_dashboard_records,
    get_agent_count,
    get_last_connection
)


# =========================================================
# Paths
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

TEMPLATE_DIR = os.path.join(
    BASE_DIR,
    "dashboard",
    "templates"
)

STATIC_DIR = os.path.join(
    BASE_DIR,
    "dashboard",
    "static"
)


# =========================================================
# Flask Application
# =========================================================

app = Flask(
    __name__,
    template_folder=TEMPLATE_DIR,
    static_folder=STATIC_DIR
)


# =========================================================
# Dashboard
# =========================================================

@app.route("/", methods=["GET"])
def dashboard():

    records = get_dashboard_records()

    agent_count = get_agent_count()

    last_connection = get_last_connection()

    total_records = len(records)

    latest = records[0] if records else None

    return render_template(
        "index.html",
        records=records,
        agent_count=agent_count,
        total_records=total_records,
        last_connection=last_connection,
        latest=latest
    )


# =========================================================
# Health Check
# =========================================================

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "online",
        "service": "Local C2 Simulation"
    }), 200


# =========================================================
# Receive Telemetry
# =========================================================

@app.route("/api/telemetry", methods=["POST"])
def receive_telemetry():

    data = request.get_json(
        silent=True
    )

    # -----------------------------------------------------
    # Validate incoming JSON
    # -----------------------------------------------------

    if not data:

        return jsonify({
            "status": "error",
            "message": "No telemetry data received"
        }), 400

    required_fields = [
        "hostname",
        "username",
        "operating_system"
    ]

    for field in required_fields:

        if field not in data:

            return jsonify({
                "status": "error",
                "message": f"Missing field: {field}"
            }), 400


    # -----------------------------------------------------
    # Store telemetry
    # -----------------------------------------------------

    try:

        record_id = save_telemetry(
            data
        )

    except Exception as error:

        app.logger.error(
            "Failed to store telemetry: %s",
            error
        )

        return jsonify({
            "status": "error",
            "message": "Failed to store telemetry"
        }), 500


    # -----------------------------------------------------
    # Success response
    # -----------------------------------------------------

    app.logger.info(
        "Telemetry received from %s",
        data.get("hostname")
    )

    return jsonify({
        "status": "success",
        "message": "Telemetry stored",
        "record_id": record_id
    }), 201


# =========================================================
# View Stored Telemetry
# =========================================================

@app.route("/api/telemetry", methods=["GET"])
def view_telemetry():

    try:

        records = get_all_telemetry()

        return jsonify(
            records
        ), 200

    except Exception as error:

        app.logger.error(
            "Failed to read telemetry: %s",
            error
        )

        return jsonify({
            "status": "error",
            "message": "Failed to read telemetry"
        }), 500


# =========================================================
# Start Server
# =========================================================

if __name__ == "__main__":

    initialize_database()

    print("=" * 60)

    print(
        " Spyware Simulation - Local C2 Server"
    )

    print("=" * 60)

    print(
        "[+] Local C2 database initialized"
    )

    print(
        "[+] Dashboard: "
        "http://127.0.0.1:5000"
    )

    print(
        "[+] Health API: "
        "http://127.0.0.1:5000/health"
    )

    print(
        "[+] Telemetry API: "
        "http://127.0.0.1:5000/api/telemetry"
    )

    print("=" * 60)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
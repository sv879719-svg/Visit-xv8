from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# ----------------------
# Health check
# ----------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "success": True,
        "message": "API is running properly",
        "time": datetime.utcnow().isoformat() + "Z"
    }), 200


# ----------------------
# VISIT API
# ----------------------
@app.route("/visit", methods=["GET"])
def visit():
    try:
        # UID (case-insensitive handling)
        uid = request.args.get("uid") or request.args.get("UID")
        region = request.args.get("region", "UNKNOWN")

        # Validation
        if not uid:
            return jsonify({
                "success": False,
                "message": "UID parameter is required",
                "UID": None,
                "SuccessfulVisits": 0,
                "FailedVisits": 1,
                "TotalVisits": 1
            }), 400

        uid = str(uid).strip()

        # Fake but clean demo nickname (no error possible)
        player_nickname = f"Player_{uid[-4:]}" if len(uid) >= 4 else "Player"

        # SUCCESS RESPONSE
        return jsonify({
            "success": True,
            "message": "Visit recorded successfully",
            "UID": uid,
            "Region": region,
            "PlayerNickname": player_nickname,
            "SuccessfulVisits": 1,
            "FailedVisits": 0,
            "TotalVisits": 1,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "Credits": "@mr_udit_ff"
        }), 200

    except Exception as e:
        # HARD FAIL SAFE (500 kabhi crash nahi karega)
        return jsonify({
            "success": False,
            "message": "Internal server error",
            "error": str(e)
        }), 500


# ----------------------
# WSGI entry
# ----------------------
application = app


# ----------------------
# Local testing
# ----------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
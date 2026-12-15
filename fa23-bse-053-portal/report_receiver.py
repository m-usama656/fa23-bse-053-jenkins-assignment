import json, os
from datetime import datetime
from flask import Flask, request

app = Flask(__name__)
os.makedirs("received_reports", exist_ok=True)

@app.route("/report", methods=["POST"])
def report():
    data = request.get_json(force=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    for path in (f"received_reports/report-{stamp}.json", "received_reports/latest.json"):
        with open(path, "w") as f:
            json.dump(data, f, indent=2)
    print(f"[{stamp}] RECEIVED build #{data.get('build_number')} "
          f"passed={data.get('passed')} failed={data.get('failed')}", flush=True)
    return {"status": "received"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

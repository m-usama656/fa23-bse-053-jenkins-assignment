import json, os, re
from flask import Flask, request, render_template_string

app = Flask(__name__)
app.config["DATA_FILE"] = os.environ.get("DATA_FILE", "submissions.json")

URL_RE = re.compile(r"^https?://[^\s/$.?#][^\s]*$", re.I)

PAGE = """
<!doctype html><title>Assignment Submission Portal</title>
<h1>Assignment Submission Portal</h1>
{% if error %}<p style="color:red">{{ error }}</p>{% endif %}
{% if ok %}<p style="color:green">{{ ok }}</p>{% endif %}
<form method="post">
  Name: <input name="name"><br>
  Registration No: <input name="reg_no"><br>
  Assignment Title: <input name="title"><br>
  Submission URL: <input name="url"><br>
  <button type="submit">Submit</button>
</form>
<h2>Saved Submissions</h2>
<ul>{% for s in subs %}<li>{{ s.name }} | {{ s.reg_no }} | {{ s.title }} | {{ s.url }}</li>{% endfor %}</ul>
"""

def load():
    try:
        with open(app.config["DATA_FILE"]) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def validate(d):
    for field in ("name", "reg_no", "title", "url"):
        if not d.get(field, "").strip():
            return f"{field} is required"
    if not URL_RE.match(d["url"].strip()):
        return "Invalid submission URL"
    return None

@app.route("/", methods=["GET", "POST"])
def index():
    error = ok = None
    status = 200
    if request.method == "POST":
        data = {k: request.form.get(k, "") for k in ("name", "reg_no", "title", "url")}
        error = validate(data)
        if error:
            status = 400
        else:
            subs = load()
            subs.append({k: v.strip() for k, v in data.items()})
            with open(app.config["DATA_FILE"], "w") as f:
                json.dump(subs, f, indent=2)
            ok = "Submission saved successfully"
    return render_template_string(PAGE, subs=load(), error=error, ok=ok), status

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

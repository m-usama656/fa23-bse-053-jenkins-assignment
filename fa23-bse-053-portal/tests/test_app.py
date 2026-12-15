import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import pytest
from app import app

@pytest.fixture
def client(tmp_path):
    app.config["DATA_FILE"] = str(tmp_path / "subs.json")
    app.config["TESTING"] = True
    return app.test_client()

def saved(client):
    p = app.config["DATA_FILE"]
    return json.load(open(p)) if os.path.exists(p) else []

def test_valid_submission_saved(client):
    r = client.post("/", data={"name": "Usama", "reg_no": "FA23-BSE-053",
                               "title": "Assignment 3", "url": "https://github.com/usama/repo"})
    assert r.status_code == 200
    assert len(saved(client)) == 1

def test_missing_reg_no_rejected(client):
    r = client.post("/", data={"name": "Usama", "reg_no": "",
                               "title": "Assignment 3", "url": "https://github.com/usama/repo"})
    assert r.status_code == 400
    assert len(saved(client)) == 0

def test_invalid_url_rejected_not_saved(client):
    r = client.post("/", data={"name": "Usama", "reg_no": "FA23-BSE-053",
                               "title": "Assignment 3", "url": "not-a-url"})
    assert r.status_code == 400
    assert len(saved(client)) == 0

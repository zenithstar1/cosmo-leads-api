from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

PAGE_ID = os.environ.get("PAGE_ID")
ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN")

GRAPH_URL = "https://graph.facebook.com/v19.0"

def get_all_form_ids():
    url = f"{GRAPH_URL}/{PAGE_ID}/leadgen_forms?access_token={ACCESS_TOKEN}"
    result = requests.get(url).json()
    forms = result.get("data", [])
    return forms

def get_leads_for_form(form_id):
    url = f"{GRAPH_URL}/{form_id}/leads?access_token={ACCESS_TOKEN}"
    result = requests.get(url).json()
    return result.get("data", [])

@app.route("/all_leads", methods=["GET"])
def all_leads():
    forms = get_all_form_ids()
    output = []

    for form in forms:
        form_id = form["id"]
        form_name = form.get("name", "")

        leads = get_leads_for_form(form_id)

        output.append({
            "form_id": form_id,
            "form_name": form_name,
            "lead_count": len(leads),
            "leads": leads
        })

    return jsonify({
        "total_forms": len(forms),
        "forms": output
    })

@app.route("/")
def home():
    return jsonify({"message": "Cosmo Lead API is running!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)

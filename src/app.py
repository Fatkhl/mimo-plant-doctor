"""
Flask web application for MiMo Plant Doctor.
"""

import asyncio
import os
from flask import Flask, render_template, request, jsonify
from src.core.engine import PlantDoctorEngine
from src.utils.helpers import categorize_symptoms, severity_emoji, format_diagnosis

app = Flask(__name__, template_folder="src/templates")
engine = PlantDoctorEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/diagnose", methods=["POST"])
def diagnose():
    data = request.get_json()
    if not data or "symptoms" not in data:
        return jsonify({"error": "Please describe plant symptoms"}), 400

    symptoms = data["symptoms"]
    if isinstance(symptoms, str):
        symptoms = [s.strip() for s in symptoms.split(",") if s.strip()]

    loop = asyncio.new_event_loop()
    try:
        result = loop.run_until_complete(engine.process({
            "plant": data.get("plant", ""),
            "symptoms": symptoms,
            "environment": data.get("environment", "outdoor"),
            "soil_type": data.get("soil_type", ""),
            "sunlight": data.get("sunlight", "full sun"),
            "water_frequency": data.get("water_frequency", ""),
        }))
    finally:
        loop.close()

    result["categorized_symptoms"] = categorize_symptoms(symptoms)
    return jsonify(result)


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "service": "mimo-plant-doctor"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)

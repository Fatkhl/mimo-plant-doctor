"""
PlantDoctorEngine — AI Plant Disease Detector powered by MiMo V2.5

Analyzes plant symptoms to diagnose diseases, recommend treatments,
and provide seasonal care and prevention advice.
"""

import os
import json
import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field, asdict

import requests

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are an expert botanist and plant disease specialist AI.

Given information about a plant and its symptoms, provide:

1. DIAGNOSIS: Most likely disease(s) or condition(s) with confidence level
2. CAUSE: What causes this condition (fungus, bacteria, pest, nutrient deficiency, etc.)
3. TREATMENT: Step-by-step treatment plan including:
   - Immediate actions
   - Organic remedies
   - Chemical treatments if needed
   - Timeline for recovery
4. PREVENTION: How to prevent this in the future
5. WATERING GUIDE: Recommended watering schedule for this plant
6. SEASONAL CARE: Current season care tips
7. SEVERITY: How serious is this (low/medium/high/critical)

Respond in structured JSON:
{
  "diagnosis": [{"condition": "...", "confidence": "high/medium/low", "cause": "..."}],
  "treatment": {
    "immediate_actions": ["action 1", "action 2"],
    "organic_remedies": ["remedy 1", "remedy 2"],
    "chemical_treatments": ["treatment 1"],
    "recovery_timeline": "2-4 weeks"
  },
  "prevention": ["tip 1", "tip 2"],
  "watering_schedule": "...",
  "seasonal_care": "...",
  "severity": "low/medium/high/critical",
  "general_plant_care": "...",
  "disclaimer": "This is for educational purposes. Consult a local nursery for hands-on advice."
}
"""

# Common plant diseases
DISEASE_DB = {
    "powdery_mildew": {"cause": "fungus", "plants": ["squash", "cucumber", "roses"], "symptoms": ["white powdery coating", "yellowing leaves"]},
    "blight": {"cause": "fungus/bacteria", "plants": ["tomato", "potato"], "symptoms": ["dark spots", "wilting", "rotting"]},
    "root_rot": {"cause": "fungus", "plants": ["all"], "symptoms": ["wilting", "yellow leaves", "mushy roots"]},
    "aphid_infestation": {"cause": "pest", "plants": ["all"], "symptoms": ["curled leaves", "sticky residue", "stunted growth"]},
    "nitrogen_deficiency": {"cause": "nutrient", "plants": ["all"], "symptoms": ["yellowing lower leaves", "stunted growth"]},
}


@dataclass
class PlantInput:
    plant: str = ""
    symptoms: List[str] = field(default_factory=list)
    environment: str = "outdoor"
    soil_type: str = ""
    sunlight: str = "full sun"
    water_frequency: str = ""
    season: str = "current"
    plant_age: str = ""


class PlantDoctorEngine:
    """AI-powered plant disease diagnosis engine using MiMo V2.5."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("MIMO_API_KEY", "")
        self.api_url = os.environ.get("MIMO_API_URL", "https://api.xiaomi.com/v1/chat/completions")
        self.model = os.environ.get("MIMO_MODEL", "MiMo-V2.5")

    def _build_user_prompt(self, data: PlantInput) -> str:
        prompt = f"Plant: {data.plant or 'Unknown species'}\n"
        prompt += f"Symptoms: {', '.join(data.symptoms)}\n"
        prompt += f"Environment: {data.environment}\n"
        if data.soil_type: prompt += f"Soil: {data.soil_type}\n"
        prompt += f"Sunlight: {data.sunlight}\n"
        if data.water_frequency: prompt += f"Watering: {data.water_frequency}\n"
        if data.plant_age: prompt += f"Plant Age: {data.plant_age}\n"
        prompt += "\nPlease diagnose and provide treatment recommendations."
        return prompt

    def _parse_response(self, raw: str) -> Dict[str, Any]:
        try:
            json_start = raw.find('{')
            json_end = raw.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                return json.loads(raw[json_start:json_end])
        except (json.JSONDecodeError, AttributeError):
            pass
        return {"diagnosis": [{"condition": "Analysis unavailable", "confidence": "low"}],
                "treatment": {"immediate_actions": ["Review symptoms manually"]},
                "prevention": [], "severity": "medium", "raw": raw[:500]}

    def _generate_fallback(self, data: PlantInput) -> str:
        return json.dumps({
            "diagnosis": [{"condition": "Requires manual diagnosis", "confidence": "low", "cause": "API unavailable"}],
            "treatment": {"immediate_actions": ["Remove affected leaves", "Improve air circulation", "Adjust watering"]},
            "prevention": ["Monitor plant regularly", "Ensure proper drainage", "Water at base of plant"],
            "watering_schedule": "Water when top inch of soil is dry",
            "severity": "medium",
            "disclaimer": "Fallback response. Consult a local nursery for expert advice."
        })

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        data = PlantInput(
            plant=input_data.get("plant", ""),
            symptoms=input_data.get("symptoms", []),
            environment=input_data.get("environment", "outdoor"),
            soil_type=input_data.get("soil_type", ""),
            sunlight=input_data.get("sunlight", "full sun"),
            water_frequency=input_data.get("water_frequency", ""),
            season=input_data.get("season", "current"),
            plant_age=input_data.get("plant_age", ""),
        )

        if not data.symptoms:
            return {"error": "Please describe the plant symptoms"}

        user_prompt = self._build_user_prompt(data)

        try:
            response = requests.post(
                self.api_url,
                headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
                json={"model": self.model, "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ], "temperature": 0.3, "max_tokens": 2000},
                timeout=30,
            )
            response.raise_for_status()
            raw_content = response.json()["choices"][0]["message"]["content"]
        except requests.RequestException as e:
            logger.error("MiMo API call failed: %s", e)
            raw_content = self._generate_fallback(data)

        result = self._parse_response(raw_content)
        result["plant"] = data.plant
        result["symptoms"] = data.symptoms
        return result

"""
Utility functions for Plant Doctor.
"""

from typing import List, Dict


SYMPTOM_CATEGORIES = {
    "leaf_issues": ["yellow leaves", "brown spots", "wilting", "curling", "holes", "powdery", "discoloration"],
    "root_issues": ["mushy roots", "root rot", "brown roots", "foul smell"],
    "growth_issues": ["stunted growth", "leggy", "drooping", "no flowers"],
    "pest_issues": ["aphids", "spider mites", "whiteflies", "scale", "mealybugs"],
}

SEASONS = ["spring", "summer", "fall", "autumn", "winter"]


def categorize_symptoms(symptoms: List[str]) -> Dict[str, List[str]]:
    categorized = {cat: [] for cat in SYMPTOM_CATEGORIES}
    for symptom in symptoms:
        s = symptom.lower()
        for cat, keywords in SYMPTOM_CATEGORIES.items():
            if any(kw in s for kw in keywords):
                categorized[cat].append(symptom)
    return {k: v for k, v in categorized.items() if v}


def get_seasonal_tips(season: str) -> List[str]:
    tips = {
        "spring": ["Start fertilizing", "Prune dead growth", "Check for early pests"],
        "summer": ["Water deeply", "Provide shade if needed", "Monitor for heat stress"],
        "fall": ["Reduce watering", "Clean up fallen leaves", "Prepare for dormancy"],
        "winter": ["Protect from frost", "Water sparingly", "Avoid fertilizing"],
    }
    return tips.get(season.lower(), tips["spring"])


def severity_emoji(severity: str) -> str:
    return {"low": "🟢", "medium": "🟡", "high": "🟠", "critical": "🔴"}.get(severity, "⚪")


def format_diagnosis(d: Dict) -> str:
    return f"🔍 {d.get('condition', 'Unknown')} (Confidence: {d.get('confidence', 'N/A')})\n   Cause: {d.get('cause', 'Unknown')}"


def format_watering_schedule(schedule: str) -> str:
    return f"💧 Watering: {schedule}"

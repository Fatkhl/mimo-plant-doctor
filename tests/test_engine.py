"""
Tests for PlantDoctorEngine.
"""

import pytest
from src.core.engine import PlantDoctorEngine
from src.utils.helpers import categorize_symptoms, severity_emoji, get_seasonal_tips


class TestPlantDoctorEngine:
    def setup_method(self):
        self.engine = PlantDoctorEngine(api_key="test-key")

    def test_build_prompt(self):
        from src.core.engine import PlantInput
        data = PlantInput(plant="tomato", symptoms=["yellow leaves", "wilting"], environment="outdoor")
        prompt = self.engine._build_user_prompt(data)
        assert "tomato" in prompt
        assert "yellow leaves" in prompt

    def test_parse_response(self):
        raw = '{"diagnosis": [{"condition": "Blight", "confidence": "high", "cause": "fungus"}], "treatment": {"immediate_actions": ["Remove leaves"]}, "prevention": ["Prune regularly"], "severity": "high"}'
        result = self.engine._parse_response(raw)
        assert len(result["diagnosis"]) == 1
        assert result["severity"] == "high"

    def test_fallback(self):
        from src.core.engine import PlantInput
        data = PlantInput(symptoms=["wilting"])
        raw = self.engine._generate_fallback(data)
        assert "diagnosis" in raw


class TestHelpers:
    def test_categorize_symptoms(self):
        result = categorize_symptoms(["yellow leaves", "aphids", "wilting"])
        assert "leaf_issues" in result
        assert "pest_issues" in result

    def test_severity_emoji(self):
        assert severity_emoji("low") == "🟢"
        assert severity_emoji("critical") == "🔴"

    def test_seasonal_tips(self):
        tips = get_seasonal_tips("summer")
        assert len(tips) > 0
        assert any("water" in t.lower() for t in tips)

# 🌱 MiMo Plant Doctor

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![MiMo](https://img.shields.io/badge/AI-MiMo%20V2.5-orange)
![Flask](https://img.shields.io/badge/Web-Flask%203.0-red)

> 🌿 AI-powered Plant Disease Detector — describe plant symptoms, get diagnosis, treatment plans, and prevention tips.

## 🚀 Quick Start

```bash
git clone https://github.com/Fatkhl/mimo-plant-doctor.git
cd mimo-plant-doctor
pip install -r requirements.txt
export MIMO_API_KEY="your-api-key"
python -m src.app
```

## 📖 Usage

```python
from src.core.engine import PlantDoctorEngine
engine = PlantDoctorEngine()
result = await engine.process({"plant": "tomato", "symptoms": ["yellow leaves", "wilting"]})
```

## ⚙️ Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `MIMO_API_KEY` | MiMo API Key | — |
| `PORT` | Server port | 5000 |

## 📄 License

MIT License

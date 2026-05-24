"""Demo for MiMo Plant Doctor."""
import asyncio
from src.core.engine import PlantDoctorEngine

async def main():
    print("🌱 MiMo Plant Doctor — Demo")
    engine = PlantDoctorEngine(api_key="demo-key")
    result = await engine.process({"plant": "tomato", "symptoms": ["yellow leaves", "brown spots", "wilting"]})
    print(f"Diagnosis: {result.get('diagnosis', [])}")
    print(f"Severity: {result.get('severity', 'N/A')}")

if __name__ == "__main__":
    asyncio.run(main())

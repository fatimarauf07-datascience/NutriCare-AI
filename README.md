# NutriCare AI
### An Intelligent Health-Aware Diet Planning Agent

A Python + Streamlit university project prototype. It runs locally and does not require an API key.

## Features
- Patient profile collection
- BMI and approximate energy estimation
- Transparent rule-based agent workflow
- Allergy, preference, dislike and budget filtering
- 1–7 day meal-plan draft using Pakistani and international foods
- Approximate calorie and macronutrient summaries
- Safety flags for reported medical conditions
- Nutrition Q&A assistant
- Local patient records and downloadable text reports

## Requirements
- Windows 10/11
- Python 3.10 or newer
- Internet connection for the initial package installation

## Run on Windows (VS Code)
1. Extract `NutriCare_AI.zip`.
2. Open the extracted `NutriCare_AI` folder in VS Code.
3. Open Terminal → New Terminal.
4. Confirm terminal is in the project folder. If not, run:
   `cd path\to\NutriCare_AI`
5. Create a virtual environment:
   `py -m venv .venv`
6. Activate it:
   `.venv\Scripts\activate`
7. Install only the required packages:
   `python -m pip install -r requirements.txt`
8. Start the app:
   `python -m streamlit run app.py`
9. Open the local address shown in the terminal (usually http://localhost:8501).

If `py` does not work, try `python` instead.

## Project structure
- `app.py` — Streamlit interface and pages
- `agent.py` — agent workflow, calculations, safety screening and chat logic
- `foods.py` — illustrative local food nutrition dataset
- `storage.py` — local JSON records
- `report.py` — report generation
- `data/` — created automatically for local records

## How the agent works
1. Collects and validates profile fields through the interface.
2. Screens for conditions and age-related safety flags.
3. Calculates BMI and approximate energy requirements.
4. Filters the sample food dataset for stated preferences and exclusions.
5. Generates a structured meal-plan draft and nutrition summary.
6. Saves the profile and allows report export.

## Important academic / safety limitation
This project is an educational prototype, not a medical device. The included food values are approximate sample values, not a verified clinical database. It must not be used to diagnose or treat disease. For diabetes, kidney disease, pregnancy, heart disease, eating-disorder history, minors, allergies or medication-related concerns, a qualified healthcare professional must review recommendations. The prototype deliberately does not generate disease-specific therapeutic diets.

## Suggested presentation
Explain that NutriCare AI is a decision-support assistant. It automates intake, calculations, food filtering, draft plan generation and reporting. The nutritionist remains responsible for clinical assessment and approval.

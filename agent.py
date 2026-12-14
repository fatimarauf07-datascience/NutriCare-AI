import math
import re
from foods import FOOD_DATABASE

class NutriCareAgent:
    """Transparent, rule-based multi-step nutrition assistant for an academic prototype."""
    def __init__(self):
        self.foods = FOOD_DATABASE

    def bmi(self, weight, height_cm):
        h = height_cm / 100
        return round(weight / (h*h), 1)

    def bmi_category(self, bmi):
        if bmi < 18.5: return "Below standard range"
        if bmi < 25: return "Standard range"
        if bmi < 30: return "Above standard range"
        return "High BMI range"

    def energy_estimate(self, p):
        # Mifflin-St Jeor estimate; sex-neutral fallback when not specified.
        w, h, age = p["weight_kg"], p["height_cm"], p["age"]
        if p["sex"] == "Male": bmr = 10*w + 6.25*h - 5*age + 5
        elif p["sex"] == "Female": bmr = 10*w + 6.25*h - 5*age - 161
        else: bmr = 10*w + 6.25*h - 5*age - 78
        factor = {"Sedentary":1.2,"Light":1.375,"Moderate":1.55,"Very active":1.725}[p["activity"]]
        estimate = bmr * factor
        # Avoid aggressive goal-based calorie changes in an educational tool.
        return int(round(estimate / 50) * 50)

    def safety_screen(self, p):
        flags, risk = [], "low"
        conditions = set(p.get("conditions", []))
        if "None" in conditions: conditions.remove("None")
        sensitive = {"Diabetes","High blood pressure","High cholesterol","Kidney disease","Heart disease","Pregnancy","Eating disorder history"}
        if conditions & sensitive:
            risk = "caution"
            flags.append("A reported medical condition is present. A qualified clinician/dietitian should review nutrition advice.")
        if "Kidney disease" in conditions:
            risk = "high"
            flags.append("Kidney disease can require individualized limits for protein, potassium, phosphorus, sodium and fluids. No kidney-specific plan is generated.")
        if "Pregnancy" in conditions:
            risk = "high"
            flags.append("Pregnancy has changing nutritional needs. Obtain prenatal nutrition guidance from a healthcare professional.")
        if "Eating disorder history" in conditions:
            risk = "high"
            flags.append("Eating-disorder history requires sensitive, individualized professional support. Avoid weight-loss targets.")
        if p["age"] < 18:
            risk = "high"
            flags.append("For people under 18, growth needs make adult calorie/BMI rules inappropriate. Professional pediatric guidance is required.")
        if p["age"] >= 65:
            if risk == "low": risk = "caution"
            flags.append("Older adults may have specific nutrition and medication needs; consider professional review.")
        if p["goal"] == "Weight loss" and p["age"] < 18:
            flags.append("Weight-loss planning is disabled for minors.")
        if not flags:
            flags.append("No listed high-risk condition was reported. This basic screen is not medical clearance.")
        return risk, flags

    def _eligible_foods(self, p):
        allergies = [x.strip().lower() for x in p.get("allergies","").split(",") if x.strip()]
        dislikes = [x.strip().lower() for x in p.get("dislikes","").split(",") if x.strip()]
        conditions = set(p.get("conditions",[]))
        results = []
        for f in self.foods:
            name = f["name"].lower()
            tags = " ".join(f.get("tags",[])).lower()
            if any(a in name or a in tags for a in allergies): continue
            if any(d in name for d in dislikes): continue
            if p["diet"] in ("Vegetarian","Vegan") and not f.get("vegetarian",False): continue
            if p["diet"] == "Vegan" and not f.get("vegan",False): continue
            if p["diet"] == "Pescatarian" and not (f.get("vegetarian",False) or "fish" in tags): continue
            if p["budget"] == "Economical" and f.get("budget","Moderate") == "Flexible": continue
            # General caution filters, not disease-specific prescriptions.
            if "High blood pressure" in conditions and f.get("high_sodium",False): continue
            if "High cholesterol" in conditions and f.get("high_saturated_fat",False): continue
            results.append(f)
        return results

    def generate_plan(self, p):
        bmi = self.bmi(p["weight_kg"],p["height_cm"])
        risk, flags = self.safety_screen(p)
        calories = self.energy_estimate(p)
        reasoning = [
            "Validated the submitted profile and calculated BMI from height and weight.",
            "Estimated daily energy needs using an established equation and reported activity level.",
            "Applied food preference, allergy, dislike and budget filters to the demonstration food list.",
            "Checked reported conditions for safety flags; this prototype does not prescribe disease-specific diets."
        ]
        eligible = self._eligible_foods(p)
        if len(eligible) < 8:
            eligible = [f for f in self.foods if f.get("vegetarian",False)]
            reasoning.append("The selected filters were restrictive; a broader vegetarian fallback list was used. Check every item manually.")
        slots = [("Breakfast",["breakfast"]),("Lunch",["lunch"]),("Snack",["snack"]),("Dinner",["dinner"])]
        meal_plan, daily_totals = [], []
        for d in range(p["days"]):
            meals, totals = [], {"calories":0,"protein":0,"carbs":0,"fat":0,"fiber":0}
            for j,(slot, tags) in enumerate(slots):
                candidates = [f for f in eligible if f["slot"] == slot]
                if not candidates: candidates = eligible
                food = candidates[(d*2+j) % len(candidates)]
                meals.append({"meal":slot,"food":food["name"]+" ("+food["serving"]+")",
                              "calories":food["calories"],"protein":food["protein"],"carbs":food["carbs"],
                              "fat":food["fat"],"fiber":food["fiber"]})
                for k in totals: totals[k] += food[k]
            meal_plan.append({"day":f"Day {d+1}","meals":meals})
            daily_totals.append({"Day":f"Day {d+1}","Calories (kcal)":totals["calories"],"Protein (g)":totals["protein"],
                                 "Carbs (g)":totals["carbs"],"Fat (g)":totals["fat"],"Fiber (g)":totals["fiber"]})
        return {"bmi":bmi,"bmi_category":self.bmi_category(bmi),"calories":calories,
                "risk_level":risk,"safety_flags":flags,"reasoning":reasoning,
                "meal_plan":meal_plan,"daily_totals":daily_totals}

    def chat_response(self, question, profile=None):
        q = question.lower()
        if any(x in q for x in ["kidney","pregnan","diabetes","insulin","blood pressure","hypertension","heart disease","eating disorder"]):
            return ("This topic can require individualized medical nutrition care. I can explain general nutrition concepts, "
                    "but I cannot prescribe a disease-specific diet or adjust medication. Please consult a qualified doctor "
                    "or registered dietitian who can review medical history, medicines and lab results.")
        if "bmi" in q and profile:
            value = self.bmi(profile["weight_kg"],profile["height_cm"])
            return f"Using the profile currently in this session, the calculated BMI is {value}. BMI is a screening measure, not a diagnosis, and has limitations."
        if any(x in q for x in ["protein","carbohydrate","carbs","fat","fiber","fibre"]):
            return ("Protein supports tissue growth and repair; carbohydrates are an important energy source; fats help with energy "
                    "storage and absorption of fat-soluble vitamins; and fiber supports digestive health. Individual needs vary.")
        if any(x in q for x in ["water","hydration"]):
            return "Hydration needs vary with climate, activity, health and medicines. Drink regularly and follow clinician guidance if you have a fluid restriction."
        if any(x in q for x in ["weight loss","lose weight","calorie deficit"]):
            return ("Sustainable weight management generally focuses on balanced meals, suitable portions, activity, sleep and consistency. "
                    "Avoid extreme restriction. A dietitian can help set a safe target based on your circumstances.")
        if any(x in q for x in ["calorie","calories","energy"]):
            return "Calories are a measure of food energy. Needs depend on age, body size, activity, health and life stage. App estimates are approximate."
        if any(x in q for x in ["allergy","allergic"]):
            return "A food allergy can be serious. Avoid the confirmed allergen and cross-contact; verify packaged-food labels. Seek medical advice for allergy management."
        return ("I can help with general nutrition education, food groups, balanced meal ideas, hydration, portion awareness and explaining this project. "
                "For diagnosis or medical diets, please involve a qualified healthcare professional.")

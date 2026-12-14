def build_report(profile, result):
    lines = [
        "NUTRICARE AI — EDUCATIONAL PATIENT SUMMARY",
        "="*48,
        f"Patient / Demo ID: {profile.get('name')}",
        f"Age: {profile.get('age')} | Height: {profile.get('height_cm')} cm | Weight: {profile.get('weight_kg')} kg",
        f"Goal: {profile.get('goal')} | Activity: {profile.get('activity')}",
        f"Reported conditions: {', '.join(profile.get('conditions',[])) or 'Not reported'}",
        f"BMI estimate: {result.get('bmi')} ({result.get('bmi_category')})",
        f"Estimated energy: {result.get('calories')} kcal/day",
        f"Safety level: {result.get('risk_level')}",
        "", "SAFETY FLAGS"
    ]
    lines += ["- "+x for x in result.get("safety_flags",[])]
    lines += ["", "MEAL PLAN (ILLUSTRATIVE DRAFT)"]
    for day in result.get("meal_plan",[]):
        lines.append(day["day"])
        for meal in day["meals"]:
            lines.append(f"  {meal['meal']}: {meal['food']} — {meal['calories']} kcal")
    lines += ["", "IMPORTANT: This is an educational software output, not a diagnosis or medical prescription.",
              "A qualified clinician/dietitian must review any plan involving medical conditions."]
    return "\n".join(lines)

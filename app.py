import streamlit as st
from agent import NutriCareAgent
from storage import save_profile, load_profiles, save_chat, load_chat
from report import build_report
from datetime import date
import pandas as pd

st.set_page_config(page_title="NutriCare AI", page_icon="🥗", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(135deg,#f4fbf7 0%,#f8fafc 55%,#eef7f4 100%);}
h1,h2,h3 {font-family:'Manrope',sans-serif;color:#123b32;}
.hero {padding:28px 30px;border-radius:22px;background:linear-gradient(115deg,#123f35,#1e7963);color:white;margin-bottom:18px;box-shadow:0 12px 35px #164b3c20;}
.hero h1 {color:white;font-size:2.25rem;margin:0;}
.hero p {color:#d9f2e8;margin:8px 0 0 0;font-size:1rem;}
.metric-card {background:white;border:1px solid #e1eee8;border-radius:16px;padding:16px 18px;box-shadow:0 5px 18px #123b3208;}
.metric-label {color:#648078;font-size:.82rem;font-weight:600;}
.metric-value {font-size:1.55rem;color:#164c3e;font-weight:800;font-family:'Manrope';}
.soft-note {background:#fff8e7;border-left:4px solid #e7aa36;padding:12px 15px;border-radius:8px;color:#654b18;}
.good-note {background:#eaf7f0;border-left:4px solid #29966b;padding:12px 15px;border-radius:8px;color:#205d46;}
section[data-testid="stSidebar"] {background:#103b32;}
section[data-testid="stSidebar"] * {color:#f2fff8 !important;}
.stButton>button {border-radius:11px;font-weight:700;border:0;background:#176b55;color:white;padding:.55rem 1rem;}
.stButton>button:hover {background:#0f503f;color:white;}
div[data-testid="stForm"] {background:white;padding:18px;border-radius:16px;border:1px solid #e1eee8;}
</style>
""", unsafe_allow_html=True)

agent = NutriCareAgent()

with st.sidebar:
    st.markdown("## 🥗 NutriCare AI")
    st.caption("Intelligent Health-Aware Diet Planning Agent")
    page = st.radio("NAVIGATION", ["Overview", "Create diet plan", "AI nutrition assistant", "Food nutrition explorer", "Patient records", "About & safety"])
    st.divider()
    st.caption("Academic prototype • Python")
    st.caption("Works locally; no API key required.")

st.markdown('<div class="hero"><h1>NutriCare AI</h1><p>Your intelligent nutrition companion — personalized, practical and safety-aware.</p></div>', unsafe_allow_html=True)

if page == "Overview":
    st.subheader("Welcome to smarter nutrition planning")
    st.write("NutriCare AI collects a user's health profile, checks for safety flags, analyzes food preferences and creates a practical meal-plan draft featuring familiar Pakistani and international foods.")
    c1,c2,c3 = st.columns(3)
    for col, label, value in [(c1,"Personalized planning","Profile-based"),(c2,"Food knowledge","Local + global"),(c3,"Safety first","Human review")]:
        with col: st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>',unsafe_allow_html=True)
    st.write("")
    st.subheader("What the agent can do")
    cols = st.columns(2)
    features = [
        ("🧾","Health profile intake","Collect age, measurements, goals, activity, conditions, allergies and preferences."),
        ("🧠","Rule-based reasoning","Apply transparent nutrition rules and flag situations needing professional review."),
        ("🍽️","Meal-plan generation","Build a 1–7 day meal-plan draft using foods from the built-in database."),
        ("📊","Nutrition estimates","Estimate calories, protein, carbohydrates, fat and fiber."),
        ("💬","Conversational help","Answer common nutrition questions and explain recommendations."),
        ("📁","Patient records","Save profiles locally and export a summary report.")
    ]
    for i,(icon,title,desc) in enumerate(features):
        with cols[i%2]:
            st.markdown(f'<div class="metric-card" style="margin:6px 0 12px"><h3>{icon} {title}</h3><p style="color:#59746b">{desc}</p></div>',unsafe_allow_html=True)
    st.markdown('<div class="soft-note"><b>Important:</b> This is an educational university prototype, not a medical device or substitute for a registered dietitian/doctor. It does not diagnose, treat, or prescribe diets for disease.</div>',unsafe_allow_html=True)

elif page == "Create diet plan":
    st.subheader("Build a personalized nutrition profile")
    st.write("Complete the profile. The agent will screen for safety concerns before generating a general meal-plan draft.")
    with st.form("profile_form"):
        a,b,c = st.columns(3)
        with a:
            name = st.text_input("Name / patient ID", "Demo Patient")
            age = st.number_input("Age (years)", 13, 100, 25)
            sex = st.selectbox("Sex used for calorie estimate", ["Female","Male","Prefer not to say"])
            height = st.number_input("Height (cm)", 100.0, 230.0, 165.0, 0.5)
        with b:
            weight = st.number_input("Current weight (kg)", 25.0, 300.0, 70.0, 0.5)
            goal = st.selectbox("Main goal", ["Healthy eating","Weight management","Weight gain","Weight loss","Maintain weight"])
            activity = st.selectbox("Activity level", ["Sedentary","Light","Moderate","Very active"])
            days = st.slider("Plan duration (days)",1,7,3)
        with c:
            conditions = st.multiselect("Reported health conditions", ["Diabetes","High blood pressure","High cholesterol","Kidney disease","Heart disease","Pregnancy","Eating disorder history","None"])
            allergies = st.text_input("Food allergies (comma separated)", "")
            diet = st.selectbox("Diet preference", ["No preference","Vegetarian","Vegan","Halal","Pescatarian"])
            budget = st.selectbox("Food budget", ["Economical","Moderate","Flexible"])
        dislikes = st.text_input("Foods to avoid / dislikes (comma separated)", "")
        submitted = st.form_submit_button("✨ Analyze profile & generate plan", use_container_width=True)
    if submitted:
        profile = {"name":name,"age":age,"sex":sex,"height_cm":height,"weight_kg":weight,"goal":goal,"activity":activity,
                   "conditions":conditions,"allergies":allergies,"diet":diet,"budget":budget,"dislikes":dislikes,"days":days}
        result = agent.generate_plan(profile)
        st.session_state["last_profile"] = profile
        st.session_state["last_result"] = result
        save_profile(profile, result)
    if "last_result" in st.session_state:
        profile = st.session_state["last_profile"]; result = st.session_state["last_result"]
        st.divider()
        st.subheader(f"Plan draft for {profile['name']}")
        if result["risk_level"] == "high":
            st.error("Professional review required before using a diet plan.")
        elif result["risk_level"] == "caution":
            st.warning("Use this only as general education and obtain clinician/dietitian review.")
        else:
            st.success("No high-risk flag detected by this basic screening. This is not medical clearance.")
        for flag in result["safety_flags"]:
            st.markdown(f"- {flag}")
        m1,m2,m3,m4 = st.columns(4)
        for col,label,val in [(m1,"BMI estimate",result["bmi"]), (m2,"BMI category",result["bmi_category"]), (m3,"Estimated energy",f"{result['calories']} kcal/day"),(m4,"Plan length",f"{profile['days']} days")]:
            with col: st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{val}</div></div>',unsafe_allow_html=True)
        st.caption("BMI is a screening measure only; it is not a diagnosis. Calorie estimates are approximate.")
        st.subheader("Agent reasoning summary")
        for item in result["reasoning"]:
            st.markdown(f"- {item}")
        st.subheader("Suggested meal plan")
        for day in result["meal_plan"]:
            with st.expander(day["day"], expanded=True):
                for meal in day["meals"]:
                    st.markdown(f"**{meal['meal']}** — {meal['food']}")
                    st.caption(f"Estimated: {meal['calories']} kcal • P {meal['protein']}g • C {meal['carbs']}g • F {meal['fat']}g • Fiber {meal['fiber']}g")
        st.subheader("Daily nutrition estimate")
        st.dataframe(pd.DataFrame(result["daily_totals"]),use_container_width=True,hide_index=True)
        st.markdown('<div class="soft-note">Meal plans are illustrative drafts. For diabetes, kidney disease, pregnancy, heart disease, eating-disorder history, minors, or medication-related concerns, do not follow this plan without a qualified clinician/dietitian approving it.</div>',unsafe_allow_html=True)
        st.download_button("⬇️ Download patient report", build_report(profile,result), file_name="NutriCare_patient_report.txt", mime="text/plain")

elif page == "AI nutrition assistant":
    st.subheader("Ask NutriCare")
    st.write("Ask general questions about balanced eating, food groups, hydration, portion awareness or how to use the app.")
    if "chat" not in st.session_state: st.session_state.chat = load_chat()
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]): st.markdown(msg["content"])
    prompt = st.chat_input("Ask a nutrition question...")
    if prompt:
        st.session_state.chat.append({"role":"user","content":prompt})
        answer = agent.chat_response(prompt, st.session_state.get("last_profile"))
        st.session_state.chat.append({"role":"assistant","content":answer})
        save_chat(st.session_state.chat)
        st.rerun()

elif page == "Food nutrition explorer":
    st.subheader("Explore foods")
    foods = agent.foods
    query = st.text_input("Search food", "")
    category = st.selectbox("Category",["All"] + sorted(set(x["category"] for x in foods)))
    filtered = [x for x in foods if (not query or query.lower() in x["name"].lower()) and (category=="All" or x["category"]==category)]
    st.caption("Values are approximate per listed serving. Recipes and preparation methods change nutrition.")
    if filtered:
        df = pd.DataFrame([{"Food":x["name"],"Serving":x["serving"],"Calories":x["calories"],"Protein (g)":x["protein"],"Carbs (g)":x["carbs"],"Fat (g)":x["fat"],"Fiber (g)":x["fiber"],"Category":x["category"]} for x in filtered])
        st.dataframe(df,use_container_width=True,hide_index=True)
    else: st.info("No matching foods found.")

elif page == "Patient records":
    st.subheader("Saved patient records")
    records = load_profiles()
    if not records:
        st.info("No records yet. Generate a plan first.")
    else:
        for i, rec in enumerate(reversed(records)):
            p = rec["profile"]
            with st.expander(f"{p.get('name','Patient')} • {rec.get('saved_at','')}"):
                st.write(f"Goal: {p.get('goal')} | Weight: {p.get('weight_kg')} kg | Conditions: {', '.join(p.get('conditions',[])) or 'Not reported'}")
                st.write("Safety level:", rec["result"].get("risk_level","unknown"))
                st.download_button("Download this record", build_report(p,rec["result"]),file_name=f"NutriCare_record_{i+1}.txt",key=f"rec_{i}")
        st.caption("Records are stored locally in data/patients.json on this computer. Do not enter identifiable real patient data in an academic demo.")

else:
    st.subheader("Project information")
    st.markdown("""
**Project title:** NutriCare AI — An Intelligent Health-Aware Diet Planning Agent

**Technology:** Python, Streamlit, pandas, JSON local storage.

**Agent workflow:**
1. Collect a structured user profile.
2. Validate inputs and screen for risk flags.
3. Calculate basic estimates (BMI and approximate energy needs).
4. Retrieve foods from a small local nutrition dataset.
5. Apply dietary preference, allergy and exclusion filters.
6. Assemble a meal-plan draft and summarize the reasoning.
7. Save the record and export a report.

**Current prototype boundaries**
- No external AI API is required; the reasoning engine is transparent and rule-based.
- The food dataset is a small demonstration dataset, not a complete clinical database.
- Disease-related conditions trigger caution or referral rather than disease-specific treatment plans.
- No diagnosis, medication advice, supplement prescriptions or guaranteed weight outcomes.
- Real deployment would require dietitian validation, a verified nutrition database, privacy/security review and clinical governance.
""")
    st.markdown('<div class="good-note"><b>For your presentation:</b> Explain that the agent automates intake, calculations, food filtering, draft planning and reporting, while the nutritionist remains the decision-maker.</div>',unsafe_allow_html=True)

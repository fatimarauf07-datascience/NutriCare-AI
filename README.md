# NutriCare AI
### An Intelligent Health-Aware Diet Planning Agent

**Project Proposal**

---

## 1. Team Members

| No. | Student Name | ID |
|---|---|---|
| 1 | Fatima Rauf | 027 |
| 2 | Iqra Maqbool | 059 |
| 3 | Tanzeela Nawaz | 039 |

## 2. Project Overview

NutriCare AI is an intelligent, AI-powered diet planning agent designed to provide personalized nutritional recommendations according to users' health conditions, medical history, dietary preferences, and lifestyle.

Unlike traditional diet planning applications that provide general meal suggestions, NutriCare AI collects individual health information, analyzes nutritional requirements, and generates customized diet plans.

The system is designed to support individuals with different health conditions, such as diabetes, high blood pressure, obesity, high cholesterol, and kidney-related diseases.

The agent interacts with users through a conversational interface, asks relevant health-related questions, analyzes their responses, and provides suitable meal recommendations, nutritional information, and food restrictions.

It will also support Pakistani food options, making its recommendations practical and relevant to local eating habits.

## 3. Problem Statement

Many people follow general diet plans without considering their individual health conditions. However, dietary requirements vary depending on a person's medical history, nutritional needs, allergies, lifestyle, and other health factors.

People with chronic diseases often struggle to identify suitable foods, understand nutritional requirements, and maintain a balanced diet.

Existing general diet applications may not provide sufficiently personalized recommendations based on medical conditions.

Therefore, there is a need for an intelligent system that can understand users' health information and provide personalized, health-aware nutritional guidance.

## 4. Proposed Solution

NutriCare AI will provide an intelligent solution through a single AI agent capable of performing multiple nutrition-related tasks.

The agent will:

- Collect users' personal and health information.
- Identify reported medical conditions and dietary restrictions.
- Analyze nutritional requirements using reliable nutrition references and predefined safety rules.
- Generate personalized daily and weekly diet plans.
- Recommend suitable foods according to health conditions.
- Identify foods that may need to be limited or avoided.
- Provide nutritional information, including calories, protein, carbohydrates, fats, and fiber.
- Modify diet plans according to updated user information and preferences.
- Answer users' nutrition-related questions through an AI chatbot.
- Recognize high-risk situations and recommend consultation with qualified healthcare professionals.

## 5. Project Objectives

1. Develop an intelligent AI-based diet planning system.
2. Provide personalized dietary recommendations according to users' health conditions.
3. Improve awareness of healthy eating habits.
4. Support users in understanding the nutritional value of different foods.
5. Provide disease-aware food recommendations using reliable nutritional information.
6. Support Pakistani and international food options.
7. Develop an interactive conversational interface.
8. Maintain user profiles to support personalized recommendations over time.

## 6. Core Features

### 6.1 Health Profile Assessment
The agent collects:
- Age and gender
- Height and weight
- Medical conditions
- Food allergies
- Medication information where relevant
- Physical activity level
- Dietary preferences and restrictions

### 6.2 Disease-Based Diet Planning
Provides health-aware nutritional guidance for conditions such as:
- Diabetes
- High blood pressure
- Obesity
- High cholesterol
- Kidney disease
- Iron deficiency

### 6.3 Personalized Meal Generation
Generates customized meal plans containing:
- Breakfast
- Morning snacks
- Lunch
- Evening snacks
- Dinner

### 6.4 Food Analysis
Provides nutritional information about food items, including:
- Calories
- Protein
- Carbohydrates
- Fats
- Fiber

### 6.5 Food Recommendations and Restrictions
Suggests suitable food choices and identifies foods that may be unsuitable based on the user's medical and nutritional requirements.

### 6.6 Pakistani Food Support
Includes familiar Pakistani meals such as:
- Roti and chapati
- Daal
- Sabzi
- Chicken
- Rice
- Homemade meals

### 6.7 AI Nutrition Chatbot
Allows users to ask questions about:
- Healthy food choices
- Meal alternatives
- Nutritional values
- Food restrictions
- Healthy eating habits

### 6.8 Diet Plan Modification
Allows users to update their health information, preferences, and dietary requirements so the agent can revise recommendations.

### 6.9 User Progress Tracking
Supports tracking of weight, food intake, and progress toward user-defined nutrition goals.

## 7. How the AI Agent Works

The system follows these steps:

1. **User Interaction:** The user starts a conversation with NutriCare AI.
2. **Information Collection:** The agent asks questions about health, lifestyle, and dietary preferences.
3. **Health Assessment:** It analyzes the provided information and identifies relevant dietary considerations.
4. **Nutrition Analysis:** It uses nutrition references and safety rules to determine suitable dietary options.
5. **Diet Plan Generation:** It generates a personalized meal plan.
6. **Recommendations:** It provides nutritional details and food alternatives.
7. **Continuous Interaction:** Users can ask questions and update their profiles to receive revised guidance.

## 8. Technology Stack

| Component | Proposed Technology |
|---|---|
| Programming Language | Python |
| AI Model | Google Gemini API |
| Agent Framework | LangChain |
| Frontend | Streamlit |
| Backend | Python / FastAPI |
| Database | Firebase / SQLite |
| Nutrition Database | USDA FoodData Central |
| Data Processing | Pandas |
| Visualization | Matplotlib |
| Version Control | Git and GitHub |

*The final technology selection may be adjusted during implementation.*

## 9. System Architecture

The project will use a single-agent architecture with different functional components.

**User Interface → Health Profile Collection → AI Agent → Nutrition Knowledge Base and Safety Rules → Personalized Diet Plan → User Feedback**

The AI agent will coordinate the different functions, including health information analysis, nutrition lookup, meal planning, and diet modification.

## 10. Expected Outcomes

At the end of the project, we expect to develop a functional AI-based nutrition assistant that:

- Understands users' health and dietary information.
- Generates personalized meal plans.
- Provides disease-aware nutritional guidance.
- Analyzes the nutritional value of foods.
- Supports Pakistani and international food choices.
- Interacts naturally with users through an AI chatbot.
- Allows users to update their profiles and receive modified recommendations.

## 11. Development Methodology

The project will be developed in the following phases:

| Phase | Activities |
|---|---|
| Phase 1 | Requirement analysis and project planning |
| Phase 2 | Research and collection of nutrition information |
| Phase 3 | Health profile and database development |
| Phase 4 | AI agent integration |
| Phase 5 | Disease-aware diet planning |
| Phase 6 | Frontend development |
| Phase 7 | Testing, validation, and improvements |
| Phase 8 | Final deployment and documentation |

## 12. Safety and Ethical Considerations

NutriCare AI is intended for educational and nutritional guidance purposes. It will not diagnose diseases, prescribe medications, or replace professional medical advice.

Recommendations for users with complex medical conditions will require additional caution and appropriate clinical guidance. The system will avoid making unsafe recommendations when essential health information is missing and will encourage consultation with qualified healthcare professionals.

Users' personal and health information will be handled with appropriate privacy and security measures.

## 13. Conclusion

NutriCare AI aims to make personalized nutrition guidance more accessible through artificial intelligence. By combining health information assessment, nutrition analysis, and intelligent meal planning, the project will provide users with dietary recommendations suited to their individual needs.

The project demonstrates how a single intelligent AI agent can perform multiple interconnected tasks to solve a real-world healthcare and nutrition problem.

---

**Project Name:** NutriCare AI  
**Project Type:** AI Agent / Healthcare and Nutrition  
**Project Level:** Intermediate  
**Team Size:** 3 Members

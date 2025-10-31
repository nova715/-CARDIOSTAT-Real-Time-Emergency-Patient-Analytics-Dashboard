
🫀 CARDIOSTAT: Emergency Patient Analytics Dashboard

CARDIOSTAT is a clinical-grade interactive dashboard designed for emergency and cardiac risk assessment.
It integrates medical domain logic with data science visualizations — built using Streamlit, Plotly, and Pandas — to make patient data interpretation faster, cleaner, and more intuitive.

 FEATURES

	• Interactive Filters:
Filter patients dynamically by age group, gender, smoking status, LDL levels, BP range, and Troponin category.
It instantly refreshes visuals and tables — like a diagnostic lens you can turn.

	•Clinical Key Metrics:
Real-time metrics including:
	•	Average LDL (cholesterol)
	•	Mean Troponin levels (heart injury marker)
	•	Average Blood Pressure
	•	% of Patients with Elevated or Critical Troponin
	•	% of Hypertensive patients
	•	Smoker vs Non-Smoker ratio
	•	Mean age and most common demographic

	•Visualizations:
	•	Bar Graph: LDL category distribution across patients.
	•	Scatter Plot: LDL vs Troponin (core heart stress relation).
	•	Line Charts:
	•	Blood Pressure trend with age.
	•	Cholesterol variation with age.
	•	Troponin levels over age range.
	•	Pie Chart: Smoking vs Non-Smoking distribution.
	•	Heatmap: Correlation matrix across all vital parameters (Age, LDL, BP, Troponin).

	• Medical Domain Insight:
Each visualization reflects a core pathophysiological relationship —
for example, how high LDL may correlate with increased Troponin leakage, or how smokers tend to cluster in the hypertensive zone.

TECH STACK

	•	Python — Core language
	•	l Pandas — Data cleaning and manipulation
	•	Plotly Express — Data visualization
	•	 Streamlit — Dashboard UI framework


DATA SOURCE

This dataset is synthetic / personal-generated, modeled on realistic emergency trends.
No actual patient data was used — purely for research and educational demonstration.

WHY IT MATTERS

It’s a prototype of how AI-driven healthcare could assist clinical judgment.
Instead of flipping through paper charts, imagine doctors glancing at a single panel showing which patient is about to crash, who’s hypertensive, or who’s trending toward heart failure.
It turns raw numbers into early-warning systems.

FOR CONTRIBUTORS

If you’re into:
	•	Health data analytics
	•	Machine learning in medicine
	•	Cloud-integrated clinical dashboards
	•	Medical visualization

…then you’re welcome to join.
Pull requests are open for improvements, visual redesigns, or ML-based risk prediction extensions.

FUTURE ENHANCEMENT

	•	Integration with FHIR / HL7 (real hospital data standards)
	•	ML-based patient risk scoring (Logistic Regression / Decision Trees)
	•	Cloud-hosted API version for real-time hospital feeds
	•	Alert system for critical patients

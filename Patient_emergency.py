
import streamlit as st
import plotly.express as px
import plotly.figure_factory as ff
import pandas as pd
import numpy as np
 # ------------------------- CREATING CSV -----------------------
df = pd.DataFrame([
    ['P001',58,'M',165,100,190,0.72,'Yes',78,112,'21:30','Critical'],
    ['P002',44,'F',150,95,145,0.35,'No',84,97,'22:15','Stable'],
    ['P003',67,'M',172,110,210,0.88,'Yes',81,124,'23:15','Critical'],
    ['P004',36,'F',128,82,115,0.18,'No',65,88,'19:45','Recovered'],
    ['P005',52,'M',160,98,175,0.58,'Yes',72,106,'20:30','Moderate']
    ],columns=['Patient ID','Age','Gender','Systolic BP','Diastolic BP','LDL_mg_dL','Troponin_I_ng_mL','Smoking History','Humidity Percent','HeartRate_BPM','Time of Episode','Outcome'
])
df.drop_duplicates().reset_index(inplace=True) #Handling duplicates
df.fillna(0, inplace=True) #Handling NAN values
           # -----------------  CATEGORIZATION -------------------------
#LDL Categorization
def categorize_ldl(x):
    if x < 100:
        return "Normal"
    elif x < 160:
        return "Borderline"
    else:
        return "High"
#Troponin Categorization
def categorize_troponin(x):
    if x <= 0.04:
        return "Normal"
    elif x <= 0.39:
        return "Elevated"
    else:
        return "Critical"
#BP categorization
def categorize_bp(x): #assume x as systolic
    if x < 120:
        return "Normal"
    elif x <= 140:
        return "Pre-Hypertensive"
    else:
        return "Hypertensive"
    
#age range
def categorize_age(x):
    if x <= 25:
        return "Young"
    elif x <= 45:
        return "Adult"
    elif x <= 65:
        return "Middle-aged"
    else:
        return "Elderly"
#ADDING NEW COLUMNS
df.index = df.index + 1
df['LDL_Category'] = df['LDL_mg_dL'].apply(categorize_ldl)
df['Troponin_Category'] = df['Troponin_I_ng_mL'].apply(categorize_troponin)
df['BP_Category'] = df['Systolic BP'].apply(categorize_bp)
df['Age_Category'] = df['Age'].apply(categorize_age)
#SAVE TO NEW CSV
df.to_csv("Emergency_feed_live.csv", index=False)
print("Data added to 'Emergency_feed_live.csv'✅") 

# ---------------- READ DATA ----------------
df = pd.read_csv("Emergency_feed_live.csv", parse_dates=['Time of Episode'])

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title='Patient Emergency Monitoring Dashboard', layout="wide")
st.title("🫀 CARDIOSTAT: Emergency Patient Analytics Dashboard")
st.write('🩺 A Clinical Insight Platform for Real-Time Cardiac Assessment')

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Filter your Data")

smoking = st.sidebar.multiselect(
    "Select Smoking Status", df['Smoking History'].unique(), default=df['Smoking History'].unique()
)
gender = st.sidebar.multiselect(
    "Select Gender", df['Gender'].unique(), default=df['Gender'].unique()
)
ldl_status = st.sidebar.multiselect(
    "Select LDL Status", df['LDL_Category'].unique(), default=df['LDL_Category'].unique()
)
bp_status = st.sidebar.multiselect(
    "Select BP Status", df['BP_Category'].unique(), default=df['BP_Category'].unique()
)
troponin_status = st.sidebar.multiselect(
    "Select Troponin Status", df['Troponin_Category'].unique(), default=df['Troponin_Category'].unique()
)
age = st.sidebar.multiselect(
    "Select Age Group", df['Age_Category'].unique(), default=df['Age_Category'].unique()
)

# ---------------- FILTERED DATAFRAME ----------------
filtered_df = df[
    (df['Smoking History'].isin(smoking)) &
    (df['Gender'].isin(gender)) &
    (df['LDL_Category'].isin(ldl_status)) &
    (df['BP_Category'].isin(bp_status)) &
    (df['Troponin_Category'].isin(troponin_status)) &
    (df['Age_Category'].isin(age))
]

if filtered_df.empty:
    st.warning("⚠️ No data selected. Please adjust your selections.")
    st.stop()

st.subheader("Filtered Dataframe")
st.dataframe(filtered_df)

# ---------------- KEY METRICS ----------------
avg_ldl = df['LDL_mg_dL'].mean()
avg_troponin = df['Troponin_I_ng_mL'].mean()
avg_bp = df['Systolic BP'].mean()

trp_risk = df[df['Troponin_Category'].isin(['Elevated', 'Critical'])]
percent_trp_risk = (len(trp_risk) / len(df)) * 100

bp_risk = df[df['BP_Category'] == 'Hypertensive']
percent_bp_risk = (len(bp_risk) / len(df)) * 100

avg_age = df['Age'].mean()
most_common_age_group = df['Age_Category'].mode()[0]
st.metric("Average Cholesterol (mg/dL)", round(avg_ldl, 1))
st.metric("Average Troponin (ng/mL)", round(avg_troponin, 2))
st.metric("Average Systolic BP (mmHg)", round(avg_bp, 1))
st.metric("Elevated/Critical Troponin %", f"{percent_trp_risk:.1f}%")
st.metric("Hypertensive %", f"{percent_bp_risk:.1f}%")
st.metric("Average Age", round(avg_age, 1))
st.metric("Most Common Age Group", most_common_age_group)

smoker_ratio = (df['Smoking History'].value_counts(normalize=True) * 100).to_dict()
col1, col2 = st.columns(2)
if "Yes" in smoker_ratio:
    col1.metric("Smoker Ratio", f"{smoker_ratio['Yes']:.1f}%")
else:
    col1.metric("Smoker Ratio", "0%")

if "No" in smoker_ratio:
    col2.metric("Non-Smoker Ratio", f"{smoker_ratio['No']:.1f}%")
else:
    col2.metric("Non-Smoker Ratio", "0%")
    
# ---------------- RELATIONAL METRICS ----------------
st.subheader("Relational Metrics")
st.dataframe(filtered_df[['LDL_mg_dL', 'Troponin_I_ng_mL']].head(), use_container_width=True)
st.dataframe(filtered_df[['Age', 'Systolic BP', 'Diastolic BP']].head(), use_container_width=True)

# ---------------- VISUALIZATIONS ----------------

# BAR CHART
fig_bar = px.bar(filtered_df, x="LDL_Category", y='Patient ID',
                 title="Patients per LDL Category", text="LDL_mg_dL")
st.plotly_chart(fig_bar, use_container_width=True)

# SCATTER
fig_scatter = px.scatter(filtered_df, x="LDL_mg_dL", y="Troponin_I_ng_mL",
                         color="Outcome", title="LDL vs Troponin")
st.plotly_chart(fig_scatter, use_container_width=True)

# LINE CHARTS
fig_line1 = px.line(filtered_df, x="Age", y="Systolic BP",
                    title="Blood Pressure Trend with Age", color="BP_Category", markers=True)
st.plotly_chart(fig_line1, use_container_width=True)

fig_line2 = px.line(filtered_df, x="Age", y="LDL_mg_dL",
                    title="Cholesterol Variation with Age", color="LDL_Category", markers=True)
st.plotly_chart(fig_line2, use_container_width=True)

fig_line3 = px.line(filtered_df, x="Age", y="Troponin_I_ng_mL",
                    title="Troponin Variation with Age", color="Troponin_Category", markers=True)
st.plotly_chart(fig_line3, use_container_width=True)

# PIE CHART
smoker_count = filtered_df['Smoking History'].value_counts().reset_index()
smoker_count.columns = ['Smoker Status', 'Count']
fig_pie = px.pie(smoker_count, names="Smoker Status", values="Count",
                 title="Smoking Status Distribution", color_discrete_sequence=px.colors.sequential.Blues, hole=0.3)
st.plotly_chart(fig_pie, use_container_width=True)

# HEATMAP
numeric_cols = ['Age', 'LDL_mg_dL', 'Troponin_I_ng_mL', 'Systolic BP', 'Diastolic BP']
corr_matrix = df[numeric_cols].corr()
fig_heatmap = ff.create_annotated_heatmap(
    z=corr_matrix.values,
    x=list(corr_matrix.columns),
    y=list(corr_matrix.index),
    colorscale="Viridis",
    showscale=True,
    annotation_text=corr_matrix.round(2).values
)
fig_heatmap.update_layout(title="Correlation between Clinical Metrics")
st.plotly_chart(fig_heatmap, use_container_width=True)

#RISK SCORE
def cardio_risk(row):
    score = 0
    if row['LDL_mg_dL'] > 130: score += 2
    if row['Systolic BP'] > 140: score += 2
    if row['Troponin_I_ng_mL'] > 0.04: score += 3
    if row['Smoking History'] == 'Smoker': score += 1
    return score

filtered_df['Risk_Score'] = filtered_df.apply(cardio_risk, axis=1)
#Histogram
fig_risk = px.histogram(filtered_df, x='Risk_Score', nbins=6, title="Patient Cardiac Risk Distribution", color='Outcome')
st.plotly_chart(fig_risk, use_container_width=True)

#PATIENT PROFILE
for _, row in filtered_df.head(3).iterrows():
    with st.expander(f"Patient ID: {row['Patient ID']} | Risk Score: {row['Risk_Score']}"):
        st.write(f"Age: {row['Age']}, Gender: {row['Gender']}")
        st.write(f"LDL: {row['LDL_mg_dL']}, Troponin: {row['Troponin_I_ng_mL']}, BP: {row['Systolic BP']}/{row['Diastolic BP']}")
        st.write(f"Smoking: {row['Smoking History']}, Outcome: {row['Outcome']}")

#SUMMARY
avg_ldl, avg_troponin, avg_bp = round(avg_ldl, 1), round(avg_troponin, 2), round(avg_bp, 1)
if percent_bp_risk > 40:
    risk_comment = "High prevalence of hypertension detected in current dataset."
elif percent_trp_risk > 20:
    risk_comment = "Significant cardiac stress indicated by elevated Troponin levels."
else:
    risk_comment = "Overall cardiac parameters are within manageable limits."

st.info(f"""
 **Clinical Summary:**  
Average LDL: {avg_ldl} mg/dL | Average Troponin: {avg_troponin} ng/mL | Average BP: {avg_bp} mmHg  
{risk_comment}
""")

#ALERT SYSTEM
critical_cases = filtered_df[(filtered_df['Troponin_I_ng_mL'] > 0.04) | (filtered_df['Systolic BP'] > 180)]
if not critical_cases.empty:
    st.error(f"🚑 {len(critical_cases)} patients in CRITICAL range! Immediate review required.")

#DOWNLOAD CSV
csv = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download the File(CSV)",
    data=csv,
    file_name="Updated_Patient_Record.csv",
    mime="text/csv"
)
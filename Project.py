# 1. Generate churn probabilities for customers.

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv(("c:/Project/fintech_savings_dormancy.csv"))

# 2. Calculate general churn probability
churn_probability = df['churn_90d'].mean() * 100

# 3. Display churn probability
st.metric("Overall Churn Probability", str(round(churn_probability, 3)) + "%")

# 4. Display dataset
st.subheader("FinTech Customer Dataset")
st.dataframe(df.head())


# 2. Classify customers into risk categories - High Risk & Medium Risk: Moderate probability of churn



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("Customer Churn Dashboard")

# Classify customers
df["Risk"] = df["churn_90d"].map({
    1: "High Risk",
    0: "Low Risk"
})

# Display risk count
risk = df["Risk"].value_counts()

st.subheader("Customer Risk Classification")

st.metric("High Risk", risk.get("High Risk", 0))
st.metric("Medium Risk", 0)
st.metric("Low Risk", risk.get("Low Risk", 0))

# Visual
st.subheader("Risk Distribution")
st.bar_chart(risk)



# 2. Classify customers into risk categories - Low Risk: Low probability of churn



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Customer Risk Classification")

# Calculate general churn probability
probability = df['churn_90d'].mean() * 100

# Classify overall risk
if probability >= 50:
    risk = "High Risk"
else:
    risk = "Low Risk"

st.metric("General Churn Probability", f"{probability:.2f}%")

st.metric("Customer Risk Category", risk)


# 3. Create a customer-level risk report.


import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Customer-Level Risk Report")

# Classify customers
df["Risk Category"] = df["churn_90d"].map({
    1: "Churned",
    0: "Low Risk"
})

# Count low-risk customers
low_risk = (df["Risk Category"] == "Low Risk").sum()

st.metric("Total Customers", len(df))
st.metric("Low Risk Customers", low_risk)

# Display report
st.dataframe(df[["customer_id", "churn_90d", "Risk Category"]])


# 4. Export the predictions into a CSV file for further analysis.


import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

# Classify customers
df["Risk Category"] = df["churn_90d"].map({
    1: "Churned",
    0: "Low Risk"
})

# Create report
report = df[["customer_id", "churn_90d", "Risk Category"]]

st.subheader("Customer Risk Report")

st.dataframe(report)

# Export CSV
csv = report.to_csv(index=False)

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="Customer_Risk_Report.csv",
    mime="text/csv"
)





# Business Insights and Recommendations
# 1. Identify the major factors associated with customer churn.



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Major Churn Factors")

# Calculate correlation
corr = df.corr(numeric_only=True)["churn_90d"]

# Select top 5 factors
factors = corr.drop("churn_90d").abs().nlargest(5)

# Display results
st.write("Top 5 Factors Associated with Churn")

st.bar_chart(factors)

st.dataframe(factors)


# 2. Determine which customer groups need immediate attention.



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Customer Groups Needing Immediate Attention")

# Identify customers needing attention
attention = df[
    (df["failed_payments_6m"] >= 3) |
    (df["support_tickets_6m"] >= 3) |
    (df["days_since_last_login"] >= 30)
]

st.metric("Customers Needing Attention", len(attention))

# Display customers
st.dataframe(attention)



# 3. Recommend personalized retention strategies.




import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Personalized Retention Strategies")

# Recommend strategies
df["Retention Strategy"] = "Provide Loyalty Benefits"

df.loc[df["days_since_last_login"] >= 30, "Retention Strategy"] = "Send Special Offers"

df.loc[df["failed_payments_6m"] >= 3, "Retention Strategy"] = "Provide Payment Support"

df.loc[df["support_tickets_6m"] >= 3, "Retention Strategy"] = "Improve Customer Support"

# Display results
st.dataframe(df[["customer_id", "Retention Strategy"]])

# Visual
st.subheader("Retention Strategy Distribution")

st.bar_chart(df["Retention Strategy"].value_counts())



# 4. Suggest customer engagement campaigns based on risk levels.



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv")

st.title("FinTech Customer Churn Dashboard")

st.subheader("Customer Engagement Campaigns")

# Campaign recommendations
df["Campaign"] = df["churn_90d"].map({
    1: "Win-Back Offers",
    0: "Loyalty Rewards"
})

# Display results
st.dataframe(df[["customer_id", "Campaign"]])

# Visual
st.subheader("Campaign Distribution")

st.bar_chart(df["Campaign"].value_counts())



# 5. Provide actionable insights to improve customer retention.



import streamlit as st
import pandas as pd

df = pd.read_csv("c:/Project/fintech_savings_dormancy.csv") 

st.title("FinTech Customer Churn Dashboard")

st.subheader("Retention Recommendations")

st.success("Provide special offers to inactive customers.")

st.info("Improve failed payment services.")

st.warning("Reduce customer complaints.")

st.success("Introduce loyalty rewards.")

st.info("Encourage savings habits.")

st.warning("Contact customers who have stopped using the app.")


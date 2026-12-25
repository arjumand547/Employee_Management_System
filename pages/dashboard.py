import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from database import (theme_linear_gradient, create_connection, create_employee, set_sidebarFont, kpi_card, customize_widgets)

set_sidebarFont()
theme_linear_gradient()
create_connection()
create_employee()
set_sidebarFont()
customize_widgets()

con,cur = create_connection()

df = pd.read_sql("SELECT * FROM employee", con)
st.title("📊 Dashboard")
st.divider()
col1,col2,col3,col4 = st.columns(4)
total_employees = len(df)
with col1:
    kpi_card(
        "🤵",
        "Total Employees",
        f"{total_employees}"
    )

total_salary = (df["Salary"].sum() / 1000) if not df.empty else 0
with col2:
    kpi_card(
        "💸",
        "Total Salary Expenses",
        f"{round(total_salary, 1)}K"
    )

average_salary = (df["Salary"].mean() / 1000) if not df.empty else 0
with col3:
    kpi_card(
        "📜",
        "Average Employee Salary",
        f"{round(average_salary, 1)}K"
    )

total_departments = df["Department"].nunique() if not df.empty else 0
with col4:
    kpi_card(
        "🏠",
        "Total Departments",
        f"{total_departments}"
    )

st.markdown("""
<style>
[data-testid="stDivider"] {
    border-color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

st.divider()
st.subheader("Charts")
chart_columns = st.columns(2)
with chart_columns[0]:
    st.markdown("#### Employees by Department")
    employee_by_depart = df.groupby("Department")["Employee_ID"].count().reset_index(name="Employees")
    with st.container(border=True):
        fig = px.bar(
            employee_by_depart,
            x="Department",
            y="Employees",
            title="Employees by Department",
            color="Department",
            template="plotly_dark",
            color_discrete_sequence=["#5eead4", "#2dd4bf", "#14b8a6", "#0d9488", "#99f6e4"]
        )
        st.plotly_chart(fig,use_container_width=True)

with chart_columns[1]:
    st.markdown("#### Employees by City")
    employee_by_city= df.groupby("City")["Employee_ID"].count().reset_index(name="Employees")
    with st.container(border=True):
        fig1 = px.pie(
            employee_by_city,
            names="City",
            values="Employees",
            title="Employees by City",
            color="City",
            template="plotly_dark",
            color_discrete_sequence=["#5eead4", "#2dd4bf", "#14b8a6", "#0d9488", "#99f6e4"]
        )
        st.plotly_chart(fig1,use_container_width=True)

chart_columns = st.columns(2)
with chart_columns[0]:
    st.markdown("#### Salary Distribution")
    with st.container(border=True):
        fig2 = px.histogram(
            df,
            x="Salary",
            title="Salary Histogram",
            template="plotly_dark",
            color_discrete_sequence=["#2dd4bf"]
        )
        st.plotly_chart(fig2,use_container_width=True)

df["Joining_Date"] = pd.to_datetime(df["Joining_Date"], errors="coerce")
df["J_Year"] = df["Joining_Date"].dt.year
hiring_trend = df.dropna(subset=["J_Year"]).groupby("J_Year")["Employee_ID"].count().reset_index(name="Employees")
with chart_columns[1]:
    st.markdown("#### Hiring Trend")
    with st.container(border=True):
        fig3 = px.line(
            hiring_trend,
            y="Employees",
            x="J_Year",
            title="Hiring Trend",
            markers=True,
            template="plotly_dark",
            color_discrete_sequence=["#5eead4"]
        )
        st.plotly_chart(fig3,use_container_width=True)

gender_dist = df.groupby("Gender")["Employee_ID"].count().reset_index(name="Employees")
with st.container(border=True):
    st.markdown("#### Gender Distribution")
    with st.container(border=True):
        fig4 = px.pie(
            gender_dist,
            names="Gender",
            values="Employees",
            title="Gender Distribution",
            color="Gender",
            template="plotly_dark",
            color_discrete_sequence=["#5eead4", "#14b8a6", "#99f6e4"]
        )
        st.plotly_chart(fig4,use_container_width=True)


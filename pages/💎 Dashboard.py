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
st.title("Dashboard")
st.divider()
col1,col2,col3,col4 = st.columns(4)
total_employees = len(df["Name"])
with col1:
    kpi_card(
        "🤵",
        "Total Employees",
        f"{total_employees}"
    )

total_salary = (df["Salary"].sum())/1000
with col2:
    kpi_card(
        "💸",
        "Total Salary Expnesses",
        f"{total_salary.round(1)}K"
    )

average_salary = (df["Salary"].mean())/1000
with col3:
    kpi_card(
        "📜",
        "Average Employee Salary",
        f"{average_salary.round(1)}K"
    )

total_departments = len(df["Department"].unique())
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
with st.expander("⚫Employees by Department"):
    employee_by_depart = df.groupby("Department")["Employee_ID"].count().reset_index(name="Employees")
    with st.container(border=True):
        fig = px.bar(
            employee_by_depart,
            x="Department",
            y="Employees",
            title="Employees by Department",
            color="Department"

        )
        st.plotly_chart(fig,use_container_width=True)

with st.expander("⚫Employees by City"):
    employee_by_city= df.groupby("City")["Employee_ID"].count().reset_index(name="Employees")
    with st.container(border=True):
        fig1 = px.pie(
            employee_by_city,
            names="City",
            values="Employees",
            title="Employees by City",
            color="City"
        )
        st.plotly_chart(fig1,use_container_width=True)

with st.expander("⚫Salary Histogram"):
    with st.container(border=True):
        fig2 = px.histogram(
            df,
            x="Salary",
            y="Employee_ID",
            title="Salary Histogram",
            color="Employee_ID"
        )
        st.plotly_chart(fig2,use_container_width=True)

df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])
df["J_Year"] = df["Joining_Date"].dt.year
hiring_trend= df.groupby("J_Year")["Employee_ID"].count().reset_index(name="Employees")
with st.expander("⚫Hiring Trend"):
    with st.container(border=True):
        fig3 = px.line(
        hiring_trend,
        y="Employees",
        x="J_Year",
        title="Hiring Trend",
        markers=True
        )
        st.plotly_chart(fig3,use_container_width=True)

gender_dist = df.groupby("Gender")["Employee_ID"].count().reset_index(name="Employees")
with st.expander("⚫Gender Distribution"):
    with st.container(border=True):
        fig4 = px.pie(
            gender_dist,
            names="Gender",
            values="Employees",
            title="Gender Distribution",
            color="Gender"
        )
        st.plotly_chart(fig4,use_container_width=True)


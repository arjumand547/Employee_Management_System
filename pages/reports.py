import streamlit as st
import pandas as pd
from database import (theme_linear_gradient,
                      create_connection, create_employee, set_sidebarFont, customize_widgets)
theme_linear_gradient()
create_employee()
set_sidebarFont()
customize_widgets()


con, cur = create_connection()
df=pd.read_sql("SELECT * FROM Employee ORDER BY Employee_ID",con)

st.title("📑 Reports")
with st.expander("View full table"):
    st.dataframe(df,hide_index=True,width="stretch")
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Table",
        csv,
        file_name="report.csv",
    )

with st.expander("Employees by Department"):
    pivot = df.pivot_table(
        values="Employee_ID",
        index="Department",
        aggfunc="count",
        fill_value=0
    )
    st.dataframe(pivot,width="stretch")
    csv1 = pivot.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Table",
        csv1,
        "Employees_by_Depart.csv",
    )
with st.expander("Average Salary by Department"):
    pivot2 = df.pivot_table(
        values="Salary",
        index="Department",
        aggfunc="mean",
        fill_value=0
    )
    st.dataframe(pivot2)
    csv2 = pivot2.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Table",
        csv2,
        "Salary_by_Depart.csv",
    )

with st.expander("Highest Paid Employees"):
    pivot3= df.pivot_table(
        values="Salary",
        index="Name",
        aggfunc="max",
    ).head(5)
    st.dataframe(pivot3)
    csv3 = pivot3.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Table",
        csv3,
        "highest_paid_employees.csv",
    )
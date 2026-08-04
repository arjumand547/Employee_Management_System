import streamlit as st
import pandas as pd
from database import (theme_linear_gradient,
                      create_connection, create_employee, set_sidebarFont, Update_Employee, customize_widgets)

theme_linear_gradient()
create_employee()
set_sidebarFont()
customize_widgets()

con,cur = create_connection()


df = pd.read_sql("SELECT * FROM Employee ORDER BY Employee_ID",
                 con)
con.close()

st.title("Edit Employee Data")

if "editing" not in st.session_state:
    st.session_state["editing"] = False
tab1, tab2 = st.tabs(["Update Employee Data","Delete Employee"])
with tab1:
    st.subheader("Search Employee")
    col1, col2 = st.columns(2)
    with col1:
        s_name = st.text_input("Enter Employee Name",key="update_name")
    with col2:
        s_id = st.text_input("Enter Employee ID",key="update_id")


    if s_name:
        result = df[df["Name"].str.contains(
            s_name,
            case=False,
            na=False,
        )
        ]

    if s_id:
        result = df[df["Employee_ID"].astype(str).str.contains(
            s_id,
            case=False,
            na=False,
        )
        ]

    if s_name or s_id:
        if not result.empty:
            st.dataframe(result,use_container_width=True)
        else:
            st.write("Employee Name not found")

        if len(result) == 1:
            employee_id = int(result.iloc[0]["Employee_ID"])
            employee = result.iloc[0]
            if st.button("Start Editing Employee"):
                st.session_state["editing"] = True
                st.session_state["employee_id"] = int(employee_id)
            if st.session_state["editing"]:
                employee = df[
                    df["Employee_ID"] == st.session_state["employee_id"]
                    ].iloc[0]
                with st.form("Update Employee"):
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        u_name = st.text_input("Enter Employee Name", value=employee["Name"])
                    with col2:
                        u_age = st.slider("Enter Age", 18, 60, value=employee["Age"])
                    with col3:
                        u_gender = st.selectbox("Select Gender", ["Male", "Female"])

                    st.divider()
                    col1, col2 = st.columns(2)
                    with col1:
                        u_department = st.text_input("Enter Department", value=employee["Department"])
                    with col2:
                        u_designation = st.text_input("Enter Designation", value=employee["Designation"])

                    st.divider()

                    joining_date = pd.to_datetime(employee["Joining_Date"])

                    day = joining_date.day
                    month = joining_date.month
                    year = joining_date.year

                    date = st.selectbox(
                        "Select Date",
                        list(range(1, 32)),
                        index=day - 1
                    )

                    month = st.selectbox(
                        "Joining Month",
                        list(range(1, 13)),
                        index=month - 1
                    )

                    years = list(range(2010, 2030))
                    year = st.selectbox(
                        "Joining Year",
                        years,
                        index=years.index(year)
                    )

                    u_joining_date = f"{year:04d}-{month:02d}-{date:02d}"
                    st.divider()
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        u_salary = st.number_input("Enter Salary", value=int(employee["Salary"]))
                    with col2:
                        u_city = st.text_input("Enter City", value=employee["City"])
                    with col3:
                        u_phone = st.text_input("Enter Phone Number", value=employee["Phone"])
                    with col4:
                        u_email = st.text_input("Enter Email", value=employee["Email"])

                    st.divider()

                    u_status = st.selectbox("Select Status", ["Active", "Inactive"])
                    st.divider()
                    if st.form_submit_button("Done",key="update"):
                        Update_Employee(st.session_state["employee_id"], u_name, u_age, u_gender, u_department, u_designation,
                                        u_joining_date
                                        , u_salary, u_city, u_email, u_phone, u_status, )
                        print("Update function called")
                        print("Employee ID:", employee_id)
                        st.success("Employee Updated")
                        st.session_state["editing"] = False
                        st.rerun()


with tab2:
    if "deletion" not in st.session_state:
        st.session_state["deletion"] = False
    st.subheader("Search Employee to delete")
    col1, col2 = st.columns(2)
    with col1:
        c_name = st.text_input("Enter Employee Name",key="delete_name")
    with col2:
        c_id = st.text_input("Enter Employee ID",key="delete_id")


    if c_name:
        d_result = df[df["Name"].str.contains(
            c_name,
            case=False,
            na=False,
        )
        ]

    if c_id:
        d_result = df[df["Employee_ID"].astype(str).str.contains(
            c_id,
            case=False,
            na=False,
        )
        ]

    if c_name or c_id:
        if not d_result.empty:
            st.dataframe(d_result,use_container_width=True)
        else:
            st.write("Employee Name not found")

        if len(d_result) == 1:
            d_empID = int(d_result.iloc[0]["Employee_ID"])

            if st.button("Delete Employee", key="delete_employee"):

                con, cur = create_connection()

                cur.execute(
                    "DELETE FROM Employee WHERE Employee_ID = ?",
                    (d_empID,)
                )

                con.commit()

                st.write("Rows Deleted:", cur.rowcount)

                con.close()

                if cur.rowcount == 1:
                    st.success("Employee Deleted Successfully")
                else:
                    st.error("Employee Not Found")

                st.rerun()














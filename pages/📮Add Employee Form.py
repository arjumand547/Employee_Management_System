import streamlit as st

from database import insert_employee, theme_linear_gradient, set_sidebarFont, customize_widgets

theme_linear_gradient()
set_sidebarFont()
customize_widgets()

st.markdown("""
<style>
 label{
        color:white !important;
        font-weight:600;
    }
    </style>""",unsafe_allow_html=True)


with st.form(key="add_employee"):
    with st.container(border=True):
        st.title("Add Employee Form")
        col1,col2,col3 = st.columns(3)
        with col1:
            name = st.text_input("Enter Employee Name")
        with col2:
            age = st.slider("Enter Age", 18, 60)
        with col3:
            gender = st.selectbox("Select Gender", ["Male", "Female"])

        st.divider()
        col1,col2 = st.columns(2)
        with col1:
            department = st.text_input("Enter Department")
        with col2:
            designation = st.text_input("Enter Designation")

        st.divider()

        col1,col2,col3 = st.columns(3)
        with col1:
            date = st.selectbox("Select Date", list(range(1, 32)))
        with col2:
            month = st.selectbox("Joining Month", list(range(1, 13)))
        with col3:
            year = st.selectbox("Joining Year", list(range(2010, 2030)))

        joining_date = f"{year:04d}-{month:02d}-{date:02d}"
        st.divider()
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            salary = st.number_input("Enter Salary")
        with col2:
            city = st.text_input("Enter City")
        with col3:
            phone = st.text_input("Enter Phone Number")
        with col4:
            email = st.text_input("Enter Email")

        st.divider()

        status = st.selectbox("Select Status", ["Active", "Inactive"])
        st.divider()
        if st.form_submit_button("Submit"):
            if name and age and gender and department and designation and joining_date and salary and phone:
                insert_employee(name, age, gender, department, designation,
                                joining_date, salary, city, email, phone, status)
                st.success("Successfully Added Employee")
            else:
                st.error("Some information missing!")









import streamlit as st

st.set_page_config(
    layout="wide",
    initial_sidebar_state="expanded"
)

page = st.navigation(
    [
        st.Page("pages/home.py", title="Home", icon="🏠", default=True),
        st.Page("pages/dashboard.py", title="Dashboard", icon="📊"),
        st.Page("pages/add_employee.py", title="Add Employee", icon="➕"),
        st.Page("pages/edit_employee.py", title="Edit Employee", icon="✏️"),
        st.Page("pages/reports.py", title="Reports", icon="📑"),
    ],
    position="sidebar",
)
page.run()


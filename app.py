import streamlit as st
from database import theme_linear_gradient, set_layout, set_sidebarFont

set_sidebarFont()
st.set_page_config(
    page_title="Employee Management System",
    layout="wide",
    page_icon="employee.png",
    initial_sidebar_state="expanded"
)

theme_linear_gradient()

set_layout()

st.subheader("About Developer")
st.write("This application is the proof for the untiring efforts of ")
st.markdown("***Syed Arjumand Haider Shah***")
st.write("📂A data analyst | 🎓Purssuing BS in AI | 💻Computer Science Learner")
st.divider()
st.subheader("Tools and techniques used")
st.write("🐍Python | 📺Streamlit | 🦝Pandas | 🔌Sqlite3 ")
st.divider()
st.markdown("""
<h1 style='color:#FFFFFF;text-align:center; font-size: 20px;'>
Through this app you can add, read, update and delete employee data
</h1>""",unsafe_allow_html=True)






import streamlit as st
from database import set_layout, set_sidebarFont, theme_linear_gradient

theme_linear_gradient()
set_sidebarFont()
set_layout()

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### Add")
        st.write("Create employee records with personal and employment details.")

with col2:
    with st.container(border=True):
        st.markdown("### Manage")
        st.write("Search, update, or remove employee data from one workspace.")

with col3:
    with st.container(border=True):
        st.markdown("### Analyze")
        st.write("Review workforce metrics and export reports.")

st.divider()

left, right = st.columns([3, 2])
with left:
    st.subheader("About Developer")
    st.write("Built by **Syed Arjumand Haider Shah**, a data analyst pursuing BS in AI and a computer science learner.")

with right:
    st.subheader("Built With")
    st.write("Python · Streamlit · Pandas · Plotly · SQLite")

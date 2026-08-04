#database.py
import streamlit as st
import sqlite3

def create_connection():
    con = sqlite3.connect('employee.db')
    cur = con.cursor()
    return con,cur

def create_employee():
    con, cur = create_connection()
    cur.execute("""CREATE TABLE IF NOT EXISTS employee (
    Employee_ID INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    Age INTEGER,
    Gender TEXT,
    Department TEXT,
    Designation TEXT,
    Joining_Date TEXT,
    Salary FLOAT,
    City TEXT,
    Email TEXT,
    Phone TEXT,
    Status TEXT
    )""")
    con.commit()


def insert_employee(name,age,gender,depart,designation,joining_date
                    ,salary,city,email,phone,status):
    con, cur = create_connection()
    cur.execute("""INSERT INTO employee(Name,Age,Gender,Department,Designation,
     Joining_Date,Salary,City,Email,Phone,Status)
     VALUES(?,?,?,?,?,?,?,?,?,?,?)""",

                (name,age,gender,depart,designation,joining_date
                     ,salary,city,email,phone,status)
                )
    con.commit()


def theme_linear_gradient():
    st.markdown("""
    <style>
    .stApp{
       background: linear-gradient(135deg,#1B5299,#000000,#1B5299);
       color: white;
       }
    [data-testid="stHeader"]{
       display: none;
    }
    [data-testid="stSidebar"]{
    background-color: #000000;
    color: #FFFFFF;
    }
    [data-testid="stSidebar"]{
    background: #000000;
    min-width:230px;
    max-width:230px;
    backdrop-filter: blur(15px);
    border-right: 1px solid rgba(255,255,255,0.15);
    }
    [data-testid="stSidebar"]{
    background:#000000;
    color:white;
}

[data-testid="stSidebarContent"]{
    background:#000000;
    color:#FFFFFF;
}

[data-testid="stSidebarNav"]{
    background:#000000;
}
       </style>""", unsafe_allow_html=True)


def set_sidebarFont():
    st.markdown("""
       <style>
       [data-testid="stSidebar"] *{
           color:white !important;
       }

       [data-testid="stSidebarNav"] a{
           color:white !important;
       }

       [data-testid="stSidebarNav"] span{
           color:white !important;
       }
       </style>
       """, unsafe_allow_html=True)


def set_layout():
    col1, col2 = st.columns([8, 1])
    with col1:
        st.markdown(
            """
            <h1 style='margin-top:-20px'>
            💾 Employee Management System
            </h1>
            """,
            unsafe_allow_html=True
        )



def kpi_card(icon,title,value):
    st.markdown(f"""
        <div style="
            background-color:#2E5266;
            padding:18px;
            border-radius:15px;
            height: 280px;
            display: flex;
            flex-direction: column;
            text-align:center;
            color:#FFFFFF;
            box-shadow:0px 4px 10px rgba(0,0,0,0.3);
        ">
            <div style="font-size:35px;">{icon}</div>
            <div style="font-size:18px;font-weight:bold;">
                {title}
            </div>
            <div style="font-size:28px;font-weight:700;">
                {value}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def Update_Employee(
    employee_id,
    u_name,
    u_age,
    u_gender,
    u_depart,
    u_designation,
    u_joining_date,
    u_salary,
    u_city,
    u_email,
    u_phone,
    u_status
):

    con, cur = create_connection()

    cur.execute(
        """
        UPDATE Employee
        SET
            Name = ?,
            Age = ?,
            Gender = ?,
            Department = ?,
            Designation = ?,
            Joining_date = ?,
            Salary = ?,
            City = ?,
            Email = ?,
            Phone = ?,
            Status = ?
        WHERE Employee_ID = ?
        """,
        (
            u_name,
            u_age,
            u_gender,
            u_depart,
            u_designation,
            u_joining_date,
            u_salary,
            u_city,
            u_email,
            u_phone,
            u_status,
            employee_id
        )
    )

    con.commit()

    print("Rows updated:", cur.rowcount)

    con.close()



def customize_widgets():

    st.markdown("""
    <style>

    /* Normal st.button */
    .stButton > button {
        background-color: #EA2B1F;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 20px;
        font-weight: bold;
    }

    /* Form submit button */
    .stFormSubmitButton > button {
        background-color: #EA2B1F;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 20px;
        font-weight: bold;
    }

    /* Download button */
    .stDownloadButton > button {
        background-color: #EA2B1F;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 20px;
        font-weight: bold;
    }

    /* Hover effect for all buttons */
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #C91F15;
        color: white;
        border: 2px solid white;
    }

    </style>
    """, unsafe_allow_html=True)

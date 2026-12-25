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
       background: linear-gradient(135deg, #083f3a 0%, #0f766e 52%, #134e4a 100%);
       color: #f8fafc;
       }
    [data-testid="stHeader"]{
       display: none;
    }
    [data-testid="stSidebar"]{
    background: #062e2b;
    min-width: 250px;
    max-width: 250px;
    border-right: 1px solid rgba(94,234,212,0.24);
}

[data-testid="stSidebarContent"]{
    background: #062e2b;
    color: #f8fafc;
}

[data-testid="stSidebarNav"]{
    background: #062e2b;
}
[data-testid="stSidebarNav"] a{
    border-radius: 10px;
    margin: 3px 8px;
}
[data-testid="stSidebarNav"] a:hover,
[data-testid="stSidebarNav"] [aria-selected="true"]{
    background: rgba(45,212,191,0.18);
}
.block-container{
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, p, label, span{
    color: #f8fafc;
}
[data-testid="stContainer"], [data-testid="stExpander"], [data-testid="stForm"]{
    background: rgba(6,78,71,0.38);
    border: 1px solid rgba(153,246,228,0.18);
    border-radius: 16px;
}
[data-testid="stExpander"]{
    overflow: hidden;
}
[data-testid="stTabs"] [role="tab"]{
    color: #ccfbf1;
}
[data-testid="stTabs"] [aria-selected="true"]{
    color: #ffffff;
    border-bottom-color: #5eead4;
}
div[data-testid="stDataFrame"], .stDataFrame{
    border-radius: 12px;
    overflow: hidden;
}
hr{
    border-color: rgba(153,246,228,0.22);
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
    st.markdown(
        """
        <div style="margin: 0 0 1.25rem 0;">
            <p style="margin:0; color:#99f6e4; font-size:0.82rem; font-weight:700; letter-spacing:0.14em;">
                EMPLOYEE OPERATIONS
            </p>
            <h1 style="margin:0.15rem 0 0.35rem 0; font-size:2.35rem;">
                👥 Employee Management System
            </h1>
            <p style="max-width:760px; color:#d1fae5; margin:0;">
                Manage employee records, review workforce insights, and export reports from one organized workspace.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )



def kpi_card(icon,title,value):
    st.markdown(f"""
        <div style="
            background: linear-gradient(145deg, rgba(20,184,166,0.30), rgba(6,78,71,0.72));
            border: 1px solid rgba(153,246,228,0.22);
            padding:20px;
            border-radius:16px;
            height: 150px;
            display: flex;
            flex-direction: column;
            text-align:center;
            color:#FFFFFF;
            box-shadow:0px 8px 22px rgba(4,47,46,0.28);
        ">
            <div style="font-size:30px;">{icon}</div>
            <div style="font-size:15px;font-weight:650;">
                {title}
            </div>
            <div style="font-size:26px;font-weight:800;">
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
        background-color: #14b8a6;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 16px;
        font-weight: bold;
    }

    /* Form submit button */
    .stFormSubmitButton > button {
        background-color: #14b8a6;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 16px;
        font-weight: bold;
    }

    /* Download button */
    .stDownloadButton > button {
        background-color: #14b8a6;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-size: 16px;
        font-weight: bold;
    }

    /* Hover effect for all buttons */
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #0d9488;
        color: white;
        border: 1px solid #ccfbf1;
    }

    </style>
    """, unsafe_allow_html=True)

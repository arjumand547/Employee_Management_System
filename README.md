# 📊 Employee Management System

An **Employee Management System** built with **Streamlit, Pandas, Plotly, and SQLite**.

The application allows users to manage employee records efficiently through an intuitive interface. It includes employee management features, interactive dashboards, analytical reports, and data visualization to provide useful business insights.

---

## ✨ Features

- ➕ Add new employees
- ✏️ Edit employee details
- ❌ Delete employee records
- 🔍 Search employees
- 📊 Interactive dashboard with KPI cards
- 📈 Visual reports and charts
- 📥 Export reports as CSV
- 💾 Store employee data using SQLite
- 🎨 Clean and user-friendly Streamlit interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- SQLite

---

## 📂 Project Structure

```text
Employee_Management_System/
│
├── app.py
├── database.py
├── employee.db
├── employee.png
├── README.md
├── requirements.txt
├── .gitignore
│
├── screenshots/
│   ├── add_employee_top.png
│   ├── add_employee_bottom.png
│   ├── dashboard_kpi_cards.png
│   ├── dashboard_charts.png
│   ├── dashboard_sample_chart.png
│   ├── edit_employee_tab1.png
│   ├── edit_employee_tab2.png
│   ├── reports_initial_state.png
│   ├── reports_top.png
│   └── reports_bottom.png
│
└── pages/
    ├── home.py
    ├── dashboard.py
    ├── add_employee.py
    ├── edit_employee.py
    └── reports.py
```

The sidebar navigation is ordered as **Home**, **Dashboard**, **Add Employee**, **Edit Employee**, and **Reports**.

---

## 📸 Screenshots

Below are some previews of the application interface.

### 📝 Add Employee Form

Top section of the employee registration form.

![Add Employee Form - Top](screenshots/add_employee_top.png)

Bottom section of the employee registration form.

![Add Employee Form - Bottom](screenshots/add_employee_bottom.png)

---

### 💎 Dashboard

Interactive KPI cards showing important employee statistics.

![Dashboard KPI Cards](screenshots/dashboard_kpi_cards.png)

Visual charts for employee analytics.

![Dashboard Charts](screenshots/dashboard_charts.png)

Additional dashboard insights.

![Dashboard Sample Chart](screenshots/dashboard_sample_chart.png)

---

### 🎨 Edit Employee

Edit employee information using a simple tab-based interface.

![Edit Employee Tab 1](screenshots/edit_employee_tab1.png)

![Edit Employee Tab 2](screenshots/edit_employee_tab2.png)

---

### 📑 Reports

Initial Reports page.

![Reports Initial State](screenshots/reports_initial_state.png)

Department-wise and salary reports.

![Reports Top](screenshots/reports_top.png)

Additional employee reports.

![Reports Bottom](screenshots/reports_bottom.png)

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/arjumand547/Employee_Management_System.git
```

Navigate to the project directory:

```bash
cd Employee_Management_System
```

Install the required packages:


```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📌 Future Improvements

- User authentication
- Role-based access control
- Employee profile pictures
- Advanced filtering options
- Email notifications
- Cloud database integration
- Deployment to Streamlit Community Cloud

---

## 👨‍💻 Author

**Arjumand**

Built as a portfolio project to practice Python, Streamlit, SQLite, data analysis, dashboard development, and Git/GitHub.
<<<<<<< HEAD
# BMAKB Membership Management System (Django v3)

## Project Overview

This project is a professional Django-based Membership Management System for BMAKB, meticulously designed to match the provided UI image. It offers a comprehensive platform for managing member information, featuring a modern dashboard, a detailed member list, advanced reporting with Chart.js visualizations, and robust authentication.

## Features

*   **Dashboard:**
    *   Overview cards for Total Members, Total Savings, Total CBU, and Current Period.
    *   Integrated member search functionality.
    *   Displays a list of members with quick action buttons (View, Edit, Delete).
*   **Sidebar Navigation:** Intuitive dark-themed sidebar for easy access to Dashboard, Add Member, Members List, Reports, Settings, and Logout.
*   **Member Management (CRUD):**
    *   **Add Member:** Form to add new members with fields for account number, TIN, name, type of membership (Regular/Associate), date of birth, age, gender, occupation, subscription, CBU, initial paid up (which automatically adds to CBU), and address.
    *   **View Member:** Detailed profile page for each member.
    *   **Edit Member:** Functionality to update existing member information.
    *   **Delete Member:** Option to remove member records from the system.
*   **Reports:** This section provides valuable insights through Chart.js visualizations for:
    *   Total Members, Total Savings, Total CBU.
    *   Gender Distribution.
    *   Membership Type Distribution.
    *   Occupation Distribution.
    *   Top Locations (Address Analytics).
    *   Monthly Registration Trends.
*   **Settings:** A dedicated section for system settings, including account privacy, email notifications, two-factor authentication, and theme selection.
*   **Authentication:** Secure Login and Logout functionalities.
*   **Professional UI:** Modern, responsive, and visually appealing design using Bootstrap 5 and Font Awesome, meticulously crafted to match the provided image.
*   **Django Admin Panel:** Fully integrated admin interface for backend data management.

## Technologies Used

*   **Backend:** Django (Python Web Framework)
*   **Database:** SQLite (for development), compatible with PostgreSQL/MySQL for production.
*   **Frontend:** HTML, CSS, Bootstrap 5, JavaScript, Chart.js, Font Awesome.
*   **Version Control:** Git, GitHub.
*   **Deployment:** PythonAnywhere (recommended).

## Setup Instructions (Local Development on Windows)

Follow these steps to set up and run the project locally on your Windows machine:

1.  **Extract the Project Files:**
    *   Download the project ZIP file.
    *   Extract its contents to a folder on your computer (e.g., `C:\Users\YourName\Documents\bmakb_v3`). Ensure that the `manage.py` file is directly inside this folder.

2.  **Open Command Prompt in Project Directory:**
    *   Navigate to the extracted project folder.
    *   Click on the address bar at the top of the folder window, type `cmd`, and press **Enter**. This will open the Command Prompt directly in that folder.

3.  **Create a Virtual Environment (recommended):**

    ```cmd
    python -m venv venv
    ```

4.  **Activate the Virtual Environment:**

    ```cmd
    venv\Scripts\activate
    ```
    *You should see `(venv)` at the beginning of your command prompt, indicating the environment is active.*

5.  **Install dependencies:**

    ```cmd
    pip install -r requirements.txt
    ```

6.  **Apply database migrations:**

    ```cmd
    python manage.py migrate
    ```

7.  **Populate the database with initial data:**

    ```cmd
    python populate_v3.py
    ```
    *This script creates an admin user (`admin`/`admin123`) and populates initial sample member data, including data for reporting.*

8.  **Run the development server:**

    ```cmd
    python manage.py runserver
    ```

    The system will be accessible at `http://127.0.0.1:8000/`.
    The admin panel is at `http://127.0.0.1:8000/admin/`.
    The login page is at `http://127.0.0.1:8000/login/`.

## Deployment on PythonAnywhere

1.  **Sign up for PythonAnywhere:** If you don't have an account, create one at [PythonAnywhere](https://www.pythonanywhere.com/).
2.  **Create a new web app:**
    *   Go to the "Web" tab and click "Add a new web app".
    *   Choose "Manual configuration" (or Django if available and you prefer).
    *   Select your Python version (e.g., Python 3.11).
3.  **Clone your repository:**
    *   Open a Bash console on PythonAnywhere.
    *   Navigate to your project directory (e.g., `/home/your_username/bmakb_v3`).
    *   Clone your GitHub repository:
        ```bash
        git clone https://github.com/your_github_username/bmakb_v3.git .
        ```
        (The `.` at the end clones into the current directory).
4.  **Set up a virtual environment:**
    *   In the Bash console, create and activate a virtual environment:
        ```bash
        python3.11 -m venv venv
        source venv/bin/activate
        ```
    *   Install dependencies:
        ```bash
        pip install -r requirements.txt
        ```
5.  **Configure your web app:**
    *   Go back to the "Web" tab.
    *   **Code:**
        *   **Source code:** Set this to the path of your project root (e.g., `/home/your_username/bmakb_v3`).
        *   **WSGI configuration file:** Edit the WSGI file (e.g., `/var/www/your_username_pythonanywhere_com_wsgi.py`). Replace the content with the following, adjusting `your_username` and `bmakb_core` as needed:

            ```python
            import os
            import sys

            # Add your project directory to the sys.path
            path = 
            if path not in sys.path:
                sys.path.insert(0, path)

            os.environ[

            from django.core.wsgi import get_wsgi_application
            application = get_wsgi_application()
            ```

    *   **Virtualenv:** Set this to the path of your virtual environment (e.g., `/home/your_username/venv`).
    *   **Static files:**
        *   Add a static file mapping:
            *   URL: `/static/`
            *   Directory: `/home/your_username/bmakb_v3/static`

6.  **Collect static files:**
    *   In a Bash console, navigate to your project root.
    *   Run:
        ```bash
        python manage.py collectstatic
        ```
        Confirm when prompted.

7.  **Update `ALLOWED_HOSTS`:**
    *   Edit `bmakb_core/settings.py`.
    *   Add your PythonAnywhere domain to `ALLOWED_HOSTS`:
        ```python
        ALLOWED_HOSTS = ["your_username.pythonanywhere.com"]
        ```

8.  **Reload your web app:** Go to the "Web" tab and click the "Reload" button for your web app.

## Admin Panel Access

After running `populate_v3.py`, you can access the Django admin panel at `http://127.0.0.1:8000/admin/` (locally) or `your_username.pythonanywhere.com/admin/` (on PythonAnywhere) using the following credentials:

*   **Username:** `admin`
*   **Password:** `admin123`

## Contact

For any questions or inquiries, please contact Flerie Jill M. Montes at `flerie.jill@example.com`.
=======
# 🌸Flerie's Portfolio 



---

## 📁 Project Structure

```
flerie_project/
├── manage.py
├── requirements.txt
├── db.sqlite3              
│
├── flerie_project/         # Django project config
│   ├── __init__.py
│   ├── settings.py
│   ├── asgi.py
│   ├── urls.py
│   └── wsgi.py
│
└── flerie_app/              # Main app
    ├── __init__.py
    ├── admin.py
    ├── forms.py
    ├── apps.py
    ├── test.py
    ├── models.py
    ├── urls.py
    ├── views.py
    │
    ├── templates/
    │   └── portfolio/
    │       └── index.html  # Single-page portfolio
    │
    └── static/
        └── portfolio/
            ├── css/
            │   └── style.css
            ├── js/
            │   └── main.js
            ├── media/
                
              
```

---

## 🚀 Setup & Run

### 1. Create & activate a virtual environment
```bash
python -m venv project

# macOS / Linux
source project/bin/activate

# Windows
project\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Apply migrations
```bash
python manage.py migrate
```

### 4. Create superuser (optional, for admin)
```bash
python manage.py createsuperuser
```

### 5. Run the development server
```bash
python manage.py runserver
```
```
asgiref==3.11.1
Django==6.0.3
pillow==12.1.1
sqlparse==0.5.5
tzdata==2025.3
```

Open your browser at **http://127.0.0.1:8000**

---

## 🎨 Customization

All portfolio content lives in **`flerie_app/views.py`** inside the `Profile` dictionary.

### Change Personal Info
```python
Profile = {
    "name": "Flerie Jill M. Montes",
    "tagline": "Creative Developer & Change Enthusiast",
    "intro": "I craft elegant digital experiences that blend beautiful design with clean, performant code. Passionate about  building things that make a real difference.",
    ...
}
```

### Add Your Profile Photo
1. Place your photo in `flerie_app/static/flerie_app/images/photo.jpg`
2. In `views.py`, update:
```python
"profile_photo": "/static/flerie_app/images/photo.jpg",
```

### Add / Edit Skills
```python
"skills": {
    "Your Category": ["Frontend", "Backend", "Database", "Design", "Others"],
    ...
}
```

### Add / Edit Projects
```python
"projects": [
    {
        "title": "Employee Salary & Leave Management Portal",
        "description": "Employees can view payslips, check leave balances, and submit leave requests online, while HR can approve requests, process salaries, and generate reports—all in one secure, centralized system.",
        "technologies": ["PHP "," MySql" , "CSS ", "HTML" ],
       
        "status": "Completed",  # or "In Progress"
    },
]
```

### Add / Edit Education
```python 
"education": [
    {
        "school": "Negros Oriental State University",
        "degree": "Bachelor of Science in Information Technology",
        "year": "2023 - 2027",
        "description": "Graduated with Latin Honor",
        "icon": "🎓",
    },
]
```

---

## 📬 Contact Form


- Printed to the **console** (via `EMAIL_BACKEND = console`)

To send real emails, update `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your@email.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
```

---

## 🌸 Theme Colors

The pink palette is defined as CSS variables in `style.css`:
```css
--pink-500: #e8176a;   /* primary */
--rose:     #f43f5e;   /* accent */
--petal:    #fecdd3;   /* light */
--cream:    #fff8f9;   /* background */
```

---

## 🛠️ Built With
 
- **Python** 3.10+
- **Django** 4.2+
- **Cormorant Garamond** (display font)
- **DM Sans** (body font)
- Pure CSS animations, no external CSS frameworks
- Vanilla JavaScript (no jQuery)
>>>>>>> 670684186e27bb49133e6c73515866317ef8ccb6

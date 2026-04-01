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

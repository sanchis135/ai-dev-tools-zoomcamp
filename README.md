# AI Dev Tools Zoomcamp — Homework 1  
### Django TODO Application

This project implements a simple TODO application using **Django**, following the instructions for Homework 1 of the AI Dev Tools Zoomcamp.

---

## 0️⃣ Environment Setup

Create a working folder for the course (e.g., `ai-dev-tools-zoomcamp/`), then create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate       # Linux / macOS
.venv\Scripts\activate          # Windows
```

---

## 1️⃣ Homework Q1 – Install Django
Recommended installation command:
```bash
pip install django
```
Answer Q1: pip install django

---

## 2️⃣ Homework Q2 – Create Project and App

Create a directory for Homework 1:
```bash
mkdir 01-HW
cd 01-HW
```
Create a Django project:
```bash
django-admin startproject hw_project .
```
Create the app:
```bash
python manage.py startapp hws
```
Register the app in your project under INSTALLED_APPS:

File to edit: hw_project/settings.py

(Add 'hws', into INSTALLED_APPS)

Answer Q2: settings.py

---

## 3️⃣ Homework Q3 – Models and Migrations
Example model in hws/models.py:
```bash
from django.db import models

class Hw(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
```
Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```
Answer Q3: Run migrations
(O sea, la opción Run migrations.)

Creating the form (hws/forms.py):
```bash
from django import forms
from .models import Hw

class HwForm(forms.ModelForm):
    class Meta:
        model = Hw
        fields = ['title', 'description', 'due_date', 'is_completed']
```
To verify:
```bash
python manage.py shell
```
```bash
from hws.forms import HwForm
form = HwForm()
form.as_p()
```
If no error occurs → OK.

---

## 4️⃣ Homework Q4 – App Logic (Views)
The main logic (list, create, update, delete, toggle) goes in:
- hws/views.py → logic
- hws/urls.py → routing only
Example views.py:
```bash
from django.shortcuts import render, redirect, get_object_or_404
from .models import Hw
from .forms import HwForm

def hw_list(request):
    hws = Hw.objects.all().order_by('due_date')
    return render(request, "home.html", {"hws": hws})

def hw_create(request):
    if request.method == "POST":
        form = HwForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hw_list")
    else:
        form = HwForm()
    return render(request, "hw_form.html", {"form": form})

def hw_update(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    if request.method == "POST":
        form = HwForm(request.POST, instance=hw)
        if form.is_valid():
            form.save()
            return redirect("hw_list")
    else:
        form = HwForm(instance=hw)
    return render(request, "hw_form.html", {"form": form})

def hw_delete(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    if request.method == "POST":
        hw.delete()
        return redirect("hw_list")
    return render(request, "hw_confirm_delete.html", {"hw": hw})

def hw_toggle_complete(request, pk):
    hw = get_object_or_404(Hw, pk=pk)
    hw.is_completed = not hw.is_completed
    hw.save()
    return redirect("hw_list")
```
Answer Q4: views.py

---

## 5️⃣ Homework Q5 – Templates
Recommended project structure:
01-HW/
  hw_project/
    settings.py
    urls.py
  hws/
    ...
  templates/
    base.html
    home.html

Example base.html:
```bash
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}TODO App{% endblock %}</title>
</head>
<body>
    <header>
        <h1>TODO App</h1>
    </header>
    <main>
        {% block content %}{% endblock %}
    </main>
</body>
</html>
```
Register the templates folder in hw_project/settings.py:
```bash
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # 👈 register template dir
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                # ...
            ],
        },
    },
]
```
Answer Q5: TEMPLATES['DIRS'] in settings.py

---

## 6️⃣ Homework Q6 – Tests
Tests are defined in hws/tests.py.

Typical test scenarios:
- Creating a task
- Editing a task
- Toggling completion
- Deleting a task
- Ensuring the list view returns HTTP 200 and contains task text

Run tests with:
```bash
python manage.py test
```
Answer Q6: python manage.py test

---

## 7️⃣ Running the App
Start the development server:
```bash
python manage.py runserver
```
Open the app:
http://127.0.0.1:8000/ 

---

## 8️⃣ GitHub Submission
Create a repository, e.g.: ai-dev-tools-zoomcamp.

Add your homework folder: 01-HW/ 

Commit and push:
```bash
git init
git add .
git commit -m "Homework 1 - Django HW app"
git remote add origin <YOUR_REPO_URL>
git push -u origin main
```
Submit the URL to the 01-HW folder, e.g.:
https://github.com/<your-username>/ai-dev-tools-zoomcamp/tree/main/01-HW

9️⃣ Learning in public
Cuando lo tengas subido, si quieres, te ayudo a redactar un post de LinkedIn/Twitter adaptado a tu estilo, incluyendo:
Breve resumen de lo que has aprendido.
Puntos clave técnicos.
Enlace al repo.
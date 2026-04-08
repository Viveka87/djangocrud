# Django Student Registration CRUD System

A complete, full-stack student management application built with **Django**, **MySQL**, and **Bootstrap 5**. This project demonstrates the core principles of web development, including database management, media handling, and user interface design.

## 🚀 Features

* **Full CRUD Functionality**: Create, Read, Update, and Delete student records.
* **Media Handling**: Support for Profile Photo (Images) and Resume (PDF/Documents) uploads.
* **Template Inheritance**: Uses a global `base.html` for clean and dry code.
* **Custom Pagination**: Handles large datasets by splitting records into manageable pages.
* **UI/UX Enhancements**: 
    * Zebra-striped table rows (Odd/Even color coding).
    * JavaScript confirmation popups for Edit and Delete actions.
    * Responsive design for mobile and desktop views.

## 🛠️ Technical Stack

* **Backend**: Python, Django 4.x/5.x
* **Frontend**: HTML5, CSS3, Bootstrap 5, Bootstrap Icons
* **Database**: MySQL (or SQLite)
* **Environment**: Virtualenv

## 📂 Project Structure

```text
djangocrud/
├── crud/               # Main application logic
│   ├── templates/      # HTML templates (base, add, view, edit)
│   ├── models.py       # Database schema (Register model)
│   └── views.py        # Business logic & Pagination
├── media/              # Uploaded photos and resumes
├── static/             # CSS and JavaScript files
└── manage.py           # Django management script

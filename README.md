Resolve AI – Intelligent Support Ticket Management System

Project Overview

Resolve AI is a Django-based web application designed to simplify technical support management using Artificial Intelligence.

It allows users to raise support tickets, support agents to manage and resolve issues, and administrators to monitor the overall system.

Key Features

* User authentication and role-based access control.
* Separate Admin, Support Agent and User dashboards.
* Support ticket creation and management.
* Ticket assignment and status tracking.
* AI-powered ticket analysis.
* SYNEX AI chatbot for technical support.
* Conversation history and persistent chat storage.
* Responsive interface for desktop and mobile devices.
* Dashboard statistics and analytics.

Technologies Used

* Python
* Django
* SQLite
* HTML
* CSS
* JavaScript
* Ollama
* Llama 3.2

Project Setup

1. Clone or download the repository.
2. Install the required dependencies:
    pip install -r requirements.txt
3. Set the DJANGO_SECRET_KEY environment variable.
4. Run database migrations:
    python manage.py migrate
5. Create an administrator account:
    python manage.py createsuperuser
6. Start the development server:
    python manage.py runserver
7. Open http://127.0.0.1:8000/ in your browser.

AI Assistant

Resolve AI integrates SYNEX, an AI-powered technical support assistant using Ollama and Llama 3.2.

The local AI service must be running for AI features to work.

Database

The project uses SQLite. The database file is not included in the public repository and is created through Django migrations.

Project Purpose

Developed as a final academic project to demonstrate Django web development, database integration, role-based authentication, responsive UI design and AI integration.
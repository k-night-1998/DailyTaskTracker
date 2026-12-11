
# Daily Task Tracker

## Project Overview

Daily Task Tracker is a Django-based web application designed to help users organize, manage, and track their daily responsibilities. Users can create tasks, assign tasks to other registered users, set priorities and due dates, organize tasks by category, and monitor their progress through a dashboard and calendar.

## Features

- User registration and login
- Secure, user-specific task management
- Create, edit, and delete tasks
- Assign tasks to other registered users
- View tasks created by you or assigned to you
- Organize tasks into categories:
  - Work
  - School
  - Personal
  - Errands
  - Other
- Set task priorities: Low, Medium, and High
- Track task statuses: Pending, In Progress, and Completed
- Set task due dates
- Filter tasks by category
- Dashboard displaying task totals and status summaries
- Calendar displaying tasks by due date
- Access restrictions preventing users from editing or deleting tasks they do not own

## Technologies Used

- Python
- Django
- HTML
- CSS
- SQLite
- Gunicorn
- WhiteNoise

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/k-night-1998/DailyTaskTracker.git
cd DailyTaskTracker
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Add the following variables:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
```

Replace `your-secret-key` with a secure Django secret key.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

http://127.0.0.1:8000/

## Usage

1. Register a new account.
2. Log in to access the dashboard.
3. Create tasks with descriptions, categories, priorities, statuses, and due dates.
4. Assign tasks to other registered users when needed.
5. Edit or delete tasks you created.
6. View tasks assigned to you by other users.
7. Filter tasks by category.
8. Use the calendar to review upcoming tasks.

## Security

The application requires authentication for task management pages. Users can view tasks they created or tasks assigned to them. Only the task creator can edit or delete a task. Delete requests require POST submissions.

## Deployment

The application is configured for deployment using Render, with Gunicorn and WhiteNoise supporting the production environment.

## Author

Kaleb Nightenhelser

## License

This project was developed for educational purposes.

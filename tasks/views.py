
import calendar
from collections import defaultdict
from datetime import date

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import RegistrationForm, TaskForm
from .models import Task, Category


DEFAULT_CATEGORIES = [
    "Work",
    "School",
    "Personal",
    "Errands",
    "Other",
]


@login_required
def dashboard(request):
    # Create default categories for this user if they do not exist.
    for category_name in DEFAULT_CATEGORIES:
        Category.objects.get_or_create(
            user=request.user,
            name=category_name
        )

    categories = Category.objects.filter(user=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, user=request.user)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect("dashboard")
    else:
        form = TaskForm(user=request.user)

    # Show tasks created by this user or assigned to this user.
    all_tasks = Task.objects.filter(
        Q(user=request.user) | Q(assignee=request.user)
    ).select_related("category", "user", "assignee").distinct()

    selected_category = request.GET.get("category", "")
    tasks = all_tasks

    if selected_category and categories.filter(pk=selected_category).exists():
        tasks = tasks.filter(category_id=selected_category)
    else:
        selected_category = ""

    context = {
        "form": form,
        "tasks": tasks,
        "categories": categories,
        "selected_category": selected_category,
        "total_tasks": all_tasks.count(),
        "pending_tasks": all_tasks.filter(status="Pending").count(),
        "in_progress_tasks": all_tasks.filter(status="In Progress").count(),
        "completed_tasks": all_tasks.filter(status="Completed").count(),
    }

    return render(request, "tasks/dashboard.html", context)


@login_required
def calendar_view(request):
    today = timezone.localdate()

    # Read the requested month and year.
    try:
        year = int(request.GET.get("year", today.year))
        month = int(request.GET.get("month", today.month))

        if not 1 <= month <= 12 or not 1900 <= year <= 2100:
            raise ValueError

    except (ValueError, TypeError):
        year = today.year
        month = today.month

    # Calculate previous and next months.
    current_month = date(year, month, 1)

    if month == 1:
        previous_month = 12
        previous_year = year - 1
    else:
        previous_month = month - 1
        previous_year = year

    if month == 12:
        next_month = 1
        next_year = year + 1
    else:
        next_month = month + 1
        next_year = year

    # Find the first and last dates of the month.
    last_day = calendar.monthrange(year, month)[1]

    first_date = date(year, month, 1)
    last_date = date(year, month, last_day)

    # Show tasks created by or assigned to the logged-in user.
    monthly_tasks = Task.objects.filter(
        Q(user=request.user) | Q(assignee=request.user),
        due_date__gte=first_date,
        due_date__lte=last_date
    ).select_related(
        "category", "user", "assignee"
    ).order_by("due_date", "priority").distinct()

    # Organize tasks by their due dates.
    tasks_by_date = defaultdict(list)

    for task in monthly_tasks:
        tasks_by_date[task.due_date].append(task)

    # Build a Sunday-first calendar.
    calendar_generator = calendar.Calendar(firstweekday=6)
    weeks = calendar_generator.monthdatescalendar(year, month)

    calendar_weeks = []

    for week in weeks:
        week_days = []

        for day in week:
            week_days.append({
                "date": day,
                "day_number": day.day,
                "current_month": day.month == month,
                "is_today": day == today,
                "tasks": tasks_by_date.get(day, []),
            })

        calendar_weeks.append(week_days)

    context = {
        "calendar_weeks": calendar_weeks,
        "month_name": calendar.month_name[month],
        "year": year,
        "month": month,
        "previous_month": previous_month,
        "previous_year": previous_year,
        "next_month": next_month,
        "next_year": next_year,
        "monthly_task_count": monthly_tasks.count(),
    }

    return render(request, "tasks/calendar.html", context)


@login_required
def edit_task(request, task_id):
    # Only the task creator can edit it.
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    if request.method == "POST":
        form = TaskForm(
            request.POST,
            instance=task,
            user=request.user
        )

        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = TaskForm(instance=task, user=request.user)

    return render(
        request,
        "tasks/edit_task.html",
        {
            "form": form,
            "task": task,
        }
    )


@login_required
@require_POST
def delete_task(request, task_id):
    # Only the task creator can delete it.
    task = get_object_or_404(
        Task,
        id=task_id,
        user=request.user
    )

    task.delete()
    return redirect("dashboard")


def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = RegistrationForm()

    return render(request, "tasks/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect("dashboard")
    else:
        form = AuthenticationForm()

    return render(request, "tasks/login.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)

    return redirect("login")

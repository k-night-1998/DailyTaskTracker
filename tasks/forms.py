
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

from .models import Task, Category


User = get_user_model()


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = [
            "title",
            "description",
            "category",
            "assignee",
            "priority",
            "status",
            "due_date",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "placeholder": "Enter task title",
                "class": "form-input",
            }),
            "description": forms.Textarea(attrs={
                "placeholder": "Describe your task...",
                "rows": 4,
                "class": "form-input",
            }),
            "category": forms.Select(attrs={
                "class": "form-input",
            }),
            "assignee": forms.Select(attrs={
                "class": "form-input",
            }),
            "priority": forms.Select(attrs={
                "class": "form-input",
            }),
            "status": forms.Select(attrs={
                "class": "form-input",
            }),
            "due_date": forms.DateInput(attrs={
                "type": "date",
                "class": "form-input",
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["category"].required = False
        self.fields["assignee"].required = False

        if user is not None:
            self.fields["category"].queryset = Category.objects.filter(
                user=user
            )

        self.fields["assignee"].queryset = User.objects.order_by("username")

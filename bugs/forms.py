from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Bug, Project, Comment, Attachment


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'members']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Project name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe the project...'}),
            'members': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }


class BugForm(forms.ModelForm):
    class Meta:
        model = Bug
        fields = [
            'title', 'description', 'project', 'assignee', 'priority',
            'status', 'bug_type', 'steps_to_reproduce', 'expected_behavior',
            'actual_behavior', 'environment', 'version', 'due_date'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Bug title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'project': forms.Select(attrs={'class': 'form-select'}),
            'assignee': forms.Select(attrs={'class': 'form-select'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'bug_type': forms.Select(attrs={'class': 'form-select'}),
            'steps_to_reproduce': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'expected_behavior': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'actual_behavior': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'environment': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'OS, Browser, etc.'}),
            'version': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. v1.2.3'}),
            'due_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add a comment...'
            }),
        }


class BugFilterForm(forms.Form):
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search bugs...'})
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'All Status')] + Bug.STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    priority = forms.ChoiceField(
        required=False,
        choices=[('', 'All Priority')] + Bug.PRIORITY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    bug_type = forms.ChoiceField(
        required=False,
        choices=[('', 'All Types')] + Bug.TYPE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    project = forms.ModelChoiceField(
        required=False,
        queryset=Project.objects.all(),
        empty_label='All Projects',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    assignee = forms.ModelChoiceField(
        required=False,
        queryset=User.objects.all(),
        empty_label='All Assignees',
        widget=forms.Select(attrs={'class': 'form-select'})
    )

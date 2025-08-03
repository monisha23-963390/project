from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Task

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role', 'password1', 'password2']

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'assigned_to', 'is_completed']
        widgets = {
            # ✅ Date picker widget
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super(TaskForm, self).__init__(*args, **kwargs)
        # ✅ Only show normal users in dropdown
        self.fields['assigned_to'].queryset = CustomUser.objects.filter(role='user')
        # ✅ Display username only in dropdown
        self.fields['assigned_to'].label_from_instance = lambda obj: obj.username

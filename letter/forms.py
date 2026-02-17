from django import forms
from .models import StudentCourse

class StudentCourseForm(forms.ModelForm):
    class Meta:
        model = StudentCourse
        fields = ['student_course']  # Only the course field is needed for this form


# forms.py
from django import forms
from .models import incoming

class IncomingLetterForm(forms.ModelForm):
    class Meta:
        model = incoming
        fields = '__all__'

from django import forms
from .models import outgoing

class OutgoingForm(forms.ModelForm):
    class Meta:
        model = outgoing
        fields = '__all__'


"""# forms.py
from django import forms

class UsernameForm(forms.Form):
    username = forms.CharField(max_length=255)


# forms.py (add this too)
class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)"""


from django import forms

class UsernameForm(forms.Form):
    username = forms.CharField(max_length=255)

class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(widget=forms.PasswordInput, max_length=255)
    confirm_password = forms.CharField(widget=forms.PasswordInput, max_length=255)

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get("new_password")
        confirm_password = cleaned_data.get("confirm_password")

        if new_password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data
    
    
from django import forms

class AdminForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput())

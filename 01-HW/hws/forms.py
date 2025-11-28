from django import forms
from .models import Hw

class HwForm(forms.ModelForm):
    class Meta:
        model = Hw
        fields = ['title', 'description', 'due_date', 'is_completed']
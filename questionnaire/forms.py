from django import forms
from .models import LFEQuestionnaire


class LFEQuestionnaireForm(forms.ModelForm):
    class Meta:
        model = LFEQuestionnaire
        exclude = ['created_at', 'updated_at']

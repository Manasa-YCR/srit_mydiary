from django import forms

from .models import DiaryEntry


class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ("title", "content", "mood")
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Give this day a title",
                    "autocomplete": "off",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control form-control-writing",
                    "placeholder": "What would you like to remember?",
                    "rows": 12,
                }
            ),
            "mood": forms.Select(attrs={"class": "form-control"}),
        }

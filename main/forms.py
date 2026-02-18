from django import forms
from .models import Appeal

class AppealForm(forms.ModelForm):
    class Meta:
        model = Appeal
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Кратко опишите тему обращения'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Подробно опишите вашу проблему или вопрос...'
            }),
        }
        labels = {
            'title': 'Тема обращения',
            'text': 'Текст обращения',
        }
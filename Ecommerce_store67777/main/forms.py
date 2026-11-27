from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["author_name", "rating", "text"]
        labels = {
            "author_name": "Ваше имя",
            "rating": "Оценка",
            "text": "Текст отзыва",
        }
        widgets = {
            "author_name": forms.TextInput(attrs={"placeholder": "Введите имя"}),
            "rating": forms.Select(),
            "text": forms.Textarea(attrs={"rows": 4, "placeholder": "Напишите отзыв"}),
        }

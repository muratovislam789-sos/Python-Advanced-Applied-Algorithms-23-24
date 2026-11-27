from django.forms import ModelForm
from .models import Order


class OrderForm(ModelForm):
    class Meta:
        model = Order
        fields = [
            "user_name",
            "phone_number",
            "address",
            "delivery_method",
            "email",
            "comment",
        ]
        labels = {
            "user_name": "Имя покупателя",
            "phone_number": "Телефон",
            "address": "Адрес",
            "delivery_method": "Способ получения",
            "email": "Электронная почта (необязательно)",
            "comment": "Комментарий к заказу (необязательно)",
        }

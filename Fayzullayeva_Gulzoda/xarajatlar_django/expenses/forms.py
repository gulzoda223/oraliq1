from django import forms

from .models import Expense


class ExpenseForm(forms.ModelForm):
    """Modeldan avtomatik yasaladigan forma."""

    class Meta:
        model = Expense
        fields = ["category", "title", "amount", "spent_on", "note", "is_necessary"]

        # Sana maydoni brauzerda kalendar ko'rinishida chiqadi
        widgets = {
            "spent_on": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_amount(self):
        """Maydonni tekshirish (validatsiya)."""
        value = self.cleaned_data["amount"]
        if value <= 0:
            raise forms.ValidationError("Summa 0 dan katta bo'lishi kerak")
        return value

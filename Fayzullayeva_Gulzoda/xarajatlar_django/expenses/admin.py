from django.contrib import admin

from .models import Category, Expense

admin.site.register(Category)


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "amount", "spent_on", "is_necessary", "created_at"]
    list_filter = ["category", "is_necessary"]
    search_fields = ["title"]

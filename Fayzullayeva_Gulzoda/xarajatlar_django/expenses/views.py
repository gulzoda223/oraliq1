from django.contrib import messages # Foydalanuvchiga bir martalik xabarlar (flash messages) chiqarish uchun
from django.db.models import Sum # Bazadagi ustun qiymatlari yig'indisini hisoblash uchun
from django.http import JsonResponse # Ma'lumotni JSON formatida qaytarish uchun (AJAX/fetch uchun)
from django.shortcuts import render, redirect, get_object_or_404 # Shablon renderlash, yo'naltirish va obyekt olish funksiyalari

from .forms import ExpenseForm # Xarajat qo'shish/tahrirlash formasi
from .models import Expense, Category # Xarajat va Kategoriya modellari


def index(request): # Bosh sahifa view funksiyasi
    """Bosh sahifa: ro'yxat, qidiruv va filtr.""" # Funksiya tavsifi
    expenses = Expense.objects.all() # Bazadagi barcha xarajatlarni oladi
    q = request.GET.get("q", "") # URL dagi "q" qidiruv so'zini oladi (bo'lmasa "")
    category_id = request.GET.get("category", "") # URL dagi "category" filtr ID sini oladi (bo'lmasa "")
    if q: # Agar qidiruv so'zi kiritilgan bo'lsa
        expenses = expenses.filter(title__icontains=q) # Nomida "q" uchragan (katta-kichik harf farqsiz) xarajatlarni filtrlaydi
    if category_id: # Agar kategoriya tanlangan bo'lsa
        expenses = expenses.filter(category_id=category_id) # Shu kategoriyaga tegishli xarajatlarni filtrlaydi
    context = { # Shablonga uzatiladigan ma'lumotlar lug'ati
        "expenses": expenses, # Filtrlangan yoki barcha xarajatlar
        "categories": Category.objects.all(), # Filtr menyusi uchun barcha kategoriyalar
        "q": q, # Qidiruv matni (formada saqlab turish uchun)
        "category_id": category_id, # Tanlangan kategoriya ID si
    } # context yakuni
    return render(request, "expenses/index.html", context) # index.html shablonini context bilan qaytaradi


def detail(request, pk): # Bitta xarajatni ko'rsatuvchi view (pk — obyekt ID si)
    """Bitta yozuvni to'liq ko'rsatish.""" # Funksiya tavsifi
    expense = get_object_or_404(Expense, pk=pk) # pk bo'yicha xarajatni topadi, topilmasa 404 xatosini qaytaradi
    return render(request, "expenses/detail.html", {"expense": expense}) # detail.html shabloniga shu xarajatni yuboradi


def create(request): # Yangi xarajat qo'shish view funksiyasi
    """Yangi yozuv qo'shish.""" # Funksiya tavsifi
    if request.method == "POST": # Forma yuborilgan (POST) bo'lsa
        form = ExpenseForm(request.POST) # POST ma'lumotlari bilan forma obyektini yaratadi
        if form.is_valid(): # Forma maydonlari to'g'ri to'ldirilgan bo'lsa
            form.save() # Yangi xarajatni bazaga saqlaydi
            messages.success(request, "Xarajat qo'shildi!") # Muvaffaqiyatli qo'shilgani haqida xabar beradi
            return redirect("index") # Bosh sahifaga ("index") yo'naltiradi
    else: # GET so'rov bo'lsa (forma birinchi ochilganda)
        form = ExpenseForm() # Bo'sh forma yaratadi
    return render(request, "expenses/form.html", {"form": form, "title": "Yangi xarajat"}) # form.html ni forma va sarlavha bilan qaytaradi


def update(request, pk): # Mavjud xarajatni tahrirlash view funksiyasi
    """Mavjud yozuvni tahrirlash.""" # Funksiya tavsifi
    expense = get_object_or_404(Expense, pk=pk) # Tahrirlanadigan xarajatni oladi (bo'lmasa 404)
    if request.method == "POST": # Forma yuborilgan bo'lsa
        form = ExpenseForm(request.POST, instance=expense) # Yangi ma'lumotlarni mavjud obyektga (instance) bog'laydi
        if form.is_valid(): # Ma'lumotlar yaroqli bo'lsa
            form.save() # O'zgarishlarni bazada yangilaydi
            messages.success(request, "O'zgarishlar saqlandi!") # Saqlanganlik haqida xabar chiqaradi
            return redirect("detail", pk=expense.pk) # Shu xarajatning batafsil sahifasiga qaytaradi
    else: # GET so'rov bo'lsa
        form = ExpenseForm(instance=expense) # Mavjud xarajat ma'lumotlari bilan to'ldirilgan forma yaratadi
    return render(request, "expenses/form.html", {"form": form, "title": "Tahrirlash"}) # form.html ni "Tahrirlash" sarlavhasi bilan ochadi


def delete(request, pk): # Xarajatni o'chirish view funksiyasi
    """Yozuvni o'chirish (faqat POST so'rov bilan).""" # Funksiya tavsifi
    expense = get_object_or_404(Expense, pk=pk) # O'chiriladigan xarajatni topadi (bo'lmasa 404)
    if request.method == "POST": # Faqat POST so'rovda o'chiradi (tasodifiy GET linkdan o'chmasligi uchun)
        expense.delete() # Xarajatni bazadan o'chiradi
        messages.success(request, "Xarajat o'chirildi!") # O'chirilgani haqida xabar qo'shadi
    return redirect("index") # Bosh sahifaga yo'naltiradi


def toggle(request, pk): # "Zarurmi" (is_necessary) holatini almashtirish view funksiyasi
    """Ha/Yo'q holatini almashtirish.""" # Funksiya tavsifi
    expense = get_object_or_404(Expense, pk=pk) # Kerakli xarajatni oladi (bo'lmasa 404)
    if request.method == "POST": # Faqat POST so'rovda holatni o'zgartiradi
        expense.is_necessary = not expense.is_necessary # True ni False, False ni True qiladi
        expense.save() # O'zgargan qiymatni bazaga saqlaydi
    return redirect("index") # Bosh sahifaga qaytaradi


def stats(request): # Statistika ma'lumotlarini JSON ko'rinishda qaytaruvchi view
    """Statistika JSON formatda (JavaScript fetch orqali oladi).""" # Funksiya tavsifi
    data = { # JSON ga aylanadigan lug'at
        "total": Expense.objects.count(), # Jami xarajatlar soni
        "active": Expense.objects.filter(is_necessary=True).count(), # Zarur deb belgilangan xarajatlar soni
        "extra": round(Expense.objects.aggregate(result=Sum("amount"))["result"] or 0, 1), # Barcha xarajatlar summasi (bo'sh bo'lsa 0, 1 xonali yaxlitlash)
    } # data yakuni
    return JsonResponse(data) # Ma'lumotni JSON javob sifatida qaytaradi
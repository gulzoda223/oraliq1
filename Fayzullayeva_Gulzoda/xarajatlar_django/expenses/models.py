from django.db import models # Django'ning ma'lumotlar bazasi (ORM) modullarini ulaydi


class Category(models.Model): # "Category" (Kategoriya) model klassi, models.Model dan meros oladi
    """Kategoriya — xarajatlarni guruhlash uchun.""" # Klassning qisqa docstring tavsifi
    name = models.CharField("Nomi", max_length=100) # Kategoriya nomi: max 100 belgi, admin/forma yorlig'i "Nomi"

    class Meta: # Modelning qo'shimcha sozlamalari
        verbose_name = "Kategoriya" # Bitta obyekt uchun o'zbekcha ko'rinadigan nom
        verbose_name_plural = "Kategoriyalar" # Ko'plik (ro'yxat/admin) uchun o'zbekcha nom

    def __str__(self): # Obyekt matn ko'rinishida (masalan, admin panel yoki shell da) qanday chiqishini belgilaydi
        return self.name # Kategoriya nomini qaytaradi


class Expense(models.Model): # "Expense" (Xarajat) asosiy model klassi
    """Xarajat — loyihaning asosiy modeli (bazadagi jadval).""" # Klassning qisqa docstring tavsifi
    # ForeignKey: har bir yozuv bitta "Kategoriya"ga tegishli bo'ladi
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategoriya") # Category ga bog'lanish; kategoriya o'chirilsa, unga bog'liq xarajatlar ham o'chiriladi (CASCADE)
    title = models.CharField("Xarajat nomi", max_length=200) # Xarajat nomi: max 200 belgi, yorlig'i "Xarajat nomi"
    amount = models.IntegerField("Summa (so'm)", default=0) # Summa: butun son (so'mda), standart qiymati 0
    spent_on = models.DateField("Sana", null=True, blank=True) # Xarajat qilingan sana: bazada NULL (null=True) va formada bo'sh (blank=True) bo'lishi mumkin
    note = models.TextField("Izoh", blank=True) # Qo'shimcha izoh: uzun matn, formada bo'sh qoldirish mumkin
    is_necessary = models.BooleanField("Zarurmi", default=False) # Zaruriy xarajatmi yoki yo'q: mantiqiy maydon (True/False), standart False
    created_at = models.DateTimeField("Qo'shilgan vaqt", auto_now_add=True) # Yozuv birinchi marta yaratilganda vaqt avtomatik yoziladi

    class Meta: # Expense modelining qo'shimcha sozlamalari
        ordering = ["-created_at"]  # eng yangilari birinchi chiqadi # So'rov natijalarini yaratilgan vaqt bo'yicha kamayish tartibida saralaydi
        verbose_name = "Xarajat" # Bitta xarajat uchun o'zbekcha nom
        verbose_name_plural = "Xarajatlar" # Ko'plab xarajatlar uchun o'zbekcha nom

    def __str__(self): # Xarajat obyektining matnli ko'rinishi
        return self.title # Xarajat nomini qaytaradi
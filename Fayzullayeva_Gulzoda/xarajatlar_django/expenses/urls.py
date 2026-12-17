from django.urls import path # URL manzillarini (yo'llarini) aniqlash uchun path funksiyasini ulaydi

from . import views # Joriy ilovadagi views.py faylini import qiladi

urlpatterns = [ # Django URL marshrutlari ro'yxati
    path("", views.index, name="index"), # Bosh manzil ("/") -> views.index ga, nomi "index"
    path("<int:pk>/", views.detail, name="detail"), # Butun son ID ("/1/") -> views.detail ga, nomi "detail"
    path("add/", views.create, name="create"), # "/add/" manzili -> views.create ga, nomi "create"
    path("<int:pk>/edit/", views.update, name="update"), # "/1/edit/" manzili -> views.update ga, nomi "update"
    path("<int:pk>/delete/", views.delete, name="delete"), # "/1/delete/" manzili -> views.delete ga, nomi "delete"
    path("<int:pk>/toggle/", views.toggle, name="toggle"), # "/1/toggle/" manzili -> views.toggle ga, nomi "toggle"
    path("api/stats/", views.stats, name="stats"), # "/api/stats/" JSON endpointi -> views.stats ga, nomi "stats"
] # urlpatterns ro'yxati yakuni
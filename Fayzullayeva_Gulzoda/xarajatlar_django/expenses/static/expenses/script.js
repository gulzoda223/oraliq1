// Sahifa to'liq yuklangandan keyin ishga tushadi
document.addEventListener("DOMContentLoaded", function () { // HTML DOM tayyor bo'lganda callback funksiyani ishga tushiradi

  // 1. Xabarlarni 3 soniyadan keyin yashirish (setTimeout)
  const messages = document.querySelectorAll(".message"); // ".message" klassli barcha xabar elementlarini oladi
  messages.forEach(function (msg) { // Har bir xabar elementi bo'ylab aylanadi
    setTimeout(function () { // Taymer o'rnatadi
      msg.style.display = "none"; // Xabarni ekrandan yashiradi
    }, 3000); // 3000 millisekund = 3 soniya kutadi
  }); // forEach yakuni

  // 2. Tungi rejim (classList + localStorage)
  const themeBtn = document.getElementById("theme-btn"); // Tema almashtirish tugmasini topadi
  if (localStorage.getItem("theme") === "dark") { // Brauzer xotirasida "dark" saqlanganligini tekshiradi
    document.body.classList.add("dark"); // Sahifa ochilganda <body> ga "dark" klassini qo'shadi
  } // Tekshiruv yakuni
  themeBtn.addEventListener("click", function () { // Tugma bosilganda ishlaydigan hodisa
    document.body.classList.toggle("dark"); // "dark" klassi bo'lsa o'chiradi, bo'lmasa qo'shadi
    const isDark = document.body.classList.contains("dark"); // Hozir tungi rejim yoqilganmi yoki yo'q (true/false)
    localStorage.setItem("theme", isDark ? "dark" : "light"); // Tanlovni localStorage'da sahifa yangilanganda ham saqlab qoladi
  }); // click hodisasi yakuni

  // 3. O'chirishdan oldin tasdiqlash (confirm)
  const deleteForm = document.querySelector(".delete-form"); // O'chirish formasini topadi
  if (deleteForm) { // Agar sahifada bunday forma mavjud bo'lsa
    deleteForm.addEventListener("submit", function (event) { // Forma yuborilishidan oldin ishlaydi
      if (!confirm("Rostdan ham o'chirmoqchimisiz?")) { // Tasdiqlash oynasini chiqaradi; "Bekor qilish" bosilsa
        event.preventDefault(); // forma yuborilmaydi // Formaning standart yuborilishini to'xtatadi
      } // if yakuni
    }); // submit hodisasi yakuni
  } // if (deleteForm) yakuni

  // 4. Statistikani serverdan olish (fetch + JSON)
  const statsBox = document.getElementById("stats"); // Statistika chiqadigan blokni topadi
  if (statsBox) { // Agar sahifada #stats elementi bo'lsa
    fetch("/api/stats/") // Serverdagi "/api/stats/" manziliga GET so'rov yuboradi
      .then(response => response.json()) // Javobni JSON formatga o'tkazadi
      .then(data => { // JSON ma'lumot kelgach ishlaydi
        statsBox.innerHTML = // Blok ichidagi HTML matnni yangilaydi
          `Jami xarajatlar: <b>${data.total}</b> &nbsp;|&nbsp; ` + // Umumiy soni/qiymati
          `Zarur: <b>${data.active}</b> &nbsp;|&nbsp; ` + // Faol/zarur ko'rsatkich
          `Jami summa (so'm): <b>${data.extra}</b>`; // Qo'shimcha/umumiy summa
      }) // ikkinchi .then yakuni
      .catch(() => { // Tarmoq yoki server xatosi yuz bersa ishlaydi
        statsBox.textContent = "Statistikani yuklab bo'lmadi"; // Xatolik matnini chiqaradi
      }); // .catch yakuni
  } // if (statsBox) yakuni

  // 5. Matn maydonidagi belgilar sonini sanash
  const textarea = document.querySelector("textarea"); // Sahifadagi birinchi <textarea> ni topadi
  if (textarea) { // Agar textarea mavjud bo'lsa
    const counter = document.createElement("small"); // Hisoblagich uchun yangi <small> element yaratadi
    textarea.after(counter); // Hisoblagichni textarea'dan darhol keyinga joylashtiradi
    function updateCounter() { // Belgilar sonini yangilovchi funksiya
      counter.textContent = textarea.value.length + " ta belgi"; // Matn uzunligini hisoblab yozadi
    } // updateCounter yakuni
    textarea.addEventListener("input", updateCounter); // Har safar matn yozilganda/o'chirilganda yangilaydi
    updateCounter(); // Sahifa ochilganda boshlang'ich (masalan, 0 ta belgi) qiymatni ko'rsatadi
  } // if (textarea) yakuni
}); // DOMContentLoaded yakuni
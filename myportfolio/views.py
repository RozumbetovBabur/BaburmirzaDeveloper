from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage
import requests

# def index(request):
#     return render(request, 'main/index.html')

# Telegram bot sozlamalari
TELEGRAM_TOKEN = "7830502422:AAHxDLMCRJEexrE_4kQ_KHYdQV5Jrn_p_vw"
CHAT_ID = -1002744664722
# text = "✅ Django test xabari ishladi!"
#
# url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
# r = requests.post(url, data={"chat_id": CHAT_ID, "text": text})
# print(r.json())

def send_to_telegram(name, phone, message):
    text = f"📩 Yangi aloqa xabari:\n\n👤 Ism: {name}\n📞 Telefon: {phone}\n📝 Xabar: {message}"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        message = request.POST.get("message")

        # Bazaga saqlash
        contact = ContactMessage.objects.create(
            name=name,
            phone=phone,
            message=message
        )

        # Telegram botga yuborish
        send_to_telegram(contact.name, contact.phone, contact.message)

        # ✅ Xabar qo‘shamiz
        messages.success(request, "Xabaringiz muvaffaqiyatli jo‘natildi ✅")

        return redirect("/")  # qayta yuklanadi va xabar chiqadis

    return render(request, "main/index.html")  # form sahifasi


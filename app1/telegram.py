import html
import json
import urllib.request
from django.conf import settings


def fmt_sum(val):
    return f"{int(val or 0):,}".replace(",", " ") + " so'm"


def send_telegram_message(text):
    token = getattr(settings, "TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = str(getattr(settings, "TELEGRAM_CHAT_ID", "")).strip()

    if not token or not chat_id:
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status == 200
    except Exception as exc:
        print(f"Telegram xabar yuborishda xato: {exc}")
        return False


def send_order_notification(order, items):
    lines = [
        f"🛒 <b>Yangi buyurtma #{order.id}</b>",
        "",
        f"👤 <b>Mijoz:</b> {html.escape(order.full_name or '')}",
        f"📞 <b>Telefon:</b> {html.escape(order.phone or '')}",
        f"📍 <b>Manzil:</b> {html.escape(order.address or '')}",
        f"🚚 <b>Yetkazish:</b> {html.escape(order.delivery or '')}",
        f"💳 <b>To'lov:</b> {html.escape(order.payment or '')}",
    ]

    if order.comment:
        lines.append(f"💬 <b>Izoh:</b> {html.escape(order.comment)}")

    lines.append("")
    lines.append("📦 <b>Buyurtma tarkibi:</b>")

    if items:
        for idx, item in enumerate(items, start=1):
            name = html.escape(str(item.get("name", "")))
            qty = int(item.get("qty", 1))
            price = int(item.get("price", 0))
            lines.append(f"{idx}. {name} — {qty} x {fmt_sum(price)}")
    else:
        lines.append("• Mahsulotlar ro'yxati bo'sh")

    lines.append("")
    lines.append(f"💰 <b>Jami summa:</b> {fmt_sum(order.total_price)}")

    return send_telegram_message("\n".join(lines))


def send_contact_notification(contact_obj):
    text = "\n".join([
        "📩 <b>Saytdan yangi murojaat</b>",
        "",
        f"📞 <b>Telefon:</b> {html.escape(contact_obj.phone or '')}",
        f"💬 <b>Xabar:</b> {html.escape(contact_obj.message or '')}",
    ])
    return send_telegram_message(text)
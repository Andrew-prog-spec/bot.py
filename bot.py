import requests
import time
from datetime import datetime
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
import phonenumbers

# Telegram credentials
TOKEN = "7736954400:AAEv_idHMVvYHb6LMiPn2F5Uyjngb5bdZG0"
CHAT_ID = "1002570055521"

# Website credentials
USERNAME = "ed0516201@gmail.com"
PASSWORD = "w*zn*#v8p97n3Xy"
LOGIN_URL = "https://www.ivasms.com/portal/live/my_sms"

# Main links
MAIN_CHANNEL_LINK = "https://t.me/premium_number_c"
NUMBER_GROUP_LINK = "https://t.me/premium_number_o_t_p"
BOT_OWNER_LINK = "t.me/emmyung26"

bot = Bot(7736954400:AAEv_idHMVvYHb6LMiPn2F5Uyjngb5bdZG0)

def get_country_info(number):
    """
    Return country flag and name based on phone number
    """
    try:
        parsed_number = phonenumbers.parse(number)
        country_code = phonenumbers.region_code_for_number(parsed_number)  # e.g., 'BJ'
        if not country_code:
            return "🌍 Unknown"

        # Build flag from country code
        flag = "".join(chr(127397 + ord(c)) for c in country_code)
        return f"{flag} {country_code}"
    except:
        return "🌍 Unknown"

def login_and_fetch():
    session = requests.Session()
    login_data = {
        "email": ed0516201@gmail.com,
        "password": w*zn*#v8p97n3Xy
    }
    session.post(https://www.ivasms.com/login, data=login_data)

    # Example: fetch page (you will need to adapt this selector/endpoint)
    response = session.get("https://www.ivasms.com/portal/live/my_sms")
    return response.text  # or JSON if API

def parse_messages(html):
    """
    এই ফাংশন ওয়েবসাইট থেকে নতুন মেসেজগুলো parse করবে।
    এখন এখানে ডেমো মেসেজ দিচ্ছি। আসলে তোমাকে HTML দেখে ঠিক করতে হবে।
    """
    return [
        {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "number": "+22999123456",
            "service": "WhatsApp",
            "otp": "391-766",
            "msg": "391-766 هو رمز التحقق الخاص بك"
        }
    ]

def send_to_telegram(message):
    keyboard = [
        [
            InlineKeyboardButton("📢 Main Channel", url=https://t.me/premium_number_c),
            InlineKeyboardButton("📋 OTP Group", url=NUMBER_GROUP_LINK)
        ],
        [InlineKeyboardButton("👨‍💻 BOT OWNER", url=t.me/emmyung26)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    bot.send_message(
        chat_id=1002570055521,
        text=message,
        reply_markup=reply_markup,
        parse_mode="HTML"
    )

def format_message(msg):
    country_info = get_country_info(msg["number"])
    return f"""
✨<b>OTP Received</b>✨

🕒 <b>Time:</b> {msg['time']}
📞 <b>Number:</b> {msg['number']}
🌍 <b>Country:</b> {country_info}
🛠️ <b>Service:</b> {msg['service']}
🔐 <b>OTP Code:</b> {msg['otp']}
📝 <b>Msg:</b> {msg['msg']}
""".strip()

def main():
    sent_otps = set()

    while True:
        html = login_and_fetch()
        messages = parse_messages(html)

        for msg in messages:
            if msg['otp'] not in sent_otps:
                text = format_message(msg)
                send_to_telegram(text)
                sent_otps.add(msg['otp'])

        time.sleep(10)

if __name__ == "__main__":
    main()

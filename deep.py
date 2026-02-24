import requests
import time

TOKEN = "831066125:Sq7uBMC-ZpdQ6fbg1kAaKEIvw5cRkQAqDSw"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

last_update_id = None

print("ربات اجرا شد...")

while True:
    try:
        response = requests.get(
            BASE_URL + "/getUpdates",
            params={"offset": last_update_id}
        )
        data = response.json()
        print(data)

        for update in data.get("result", []):

            last_update_id = update["update_id"] + 1

            if "message" not in update:
                continue

            chat_id = update["message"]["chat"]["id"]
            text = update["message"].get("text", "").strip()
            if text == "/start":
                requests.post(
        BASE_URL + "/sendMessage",
        data={"chat_id": chat_id, "text": "سلام 👋 بگو عکس، فیلم یا صوت"}
    )

            # اگر گفت عکس
            if "عکس" in text:
                requests.post(
                    BASE_URL + "/sendPhoto",
                    data={"chat_id": chat_id},
                    files={"photo": open("nature.jpg", "rb")}
                )

            # اگر گفت فیلم
            elif "فیلم" in text:
                requests.post(
                    BASE_URL + "/sendVideo",
                    data={"chat_id": chat_id},
                    files={"video": open("moviee.mp4", "rb")}
                )

            # اگر گفت صوت
            elif "صوت" in text:
                requests.post(
                    BASE_URL + "/sendAudio",
                    data={"chat_id": chat_id},
                    files={"audio": open("voices.mp3", "rb")}
                )

           
        time.sleep(1)

    except Exception as e:
        print("خطا:", e)
        time.sleep(1)
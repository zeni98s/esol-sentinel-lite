import requests
import os



def alert(message):


    url=f"https://api.telegram.org/bot{os.getenv('8655358418:AAETX7XcNsOMJcQT9OUZabXiXuu7GTjvK88')}/sendMessage"


    requests.post(
        url,
        json={

        "chat_id":
        os.getenv(
        "TELEGRAM_CHAT"
        ),

        "text":
        message

        }
    )
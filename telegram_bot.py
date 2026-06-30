import requests
import os



def alert(message):


    url=f"https://api.telegram.org/bot{os.getenv('TOKEN_TELEGRAM')}/sendMessage"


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

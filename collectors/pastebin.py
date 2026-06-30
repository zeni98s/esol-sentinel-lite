import requests
from datetime import datetime


class PasteCollector:


    def collect(self):

        url="https://pastebin.com/archive"


        r=requests.get(
            url,
            timeout=10
        )


        return {

        "source":
        "pastebin",

        "time":
        datetime.utcnow(),

        "content":
        r.text

        }
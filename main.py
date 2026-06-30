import time

from collectors.pastebin import PasteCollector

from detectors.solana import SolanaDetector
from detectors.mnemonic import MnemonicDetector

from risk import calculate

from telegram_bot import alert



collectors=[
PasteCollector()
]


detectors=[
SolanaDetector(),
MnemonicDetector()
]


while True:


    for c in collectors:


        data=c.collect()


        findings=[]


        for d in detectors:

            findings += d.scan(
                data["content"]
            )


        if findings:


            risk=calculate(
                findings
            )


            msg=f"""
🚨 eSol Sentinel

Source:
{data['source']}

Risk:
{risk}


Finding:
{findings}

"""


            alert(msg)



    time.sleep(60)
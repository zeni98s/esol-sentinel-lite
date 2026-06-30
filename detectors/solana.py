import re
import hashlib



class SolanaDetector:


    def scan(self,text):

        findings=[]


        pattern=r"[1-9A-HJ-NP-Za-km-z]{32,88}"


        matches=re.findall(
            pattern,
            text
        )


        for item in matches:


            fp=hashlib.sha256(
                item.encode()
            ).hexdigest()


            findings.append({

            "type":
            "possible_solana_key",

            "fingerprint":
            fp[:12]

            })


        return findings
from mnemonic import Mnemonic



class MnemonicDetector:


    def __init__(self):

        self.m=Mnemonic(
            "english"
        )


    def scan(self,text):

        words=text.split()


        findings=[]


        for i in range(
            len(words)-11
        ):


            phrase=" ".join(
                words[i:i+12]
            )


            if self.m.check(
                phrase
            ):


                findings.append({

                "type":
                "seed_phrase",

                "fingerprint":
                str(
                hash(phrase)
                )

                })


        return findings
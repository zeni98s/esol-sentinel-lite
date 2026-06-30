def calculate(findings):


    score=0


    for f in findings:


        if f["type"]=="seed_phrase":

            score +=100


        if f["type"]=="possible_solana_key":

            score +=80



    if score>=80:

        return "CRITICAL"


    if score>=40:

        return "HIGH"


    return "LOW"
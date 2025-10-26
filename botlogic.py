import random


def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>123456789qwertyuiopasdfghjlzxcvnmQWERTYUIOPASDFGHJKLZXCVBNM"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def gen_emodji():
    emodji = ["\U0001f600", "\U0001f642", "\U0001F606", "\U0001F923","\U0001F911","\U0001F60E","\U0001F631","\U0001F4B2","\U0001F48E"]
    return random.choice(emodji)

def flip_coin():
    flip = random.randint(0, 2)
    if flip == 0:
        return "ОРЕЛ"
    else:
        return "РЕШКА"
    

    



import random
import string


def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    password = ""

    for i in range(14):
        password += random.choice(characters)

    return password
import random
import string






def generate_password(length=12, use_digits=True, use_symbols=True):
    """
    Generate a random password.

    Args:
        length (int): How long the password should be.
        use_digits (bool): Include numbers (0-9).
        use_symbols (bool): Include symbols (!@#$ etc.).

    Returns:
        str: The generated password.
    """
    

    characters = string.ascii_letters

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    


    password = "".join(random.choice(characters) for _ in range(length))
    return password
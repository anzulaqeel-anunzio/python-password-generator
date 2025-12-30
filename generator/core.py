# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import random
import string
import secrets

class PasswordGenerator:
    def __init__(self, length=16, use_upper=True, use_lower=True, use_digits=True, use_special=True):
        self.length = length
        self.use_upper = use_upper
        self.use_lower = use_lower
        self.use_digits = use_digits
        self.use_special = use_special

    def generate(self):
        chars = ""
        if self.use_lower:
            chars += string.ascii_lowercase
        if self.use_upper:
            chars += string.ascii_uppercase
        if self.use_digits:
            chars += string.digits
        if self.use_special:
            chars += "!@#$%^&*()-_=+[]{}|;:,.<>?"

        if not chars:
            raise ValueError("At least one character type must be selected.")

        # Ensure at least one of each selected type is included
        password = []
        if self.use_lower:
            password.append(secrets.choice(string.ascii_lowercase))
        if self.use_upper:
            password.append(secrets.choice(string.ascii_uppercase))
        if self.use_digits:
            password.append(secrets.choice(string.digits))
        if self.use_special:
            password.append(secrets.choice("!@#$%^&*()-_=+[]{}|;:,.<>?"))
        
        # Fill the rest
        remaining_length = self.length - len(password)
        if remaining_length < 0:
             # If constraints forced it longer than requested, just return what we have (or slice it, but better to respect constraints)
             pass 
        else:
            for _ in range(remaining_length):
                password.append(secrets.choice(chars))
        
        # Shuffle to avoid predictable patterns at start
        random.shuffle(password)
        return "".join(password)

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel


import string
import secrets

def password_generator(length=12):
    if length <= 8:
        raise ValueError("La longitud ha de ser de más de 8 caracteres")
    
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    while True:
        password = ''.join(secrets.choice(alphabet) for _ in range(length))

        # Condiciones: al menos 1 minúscula, 1 mayúscula y 3 dígitos
        if (
            any(c.islower() for c in password) and
            any(c.isupper() for c in password) and
            sum(c.isdigit() for c in password) >= 3 and
            any (c in string.punctuation for c in password)
        ):
            return password
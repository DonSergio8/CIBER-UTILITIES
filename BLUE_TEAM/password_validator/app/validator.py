import re

def is_valid_password(password: str)-> tuple[bool, list[str]]:
    errors = []
    
    if len(password) <= 8 :
        errors.append("Debe contener al menos 8 caracteres.")
        
    if not re.search(r"[A-Z]",password):
        errors.append("Debe contener al menos una letra myuscula")
        
    if not re.search(r"[a-z]",password):
        errors.append("Debe contener al menos una letra minuscula")
        
    if not re.search(r"[0-9]",password):
        errors.append("Debe contener al menos un número.")
        
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        errors.append("Debe contener al menos un símbolo especial.")

    return (len(errors)== 0, errors)
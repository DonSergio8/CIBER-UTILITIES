import os
import time
from validator import is_valid_password
from generator import password_generator

# Colores ANSI
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_banner():
    print(f"""{CYAN}
 ________  ________  ________   ________  _____ ______   ________  ________  _________  _______   ________     
|\   __  \|\   __  \|\   ____\ |\   ____\|\   _ \  _   \|\   __  \|\   ____\|\___   ___\\  ___ \ |\   __  \    
\ \  \|\  \ \  \|\  \ \  \___|_\ \  \___|\ \  \\\__\ \  \ \  \|\  \ \  \___|\|___ \  \_\ \   __/|\ \  \|\  \   
 \ \   ____\ \   __  \ \_____  \\ \_____  \ \  \\|__| \  \ \   __  \ \_____  \   \ \  \ \ \  \_|/_\ \   _  _\  
  \ \  \___|\ \  \ \  \|____|\  \\|____|\  \ \  \    \ \  \ \  \ \  \|____|\  \   \ \  \ \ \  \_|\ \ \  \\  \| 
   \ \__\    \ \__\ \__\____\_\  \ ____\_\  \ \__\    \ \__\ \__\ \__\____\_\  \   \ \__\ \ \_______\ \__\\ _\ 
    \|__|     \|__|\|__|\_________\\_________\|__|     \|__|\|__|\|__|\_________\   \|__|  \|_______|\|__|\|__|
                       \|_________\|_________|                       \|_________|                              
                                                                                                            
             {RESET}{YELLOW}Validador y Generador de Contraseñas{RESET}
#=============================================================================================================#
  1 - Comprobador de fortaleza de contraseña
  2 - Generador de contraseñas
  3 - Comprobar si una contraseña ha sido comprometida (Pwned)
  0 - Salir
#=============================================================================================================#
""")

def validar_opcion():
    while True:
        opcion = input("Seleccione una opción: ").strip()
        if opcion.isdigit():
            return int(opcion)
        print(f"{RED}❌ Entrada inválida. Debe ser un número.{RESET}")

def continuar():
    input(f"\n{CYAN}Presiona ENTER para continuar...{RESET}")
    limpiar_pantalla()

def comprobar_contraseña():
    print(f"{YELLOW}\n🔐 Validación de contraseña{RESET}")
    password = input("Introduce la contraseña a validar: ").strip()
    valid, errors = is_valid_password(password)

    if valid:
        print(f"{GREEN}✅ Contraseña válida y segura.{RESET}")
    else:
        print(f"{RED}❌ Contraseña inválida. Razones:{RESET}")
        for error in errors:
            print(f"  - {error}")
    continuar()

def generar_contraseña():
    print(f"{YELLOW}\n🔧 Generador de contraseña segura{RESET}")
    try:
        length = int(input("Longitud deseada (mínimo 8): ").strip())
        if length < 8:
            print(f"{RED}❌ La longitud mínima es 8.{RESET}")
            continuar()
            return
    except ValueError:
        print(f"{RED}❌ Entrada inválida. Debe ser un número.{RESET}")
        continuar()
        return

    print(f"{CYAN}Generando su contraseña...{RESET}")
    time.sleep(2)
    password = password_generator(length)
    print(f"{GREEN}✅ Su contraseña es: {password}{RESET}")
    continuar()

def comprobar_pwned():
    # Este es un placeholder. Necesitarías usar la API de "Have I Been Pwned".
    print(f"{YELLOW}\n🔎 Comprobar si una contraseña ha sido comprometida (Pwned){RESET}")
    password = input("Introduce la contraseña: ").strip()
    
    # Aquí deberías llamar a una función que revise si está pwned.
    print(f"{RED}❗ Esta función aún no está implementada.{RESET}")
    continuar()

def main():
    while True:
        limpiar_pantalla()
        mostrar_banner()
        opcion = validar_opcion()

        match opcion:
            case 0:
                print(f"{GREEN}👋 ¡Gracias por usar el programa!{RESET}")
                break
            case 1:
                comprobar_contraseña()
            case 2:
                generar_contraseña()
            case 3:
                comprobar_pwned()
            case _:
                print(f"{RED}❌ Opción no válida. Intente de nuevo.{RESET}")
                continuar()

if __name__ == "__main__":
    main()
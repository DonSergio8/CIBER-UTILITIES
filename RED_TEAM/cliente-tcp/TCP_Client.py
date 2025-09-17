import socket

# Colores para resaltar el resultado (compatibles con ANSI en terminal)
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
CYAN = '\033[36m'
RESET = '\033[0m'

# Definimos las variables
SERVER_IP = "127.0.0.1"  # "0.0.0.0" no es válido para conectarse como cliente
PORT = 9998  # ejemplo: 80=http, 22=ssh, 21=ftp

def main():
    print(f"""{CYAN}
     /$$$$$$$$ /$$$$$$  /$$$$$$$         /$$$$$$  /$$       /$$$$$$ /$$$$$$$$ /$$   /$$ /$$$$$$$$
    |__  $$__//$$__  $$| $$__  $$       /$$__  $$| $$      |_  $$_/| $$_____/| $$$ | $$|__  $$__/
       | $$  | $$  \__/| $$  \ $$      | $$  \__/| $$        | $$  | $$      | $$$$| $$   | $$   
       | $$  | $$      | $$$$$$$/      | $$      | $$        | $$  | $$$$$   | $$ $$ $$   | $$   
       | $$  | $$      | $$____/       | $$      | $$        | $$  | $$__/   | $$  $$$$   | $$   
       | $$  | $$    $$| $$            | $$    $$| $$        | $$  | $$      | $$\  $$$   | $$   
       | $$  |  $$$$$$/| $$            |  $$$$$$/| $$$$$$$$ /$$$$$$| $$$$$$$$| $$ \  $$   | $$   
       |__/   \______/ |__/             \______/ |________/|______/|________/|__/  \__/   |__/   
    {RESET}""")

    # Crear objeto socket (AF_INET = IPv4, SOCK_STREAM = TCP)
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Conexión al servidor
        client.connect((SERVER_IP, PORT))  # CORREGIDO: estaba usando punto (.) en lugar de coma (,)
        print(f'{GREEN}[+] Conectado a {SERVER_IP}:{PORT}{RESET}')

        while True:
            mensaje = input(f'{BLUE}Escribe tu mensaje (o "salir" para terminar): {RESET}')
            if mensaje.strip().lower() == 'salir':
                break

            # Enviar mensaje
            client.send(mensaje.encode('utf-8'))

            # Recibir respuesta
            respuesta = client.recv(4096)
            print(f'{CYAN}[Servidor]: {respuesta.decode("utf-8", errors="replace")}{RESET}')

    except Exception as e:
        print(f'{RED}[!] Error en el cliente: {e}{RESET}')
    finally:
        client.close()
        print(f'{YELLOW}[*] Conexión cerrada.{RESET}')

if __name__ == '__main__':  # CORREGIDO: comillas estaban mal
    main()

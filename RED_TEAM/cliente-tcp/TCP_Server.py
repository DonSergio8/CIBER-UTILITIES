import socket
import threading

# Colores para resaltar el resultado (compatibles con ANSI en terminal)
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
CYAN = '\033[36m'
RESET = '\033[0m'

# Definimos las variables 
IP = '0.0.0.0'
PORT = 9998

def handle_client(client_socket):
    """Maneja la conexión del cliente."""
    with client_socket as sock:
        try:
            request = sock.recv(1024)
            if request:
                print(f'[*] Received: {request.decode("utf-8", errors="replace")}')
                sock.send(b'ACK')
        except Exception as e:
            print(f'{RED}[!] Client error: {e}{RESET}')

def main():
    print(f"""{CYAN}
     /$$$$$$$$ /$$$$$$  /$$$$$$$         /$$$$$$  /$$$$$$$$ /$$$$$$$  /$$    /$$ /$$$$$$$$ /$$$$$$$ 
    |__  $$__//$$__  $$| $$__  $$       /$$__  $$| $$_____/| $$__  $$| $$   | $$| $$_____/| $$__  $$
       | $$  | $$  \__/| $$  \ $$      | $$  \__/| $$      | $$  \ $$| $$   | $$| $$      | $$  \ $$
       | $$  | $$      | $$$$$$$/      |  $$$$$$ | $$$$$   | $$$$$$$/|  $$ / $$/| $$$$$   | $$$$$$$/
       | $$  | $$      | $$____/        \____  $$| $$__/   | $$__  $$ \  $$ $$/ | $$__/   | $$__  $$
       | $$  | $$    $$| $$             /$$  \ $$| $$      | $$  \ $$  \  $$$/  | $$      | $$  \ $$
       | $$  |  $$$$$$/| $$            |  $$$$$$/| $$$$$$$$| $$  | $$   \  $/   | $$$$$$$$| $$  | $$
       |__/   \______/ |__/             \______/ |________/|__/  |__/    \_/    |________/|__/  |__/
    {RESET}""")

    # Crear socket del servidor
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Asignar IP y puerto
        server.bind((IP, PORT))
        server.listen(5)
        print(f'{BLUE}[*] Listening on {IP}:{PORT}{RESET}')

        # Bucle principal del servidor
        while True:
            client, address = server.accept()
            print(f'{GREEN}[*] Accepted connection from {address[0]}:{address[1]}{RESET}')
            client_handler = threading.Thread(target=handle_client, args=(client,))
            client_handler.start()
    except KeyboardInterrupt:
        print(f'\n{YELLOW}[!] Server shutting down...{RESET}')
    except Exception as e:
        print(f'{RED}[!] Server error: {e}{RESET}')
    finally:
        server.close()

if __name__ == '__main__':
    main()

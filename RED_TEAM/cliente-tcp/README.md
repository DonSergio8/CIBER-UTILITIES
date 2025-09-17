# Cliente-Servidor TCP

Este módulo incluye dos scripts en Python que permiten establecer comunicación **cliente-servidor** a través del protocolo TCP. Es ideal para **pruebas de red, CTFs o entornos de laboratorio**.

* `TCP_Server.py`: Implementa un servidor TCP multihilo capaz de aceptar múltiples conexiones simultáneamente.
* `TCP_Client.py`: Cliente interactivo en consola que permite enviar y recibir mensajes del servidor.

---

## Requisitos

* Python 3.10 o superior.
* Librerías estándar de Python (`socket`, `threading`).
* Compatible con Linux, macOS y Windows.

---

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/usuario/ciber-utilities.git
cd ciber-utilities/RED_TEAM/cliente-tcp
```

2. (Opcional) Crea un entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/MacOS
.venv\Scripts\activate      # Windows
```

---

## Uso

### 1. Iniciar el servidor

Ejecuta el archivo `TCP_Server.py` en la máquina que actuará como servidor:

```bash
python TCP_Server.py
```

El servidor quedará escuchando en `0.0.0.0:9998` (todas las interfaces, puerto 9998 por defecto).

---

### 2. Conectar el cliente

En la misma máquina (o desde otra dentro de la misma red), ejecuta el cliente:

```bash
python TCP_Client.py
```

El cliente intentará conectarse al servidor en `127.0.0.1:9998`.

---

## Ejemplo de ejecución

**Servidor:**

```
[*] Iniciando servidor en 0.0.0.0:9998...
[+] Servidor escuchando en 0.0.0.0:9998
[+] Nueva conexión desde ('127.0.0.1', 54321)
[Cliente ('127.0.0.1', 54321)]: Hola servidor!
```

**Cliente:**

```
[+] Conectado a 127.0.0.1:9998
Escribe tu mensaje (o 'salir' para terminar): Hola servidor!
[Servidor]: Servidor recibió: Hola servidor!
```

---

## Personalización

* **Puerto/IP:** Cambia las variables `SERVER_IP` y `PORT` en ambos scripts según tus necesidades.
* **Mensajes:** Actualmente el servidor responde con un eco del mensaje recibido, pero puedes modificar la lógica para adaptarlo a otros propósitos.

---

## Contribuciones

Si deseas mejorar este módulo:

1. Haz un fork del repositorio.
2. Crea una rama con tus cambios (`feature/tcp-mejoras`).
3. Envía un Pull Request.

---

## Autor

Sergio Morato

---

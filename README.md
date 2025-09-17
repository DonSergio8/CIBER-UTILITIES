# Repositorio CIBER-UTILITIES

En este repositorio están agrupadas las herramientas que utilizo habitualmente, tanto para tareas de **Blue Team** como de **Red Team**. El objetivo es tener utilidades prácticas, documentadas y fáciles de ejecutar.

> **Nota:** Cada carpeta puede contener su propio `README.md` con instrucciones y ejemplos específicos.

---

## Índice

* [BLUE\_TEAM](./BLUE_TEAM)

  * [password\_validator](./BLUE_TEAM/password_validator/README.md): Validador de contraseñas y utilidades relacionadas.

* [RED\_TEAM](./RED_TEAM)

  * [cliente TCP](./RED_TEAM/cliente-tcp/TCP_Client.py): Cliente TCP para pruebas de red.
  * [servidor TCP](./RED_TEAM/cliente-tcp/TCP_Server.py): Servidor TCP para pruebas de red.
  * [ScriptEntornoCTF.sh](./RED_TEAM/ScriptEntornoCTF.sh): Script para preparar un entorno CTF (instalación y configuración básica).
  * [ScripTTL.sh](./RED_TEAM/ScripTTL.sh): Script para manipular el TTL de paquetes (útil en pruebas y laboratorios).

---

## Estructura y convenciones

* Cada herramienta o script debe incluir un `README.md` propio con:

  * Requisitos previos (dependencias y versiones).
  * Instrucciones de instalación.
  * Ejemplos de uso.
  * Licencia y autoría si aplica.

* Los nombres de archivos y carpetas siguen un criterio descriptivo (por ejemplo: `cliente-tcp`).

---

## Recomendaciones rápidas

* Usa un entorno virtual (por ejemplo `python -m venv .venv`) para aislar dependencias de Python.
* Otorga permisos ejecutables a los scripts shell: `chmod +x ScriptEntornoCTF.sh`.
* Antes de ejecutar cualquier herramienta en entornos de producción o redes ajenas, obtén el permiso correspondiente.

---

## Contribuciones

Si quieres contribuir:

1. Haz un fork del repositorio.
2. Crea una rama descriptiva: `feature/nueva-herramienta` o `fix/descripcion`.
3. Añade tests o ejemplos cuando sea posible.
4. Abre un Pull Request con una descripción clara de los cambios.

---

## Autor

Sergio Morato Prieto

---

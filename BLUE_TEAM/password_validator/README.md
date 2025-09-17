# Password Validator

Aplicación en Python para **validar y generar contraseñas seguras** desde la terminal. Incluye un menú interactivo que permite comprobar la fortaleza de una contraseña, generar contraseñas aleatorias y (en desarrollo) consultar si una contraseña ha sido comprometida mediante la API de *Have I Been Pwned*.

---

## Características principales

* **Validador de contraseñas**: Verifica la seguridad de una contraseña según criterios definidos (longitud mínima, complejidad, etc.).
* **Generador de contraseñas**: Crea contraseñas aleatorias seguras de longitud configurable.
* **Comprobación de contraseñas comprometidas** *(en desarrollo)*: Integración futura con la API de *Have I Been Pwned*.
* **Interfaz de menú en consola** con colores ANSI para una mejor experiencia.

---

## Requisitos

* Python 3.10 o superior.
* Librerías estándar de Python (`os`, `time`).
* Archivos locales:

  * `validator.py` (contiene la función `is_valid_password`).
  * `generator.py` (contiene la función `password_generator`).

---

## Instalación

1. Clona este repositorio:

```bash
git clone https://github.com/usuario/ciber-utilities.git
cd ciber-utilities/BLUE_TEAM/password_validator
```

2. Verifica que tienes Python 3.10+ instalado:

```bash
python --version
```

3. (Opcional) Crea un entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate   # En Linux/MacOS
.venv\Scripts\activate      # En Windows
```

---

## Uso

Ejecuta el programa principal:

```bash
python main.py
```

El menú mostrará opciones como:

```
1 - Comprobador de fortaleza de contraseña
2 - Generador de contraseñas
3 - Comprobar si una contraseña ha sido comprometida (Pwned)
0 - Salir
```

---

## Ejemplo de uso

* **Validar contraseña**:

  ```
  🔐 Validación de contraseña
  Introduce la contraseña a validar: MiContraseña123!
  ✅ Contraseña válida y segura.
  ```

* **Generar contraseña**:

  ```
  🔧 Generador de contraseña segura
  Longitud deseada (mínimo 8): 12
  ✅ Su contraseña es: Ab3!x9PqRt$L
  ```

---

## Funciones en desarrollo

* [ ] Integración con la API de *Have I Been Pwned* para comprobar contraseñas comprometidas.
* [ ] Mejoras en el generador de contraseñas (opciones de personalización: incluir símbolos, solo alfanuméricas, etc.).

---

## Contribuciones

Las contribuciones son bienvenidas. Para colaborar:

1. Haz un fork del proyecto.
2. Crea una rama con tus cambios (`feature/nueva-funcion`).
3. Envía un Pull Request con una descripción detallada.

---

## Autor

Sergio Morato

---

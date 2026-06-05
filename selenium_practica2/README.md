# Práctica 2 – Selenium WebDriver con Python
## Automatización de pruebas en automationexercise.com

---

## 📁 Estructura del Proyecto

```
selenium_practica2/
│
├── conftest.py                              # Fixtures compartidos de pytest (WebDriver)
├── pytest.ini                               # Configuración de pytest
├── requirements.txt                         # Dependencias
├── README.md                                # Este archivo
│
├── tests/
│   ├── test_ejercicio1_registro.py          # Ejercicio 1: Registro de usuario
│   ├── test_ejercicio2_login_correcto.py    # Ejercicio 2: Login válido
│   └── test_ejercicio3_login_incorrecto.py  # Ejercicio 3: Login inválido
│
└── screenshots/                             # Capturas de pantalla (generadas al ejecutar)
```

---

## ⚙️ Instalación

### 1. Requisitos previos
- Python 3.9 o superior
- Google Chrome instalado
- pip actualizado

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

---

## 🚀 Ejecución

### Ejecutar todos los ejercicios
```bash
cd selenium_practica2
pytest -v
```

### Ejecutar un ejercicio específico
```bash
# Solo Ejercicio 1 (Registro)
pytest tests/test_ejercicio1_registro.py -v

# Solo Ejercicio 2 (Login correcto)
pytest tests/test_ejercicio2_login_correcto.py -v

# Solo Ejercicio 3 (Login incorrecto)
pytest tests/test_ejercicio3_login_incorrecto.py -v
```

### Ver el navegador (desactivar modo headless)
En `conftest.py`, comentar la línea:
```python
# options.add_argument("--headless=new")   ← comentar esta línea
```

### Generar reporte HTML
```bash
pytest -v --html=reporte.html --self-contained-html
```

---

## 📋 Casos de Prueba

### Ejercicio 1 – Registro de Usuario
| ID | Descripción | Validación |
|----|-------------|------------|
| TC-001 | Registro completo de nuevo usuario | Mensaje "ACCOUNT CREATED!" + "Logged in as" |

### Ejercicio 2 – Login Correcto
| ID | Descripción | Validación |
|----|-------------|------------|
| TC-002 | Login con credenciales válidas | Header "Logged in as \<nombre\>" + URL ≠ /login |
| TC-002B | Verificación de sesión activa | Botón Logout visible |

### Ejercicio 3 – Login Incorrecto
| ID | Descripción | Validación |
|----|-------------|------------|
| TC-003A | Email inexistente + cualquier contraseña | Mensaje "Your email or password is incorrect!" |
| TC-003B | Email válido + contraseña incorrecta | Mismo mensaje de error |
| TC-003C | Campos vacíos | URL permanece en /login, sin envío |

---

## 📸 Capturas de Pantalla

Las capturas se guardan automáticamente en `screenshots/` durante la ejecución:

| Archivo | Momento |
|---------|---------|
| `01_pagina_principal.png` | Página de inicio cargada |
| `02_pagina_login_signup.png` | Página de login/signup |
| `03_form_signup_lleno.png` | Formulario de signup con datos |
| `04_form_registro_completo.png` | Formulario de registro completo |
| `05_cuenta_creada_exitosa.png` | Mensaje "Account Created" |
| `06_usuario_logueado_tras_registro.png` | Header con usuario logueado |
| `login_04_sesion_activa.png` | Sesión activa tras login correcto |
| `login_inc_04_mensaje_error.png` | Mensaje de error de login incorrecto |

---

## 🔧 Configuración – Ejercicio 2

Antes de ejecutar el Ejercicio 2, actualizar las credenciales en
`tests/test_ejercicio2_login_correcto.py`:

```python
EMAIL_VALIDO    = "tu_email@real.com"    # ← Tu email registrado
PASSWORD_VALIDO = "TuPassword123"        # ← Tu contraseña
NOMBRE_USUARIO  = "Tu Nombre"           # ← Nombre registrado
```

> **Nota:** Puedes crear la cuenta ejecutando primero el Ejercicio 1
> y usar esas mismas credenciales aquí.

---

## 🗂️ Localizadores Utilizados

| Tipo | Ejemplo | Uso |
|------|---------|-----|
| `By.CSS_SELECTOR` | `input[data-qa='login-email']` | Inputs con atributo data-qa |
| `By.XPATH` | `//h2[contains(text(),'Account Created')]` | Encabezados con texto dinámico |
| `By.ID` | `id_gender1` | Radio buttons y checkboxes |
| `By.NAME` | Combinado con CSS | Campos de formulario |

---

## ✅ Tipos de Asserts Implementados

```python
# 1. Verificar título de página
assert "Automation Exercise" in driver.title

# 2. Verificar visibilidad de elemento
assert elemento.is_displayed()

# 3. Verificar texto exacto
assert "ACCOUNT CREATED" in encabezado.text.upper()

# 4. Verificar URL
assert "/login" in driver.current_url

# 5. Verificar ausencia de elemento (sesión NO activa)
try:
    wait.until(EC.visibility_of_element_located(...))
    assert False  # No debe llegar aquí
except TimeoutException:
    pass  # Correcto: elemento no existe
```

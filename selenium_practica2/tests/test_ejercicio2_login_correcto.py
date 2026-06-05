"""
═══════════════════════════════════════════════════════════════
  Práctica 2 – Ejercicio 2: Inicio de Sesión Correcto
  Sitio: https://automationexercise.com
═══════════════════════════════════════════════════════════════

  OBJETIVO
  ─────────
  Automatizar un login válido y validar que el usuario haya
  ingresado correctamente al sistema.

  PRERREQUISITO
  ─────────────
  Tener una cuenta creada en automationexercise.com.
  Actualizar EMAIL y PASSWORD con credenciales reales.

  FLUJO AUTOMATIZADO
  ──────────────────
  1. Abrir la página principal
  2. Navegar a Login / Signup
  3. Localizar el formulario "Login to your account"
  4. Ingresar email y contraseña válidos
  5. Hacer clic en el botón Login
  6. Validar que el header muestra "Logged in as <nombre>"
  7. Validar que la URL cambió a la página principal (sesión activa)

  LOCALIZADORES UTILIZADOS
  ─────────────────────────
  • By.CSS_SELECTOR  → campos de email/password, botón login
  • By.XPATH         → texto dinámico en el header
  • By.DATA-QA       → atributos data-qa del sitio
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import take_screenshot

BASE_URL = "https://automationexercise.com"


class TestLoginCorrecto:
    """
    Clase de prueba para el flujo de inicio de sesión válido.
    """

    # ── Credenciales válidas (actualizar con cuenta real) ────────────────────
    EMAIL_VALIDO    = "ana@gmail.com"   # ← Reemplazar con email real
    PASSWORD_VALIDO = "TestPass@123"               # ← Reemplazar con password real
    NOMBRE_USUARIO  = "Ana García"                  # ← Reemplazar con nombre registrado

    def test_login_exitoso(self, driver):
        """
        TC-002: Inicio de sesión con credenciales válidas.
        Valida que el usuario acceda correctamente y el header lo identifique.
        """
        wait = WebDriverWait(driver, 15)

        # ── PASO 1: Abrir página principal ───────────────────────────────────
        driver.get(BASE_URL)

        # ASSERT: Verificar que la página cargó correctamente
        assert "Automation Exercise" in driver.title, \
            f"❌ Título incorrecto: {driver.title}"

        take_screenshot(driver, "login_01_pagina_principal")
        print(f"\n✅ PASO 1 – Página principal cargada. URL: {driver.current_url}")

        # ── PASO 2: Navegar a Login / Signup ─────────────────────────────────
        btn_login = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a[href='/login']")
            )
        )
        btn_login.click()

        # ASSERT: Confirmar que estamos en la página de login
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url, \
            f"❌ No se navegó a /login. URL actual: {driver.current_url}"

        take_screenshot(driver, "login_02_pagina_login")
        print(f"✅ PASO 2 – Navegación a Login exitosa. URL: {driver.current_url}")

        # ── PASO 3: Verificar que el formulario "Login to your account" existe ─
        titulo_login = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(),'Login to your account')]")
            )
        )

        # ASSERT: El título del formulario de login es visible
        assert titulo_login.is_displayed(), \
            "❌ El formulario 'Login to your account' no está visible"

        print(f"✅ PASO 3 – Formulario encontrado: '{titulo_login.text}'")

        # ── PASO 4: Ingresar credenciales válidas ────────────────────────────
        campo_email = driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='login-email']"
        )
        campo_email.clear()
        campo_email.send_keys(self.EMAIL_VALIDO)

        campo_password = driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='login-password']"
        )
        campo_password.clear()
        campo_password.send_keys(self.PASSWORD_VALIDO)

        take_screenshot(driver, "login_03_credenciales_ingresadas")
        print(f"✅ PASO 4 – Credenciales ingresadas. Email: {self.EMAIL_VALIDO}")

        # ── PASO 5: Clic en botón Login ──────────────────────────────────────
        btn_submit = driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='login-button']"
        )
        btn_submit.click()

        print("✅ PASO 5 – Botón Login presionado")

        # ── PASO 6: VALIDAR – Header "Logged in as <nombre>" ─────────────────
        texto_logueado = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(),'Logged in as')]")
            )
        )

        take_screenshot(driver, "login_04_sesion_activa")

        # ASSERT PRINCIPAL: El texto "Logged in as" aparece en el header
        assert texto_logueado.is_displayed(), \
            "❌ No aparece 'Logged in as' en el header. Login fallido."

        print(f"✅ PASO 6 – ASSERT EXITOSO: '{texto_logueado.text}'")

        # ── PASO 7: Validar URL y estado de sesión ───────────────────────────
        url_actual = driver.current_url

        # ASSERT: La URL ya no es /login (sesión activa redirige al home)
        assert "/login" not in url_actual, \
            f"❌ Sigue en /login tras autenticación. URL: {url_actual}"

        # ASSERT EXTRA: El nombre del usuario aparece en el header
        if self.NOMBRE_USUARIO:
            assert self.NOMBRE_USUARIO in texto_logueado.text, \
                f"❌ Nombre '{self.NOMBRE_USUARIO}' no encontrado en '{texto_logueado.text}'"
            print(f"✅ PASO 7 – ASSERT EXITOSO: Nombre de usuario confirmado en header")

        take_screenshot(driver, "login_05_validacion_final")
        print(f"✅ PASO 7 – URL tras login: {url_actual}")
        print("\n🎉 TEST TC-002 COMPLETADO EXITOSAMENTE\n")

    def test_login_redirige_correctamente(self, driver):
        """
        TC-002B: Verificar que después del login la URL sea la correcta
        y que el botón de Logout esté disponible (sesión activa).
        """
        wait = WebDriverWait(driver, 15)

        # Ir directo a la página de login
        driver.get(f"{BASE_URL}/login")
        take_screenshot(driver, "login_b_01_inicio")

        # Ingresar credenciales
        wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[data-qa='login-email']")
            )
        ).send_keys(self.EMAIL_VALIDO)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='login-password']"
        ).send_keys(self.PASSWORD_VALIDO)

        driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='login-button']"
        ).click()

        # ASSERT: El enlace de "Logout" aparece cuando hay sesión activa
        btn_logout = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "a[href='/logout']")
            )
        )

        # ASSERT: Logout disponible = sesión iniciada correctamente
        assert btn_logout.is_displayed(), \
            "❌ El botón Logout no aparece. La sesión no se inició correctamente."

        take_screenshot(driver, "login_b_02_logout_visible")
        print(f"\n✅ TC-002B ASSERT EXITOSO: Botón Logout visible → sesión activa confirmada")
        print("🎉 TEST TC-002B COMPLETADO EXITOSAMENTE\n")

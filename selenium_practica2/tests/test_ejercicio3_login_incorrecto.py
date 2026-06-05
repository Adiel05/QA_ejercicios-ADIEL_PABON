"""
═══════════════════════════════════════════════════════════════
  Práctica 2 – Ejercicio 3: Inicio de Sesión Incorrecto
  Sitio: https://automationexercise.com
═══════════════════════════════════════════════════════════════

  OBJETIVO
  ─────────
  Automatizar un login inválido y validar el mensaje de error
  mostrado por la aplicación.

  FLUJO AUTOMATIZADO
  ──────────────────
  1. Abrir la página principal
  2. Navegar a Login / Signup
  3. Ingresar credenciales INCORRECTAS (email/password inválidos)
  4. Hacer clic en el botón Login
  5. Validar que aparece el mensaje de error correcto
  6. Validar que NO hay sesión activa (sin "Logged in as")
  7. Validar que la URL sigue siendo /login

  CASOS DE PRUEBA INCLUIDOS
  ──────────────────────────
  • TC-003A: Email inexistente + contraseña cualquiera
  • TC-003B: Email válido + contraseña incorrecta
  • TC-003C: Ambos campos vacíos

  LOCALIZADORES UTILIZADOS
  ─────────────────────────
  • By.CSS_SELECTOR  → campos, botón, párrafos de error
  • By.XPATH         → texto del mensaje de error dinámico
  • By.DATA-QA       → atributos data-qa del sitio
"""

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from conftest import take_screenshot

BASE_URL = "https://automationexercise.com"

# ── Mensaje de error esperado ────────────────────────────────────────────────
MENSAJE_ERROR_ESPERADO = "Your email or password is incorrect!"


class TestLoginIncorrecto:
    """
    Clase de prueba para el flujo de inicio de sesión con credenciales inválidas.
    Valida los mensajes de error y que la sesión NO se inicia.
    """

    def test_login_email_incorrecto(self, driver):
        """
        TC-003A: Login con email que no existe en el sistema.
        Valida el mensaje de error 'Your email or password is incorrect!'
        """
        wait = WebDriverWait(driver, 15)

        # ── PASO 1: Abrir página principal ───────────────────────────────────
        driver.get(BASE_URL)
        assert "Automation Exercise" in driver.title, \
            f"❌ Título incorrecto: {driver.title}"

        take_screenshot(driver, "login_inc_01_pagina_principal")
        print(f"\n✅ PASO 1 – Página principal cargada")

        # ── PASO 2: Navegar a Login ──────────────────────────────────────────
        wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/login']"))
        ).click()

        wait.until(EC.url_contains("/login"))
        take_screenshot(driver, "login_inc_02_pagina_login")
        print("✅ PASO 2 – Navegación a Login exitosa")

        # ── PASO 3: Ingresar credenciales INCORRECTAS ────────────────────────
        email_invalido    = "usuario_noexiste_xyz@falso.com"
        password_invalida = "ClaveIncorrecta999"

        campo_email = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[data-qa='login-email']")
            )
        )
        campo_email.clear()
        campo_email.send_keys(email_invalido)

        campo_password = driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='login-password']"
        )
        campo_password.clear()
        campo_password.send_keys(password_invalida)

        take_screenshot(driver, "login_inc_03_credenciales_invalidas")
        print(f"✅ PASO 3 – Credenciales inválidas ingresadas: {email_invalido}")

        # ── PASO 4: Clic en botón Login ──────────────────────────────────────
        driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='login-button']"
        ).click()

        print("✅ PASO 4 – Botón Login presionado")

        # ── PASO 5: VALIDAR – Mensaje de error aparece ───────────────────────
        mensaje_error = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[contains(text(),'Your email or password is incorrect')]")
            )
        )

        take_screenshot(driver, "login_inc_04_mensaje_error")

        # ASSERT PRINCIPAL: El mensaje de error es visible
        assert mensaje_error.is_displayed(), \
            "❌ El mensaje de error NO está visible en pantalla"

        # ASSERT: El texto del error contiene el mensaje esperado
        assert MENSAJE_ERROR_ESPERADO in mensaje_error.text, \
            f"❌ Mensaje esperado: '{MENSAJE_ERROR_ESPERADO}'\n" \
            f"   Mensaje obtenido: '{mensaje_error.text}'"

        print(f"✅ PASO 5 – ASSERT EXITOSO: Mensaje de error → '{mensaje_error.text}'")

        # ── PASO 6: Validar que NO hay sesión activa ─────────────────────────
        try:
            wait_corto = WebDriverWait(driver, 3)
            wait_corto.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//a[contains(text(),'Logged in as')]")
                )
            )
            # Si llegamos aquí, el assert falla (NO debería haber sesión)
            assert False, "❌ Se encontró 'Logged in as' — la sesión se inició incorrectamente"
        except TimeoutException:
            # Correcto: no hay sesión activa
            print("✅ PASO 6 – ASSERT EXITOSO: Sin sesión activa (correcto)")

        # ── PASO 7: Validar que la URL sigue siendo /login ───────────────────
        assert "/login" in driver.current_url, \
            f"❌ La URL cambió a '{driver.current_url}'. Se esperaba que permaneciera en /login"

        take_screenshot(driver, "login_inc_05_permanece_en_login")
        print(f"✅ PASO 7 – ASSERT EXITOSO: URL sigue siendo '{driver.current_url}'")
        print("\n🎉 TEST TC-003A COMPLETADO EXITOSAMENTE\n")

    def test_login_password_incorrecta(self, driver):
        """
        TC-003B: Login con email existente pero contraseña incorrecta.
        Valida que el mismo mensaje de error aparece (seguridad: no revela si el email existe).
        """
        wait = WebDriverWait(driver, 15)

        driver.get(f"{BASE_URL}/login")
        take_screenshot(driver, "login_inc_b_01_inicio")

        # Email que podría existir, pero con contraseña incorrecta
        email_existente   = "usuario_test@mailtest.com"
        password_invalida = "ClaveCompletamenteMal!"

        campo_email = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[data-qa='login-email']")
            )
        )
        campo_email.send_keys(email_existente)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='login-password']"
        ).send_keys(password_invalida)

        take_screenshot(driver, "login_inc_b_02_credenciales")

        driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='login-button']"
        ).click()

        # ASSERT: Mismo mensaje de error (el sitio no distingue si el email existe)
        mensaje_error = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[contains(text(),'Your email or password is incorrect')]")
            )
        )

        take_screenshot(driver, "login_inc_b_03_error_password")

        assert mensaje_error.is_displayed(), \
            "❌ Mensaje de error no visible con password incorrecta"

        assert MENSAJE_ERROR_ESPERADO in mensaje_error.text, \
            f"❌ Texto de error inesperado: '{mensaje_error.text}'"

        print(f"\n✅ TC-003B ASSERT EXITOSO: '{mensaje_error.text}'")
        print("🎉 TEST TC-003B COMPLETADO EXITOSAMENTE\n")

    def test_login_campos_vacios(self, driver):
        """
        TC-003C: Intentar login con todos los campos vacíos.
        Valida que el navegador o el sitio impiden el envío del formulario vacío.
        """
        wait = WebDriverWait(driver, 15)

        driver.get(f"{BASE_URL}/login")

        campo_email = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[data-qa='login-email']")
            )
        )

        # Verificar que el campo tiene el atributo 'required' (validación HTML5)
        atributo_required = campo_email.get_attribute("required")

        take_screenshot(driver, "login_inc_c_01_campos_vacios")

        # ASSERT: El campo email tiene validación required
        # (el formulario no se envía si está vacío)
        assert atributo_required is not None or atributo_required == "true", \
            "❌ El campo email no tiene atributo 'required'"

        print(f"\n✅ TC-003C ASSERT EXITOSO: Campo email tiene 'required' = '{atributo_required}'")

        # Intentar hacer clic en el botón con campos vacíos
        btn_login = driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='login-button']"
        )
        btn_login.click()

        # ASSERT: La URL no cambió (no se envió el formulario)
        assert "/login" in driver.current_url, \
            f"❌ Formulario vacío fue enviado. URL: {driver.current_url}"

        take_screenshot(driver, "login_inc_c_02_url_no_cambio")
        print(f"✅ TC-003C ASSERT EXITOSO: URL permanece en login con campos vacíos")
        print("🎉 TEST TC-003C COMPLETADO EXITOSAMENTE\n")

"""
═══════════════════════════════════════════════════════════════
  Práctica 2 – Ejercicio 1: Registro de Usuario
  Sitio: https://automationexercise.com
═══════════════════════════════════════════════════════════════

  OBJETIVO
  ─────────
  Automatizar el registro completo de un nuevo usuario y validar
  que la cuenta haya sido creada correctamente.

  FLUJO AUTOMATIZADO
  ──────────────────
  1. Abrir la página principal
  2. Hacer clic en "Signup / Login"
  3. Ingresar nombre y email en el formulario "New User Signup"
  4. Completar el formulario de registro con todos los datos
  5. Enviar el formulario
  6. Validar el mensaje "ACCOUNT CREATED!"
  7. Continuar y verificar que el usuario está logueado

  LOCALIZADORES UTILIZADOS
  ─────────────────────────
  • By.CSS_SELECTOR  → botones, inputs, selects
  • By.XPATH         → textos dinámicos y encabezados
  • By.NAME          → campos de formulario por atributo name
"""

import pytest
import time
import random
import string
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import take_screenshot

BASE_URL = "https://automationexercise.com"


class TestRegistroUsuario:
    """
    Clase de prueba para el flujo de registro de nuevo usuario.
    """

    # ── Datos de prueba ──────────────────────────────────────────────────────
    NOMBRE      = "Ana García"
    EMAIL       = "ana@gmail.com"
    PASSWORD    = "TestPass@123"
    FIRST_NAME  = "Ana"
    LAST_NAME   = "García"
    COMPANY     = "QA Automation Corp"
    ADDRESS1    = "Av. Principal 456"
    ADDRESS2    = "Piso 3"
    COUNTRY     = "United States"
    STATE       = "California"
    CITY        = "Los Angeles"
    ZIPCODE     = "90001"
    MOBILE      = "+1-555-9876"

    def test_registro_nuevo_usuario(self, driver):
        """
        TC-001: Registro completo de usuario nuevo.
        Valida que el mensaje 'ACCOUNT CREATED!' aparezca tras el registro.
        """
        wait = WebDriverWait(driver, 15)

        # ── PASO 1: Abrir página principal ───────────────────────────────────
        driver.get(BASE_URL)
        assert "Automation Exercise" in driver.title, \
            f"❌ Título incorrecto: {driver.title}"

        take_screenshot(driver, "01_pagina_principal")
        print(f"\n✅ PASO 1 – Página principal cargada. Título: '{driver.title}'")

        # ── PASO 2: Navegar a Signup / Login ─────────────────────────────────
        btn_signup_login = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a[href='/login']")
            )
        )
        btn_signup_login.click()

        take_screenshot(driver, "02_pagina_login_signup")
        print("✅ PASO 2 – Navegación a Signup/Login exitosa")

        # ── PASO 3: Ingresar nombre y email en "New User Signup" ─────────────
        campo_nombre = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "input[data-qa='signup-name']")
            )
        )
        campo_nombre.clear()
        campo_nombre.send_keys(self.NOMBRE)

        campo_email = driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='signup-email']"
        )
        campo_email.clear()
        campo_email.send_keys(self.EMAIL)

        take_screenshot(driver, "03_form_signup_lleno")
        print(f"✅ PASO 3 – Datos de signup ingresados. Email: {self.EMAIL}")

        btn_signup = driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='signup-button']"
        )
        btn_signup.click()

        # ── PASO 4: Completar formulario de información personal ─────────────
        # Título (Mr. / Mrs.)
        radio_mr = wait.until(
            EC.element_to_be_clickable((By.ID, "id_gender1"))
        )
        radio_mr.click()

        # Contraseña
        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='password']"
        ).send_keys(self.PASSWORD)

        # Fecha de nacimiento
        Select(
            driver.find_element(By.CSS_SELECTOR, "select[data-qa='days']")
        ).select_by_value("15")

        Select(
            driver.find_element(By.CSS_SELECTOR, "select[data-qa='months']")
        ).select_by_value("6")

        Select(
            driver.find_element(By.CSS_SELECTOR, "select[data-qa='years']")
        ).select_by_value("1995")

        # Checkboxes opcionales
        chk_newsletter = driver.find_element(By.ID, "newsletter")
        if not chk_newsletter.is_selected():
            chk_newsletter.click()

        chk_optin = driver.find_element(By.ID, "optin")
        if not chk_optin.is_selected():
            chk_optin.click()

        # Datos de dirección
        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='first_name']"
        ).send_keys(self.FIRST_NAME)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='last_name']"
        ).send_keys(self.LAST_NAME)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='company']"
        ).send_keys(self.COMPANY)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='address']"
        ).send_keys(self.ADDRESS1)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='address2']"
        ).send_keys(self.ADDRESS2)

        Select(
            driver.find_element(By.CSS_SELECTOR, "select[data-qa='country']")
        ).select_by_visible_text(self.COUNTRY)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='state']"
        ).send_keys(self.STATE)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='city']"
        ).send_keys(self.CITY)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='zipcode']"
        ).send_keys(self.ZIPCODE)

        driver.find_element(
            By.CSS_SELECTOR, "input[data-qa='mobile_number']"
        ).send_keys(self.MOBILE)

        take_screenshot(driver, "04_form_registro_completo")
        print("✅ PASO 4 – Formulario de registro completamente lleno")

        # ── PASO 5: Enviar formulario ────────────────────────────────────────
        btn_create = driver.find_element(
            By.CSS_SELECTOR, "button[data-qa='create-account']"
        )
        btn_create.click()

        # ── PASO 6: VALIDAR – Mensaje "ACCOUNT CREATED!" ─────────────────────
        encabezado_creado = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[contains(text(),'Account Created')]")
            )
        )

        take_screenshot(driver, "05_cuenta_creada_exitosa")
        print("✅ PASO 5 – Formulario enviado")

        # ── ASSERTS PRINCIPALES ──────────────────────────────────────────────
        assert encabezado_creado.is_displayed(), \
            "❌ El encabezado 'Account Created' no está visible"

        texto_confirmacion = encabezado_creado.text.upper()
        assert "ACCOUNT CREATED" in texto_confirmacion, \
            f"❌ Texto esperado 'ACCOUNT CREATED' no encontrado. Obtenido: '{texto_confirmacion}'"

        print(f"✅ PASO 6 – ASSERT EXITOSO: Mensaje encontrado → '{encabezado_creado.text}'")

        # ── PASO 7: Continuar y verificar sesión activa ──────────────────────
        btn_continue = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "a[data-qa='continue-button']")
            )
        )
        btn_continue.click()

        # Verificar que el header muestra "Logged in as <nombre>"
        texto_logueado = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, f"//a[contains(text(),'Logged in as')]")
            )
        )

        take_screenshot(driver, "06_usuario_logueado_tras_registro")

        assert texto_logueado.is_displayed(), \
            "❌ El texto 'Logged in as' no aparece en el header"
        assert self.NOMBRE in texto_logueado.text, \
            f"❌ Nombre '{self.NOMBRE}' no encontrado en '{texto_logueado.text}'"

        print(f"✅ PASO 7 – ASSERT EXITOSO: Usuario logueado → '{texto_logueado.text}'")
        print("\n🎉 TEST TC-001 COMPLETADO EXITOSAMENTE\n")

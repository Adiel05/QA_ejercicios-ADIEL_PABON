*** Settings ***
Resource    ../variables/variables.robot
Resource    ../keywords/keywords.robot

*** Test Cases ***
Login Incorrecto

    Abrir Sitio

    Click Link    Signup / Login

    Input Text
    ...    xpath=//input[@data-qa='login-email']
    ...    ${CORREO_INVALIDO}

    Input Text
    ...    xpath=//input[@data-qa='login-password']
    ...    ${PASSWORD_INVALIDA}

    Click Button
    ...    xpath=//button[@data-qa='login-button']

    Page Should Contain
    ...    Your email or password is incorrect!

    Page Should Contain Element
    ...    xpath=//p[contains(text(),'incorrect')]

    Tomar Evidencia
    ...    login_incorrecto

    Cerrar Sitio
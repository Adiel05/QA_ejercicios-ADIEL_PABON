*** Settings ***
Resource    ../variables/variables.robot
Resource    ../keywords/keywords.robot

*** Test Cases ***
Login Correcto

    Abrir Sitio

    Click Link    Signup / Login

    Input Text
    ...    xpath=//input[@data-qa='login-email']
    ...    ${CORREO_VALIDO}

    Input Text
    ...    xpath=//input[@data-qa='login-password']
    ...    ${PASSWORD_VALIDA}

    Click Button
    ...    xpath=//button[@data-qa='login-button']

    Page Should Contain    Logged in as

    Element Should Be Visible
    ...    xpath=//*[contains(text(),'Logout')]

    Tomar Evidencia    login_correcto

    Cerrar Sitio
*** Settings ***
Library    SeleniumLibrary

*** Keywords ***

Abrir Sitio
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window

Cerrar Sitio
    Close Browser

Tomar Evidencia
    [Arguments]    ${nombre}
    Capture Page Screenshot    ../screenshots/${nombre}.png
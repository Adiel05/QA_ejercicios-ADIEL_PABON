*** Settings ***
Resource    ../variables/variables.robot
Resource    ../keywords/keywords.robot

*** Test Cases ***
Suscripcion Exitosa

    Abrir Sitio

    Execute Javascript
    ...    window.scrollTo(0, document.body.scrollHeight)

    Input Text
    ...    id=susbscribe_email
    ...    prueba@gmail.com

    Click Element
    ...    id=subscribe

    Wait Until Page Contains
    ...    You have been successfully subscribed!

    Page Should Contain
    ...    You have been successfully subscribed!

    Element Should Be Visible
    ...    xpath=//*[contains(text(),'successfully subscribed')]

    Tomar Evidencia
    ...    suscripcion

    Cerrar Sitio
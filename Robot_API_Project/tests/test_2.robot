*** Settings ***
Resource        ../Resources/equipment_keywords.resource
Suite Setup     Create API Session

*** Test Cases ***
TC1_GETAll
    log To Console      Test1 Started
    ${response}=       Get All Equipment
    ${Data}=       Set Variable   ${response.json()}
    Should Be Equal As Integers     ${response.status_code}     200
    Length Should Be        ${Data}     20
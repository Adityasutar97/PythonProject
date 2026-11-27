*** Settings ***
Library    RequestsLibrary
Library    Collections

*** Variables ***
${BASE_URL}    http://127.0.0.1:5000


*** Keywords ***
Create API Session
    Create Session      Equipment_API       ${BASE_URL}

*** Test Cases ***
TC001_Test Get All Equipment
    Create API Session
    Get All Equipment
    Should Be Equal As Integers     ${response.status_code}      200
    Log To Console      ${response.json()}
TC002_Test_GET_one
    Create API Session
    ${response} =       GET On Session     Equipment_API       /api/equipment/101
    Should Be Equal As Integers     ${response.status_code}     200
    ${Data} =       Set Variable       ${response.json()}
    Should Be Equal As Integers     ${Data}[id]     101
    Should Be Equal As Strings      ${Data}[name]       Flight Control Unit
    Should Be Equal As Strings      ${Data}[type]       FCU
    Should Be Equal As Strings      ${Data}[status]     Operational
    Log To Console      ${response.json()}
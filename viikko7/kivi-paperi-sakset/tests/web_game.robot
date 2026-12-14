*** Settings ***
Library           RequestsLibrary
Suite Setup       Create Session    game    http://127.0.0.1:5000    timeout=5    max_retries=0
Suite Teardown    Delete All Sessions
Test Teardown     End Game

*** Test Cases ***
Game Modes Are Available
    ${response}=    GET On Session    game    /
    Should Contain    ${response.text}    vähintään kolmeen voittoon
    Should Contain    ${response.text}    Ihminen vs. ihminen
    Should Contain    ${response.text}    Tavallinen tekoaly
    Should Contain    ${response.text}    Parannettu tekoaly

Result Area Is Reserved Before First Move
    Start Game    tekoaly
    ${page}=    GET On Session    game    /
    Should Contain    ${page.text}    <section class="tulos" aria-live="polite">
    Should Contain    ${page.text}    class="tulos-paikka" aria-hidden="true"
    ${styles}=    GET On Session    game    /static/style.css
    Should Contain    ${styles.text}    .tulos {
    Should Contain    ${styles.text}    min-height: 8rem;

Basic AI Round Updates Score And Shows Loss
    Start Game    tekoaly
    &{form}=    Create Dictionary    siirto=k
    ${response}=    POST On Session    game    /siirto    data=${form}
    Should Contain    ${response.text}    Pelitilanne: 0 - 1
    Should Contain    ${response.text}    Toinen pelaaja voitti

Improved AI Round Shows Draw
    Start Game    parannettu_tekoaly
    &{form}=    Create Dictionary    siirto=k
    ${response}=    POST On Session    game    /siirto    data=${form}
    Should Contain    ${response.text}    Tasapelit: 1
    Should Contain    ${response.text}    Tasapeli

Two Players Complete A Round
    Start Game    kaksinpeli
    &{first_form}=    Create Dictionary    siirto=k
    ${first_response}=    POST On Session    game    /siirto    data=${first_form}
    Should Contain    ${first_response.text}    Toisen pelaajan vuoro
    &{second_form}=    Create Dictionary    siirto=s
    ${second_response}=    POST On Session    game    /siirto    data=${second_form}
    Should Contain    ${second_response.text}    Pelitilanne: 1 - 0
    Should Contain    ${second_response.text}    Ensimmäinen pelaaja voitti

Invalid Move Is Rejected Without Changing Score
    Start Game    tekoaly
    &{form}=    Create Dictionary    siirto=x
    ${response}=    POST On Session    game    /siirto    data=${form}    expected_status=any
    Should Be Equal As Integers    ${response.status_code}    400
    Should Contain    ${response.text}    Valitse kivi, paperi tai sakset.
    Should Contain    ${response.text}    Pelitilanne: 0 - 0

Ending Game Returns To Mode Selection
    Start Game    tekoaly
    ${response}=    POST On Session    game    /lopeta
    Should Contain    ${response.text}    Valitse pelitila

First Player Wins After Three Wins And Further Moves Are Rejected
    Start Game    tekoaly
    FOR    ${move}    IN    s    k    p
        &{form}=    Create Dictionary    siirto=${move}
        ${response}=    POST On Session    game    /siirto    data=${form}
    END
    Should Contain    ${response.text}    Pelitilanne: 3 - 0
    Should Contain    ${response.text}    Ensimmäinen pelaaja voitti pelin!
    Should Not Contain    ${response.text}    name="siirto"
    &{form}=    Create Dictionary    siirto=k
    ${rejected}=    POST On Session    game    /siirto    data=${form}    expected_status=any
    Should Be Equal As Integers    ${rejected.status_code}    400
    Should Contain    ${rejected.text}    Pelitilanne: 3 - 0

Second Player Wins After Three Wins
    Start Game    tekoaly
    FOR    ${move}    IN    k    p    s
        &{form}=    Create Dictionary    siirto=${move}
        ${response}=    POST On Session    game    /siirto    data=${form}
    END
    Should Contain    ${response.text}    Pelitilanne: 0 - 3
    Should Contain    ${response.text}    Toinen pelaaja voitti pelin!
    Should Not Contain    ${response.text}    name="siirto"

A Three To Two Score Is Not Enough To End The Game
    Start Game    tekoaly
    FOR    ${move}    IN    s    p    p    k    k
        &{form}=    Create Dictionary    siirto=${move}
        ${response}=    POST On Session    game    /siirto    data=${form}
    END
    Should Contain    ${response.text}    Pelitilanne: 3 - 2
    Should Not Contain    ${response.text}    voitti pelin!
    Should Contain    ${response.text}    name="siirto"
    &{form}=    Create Dictionary    siirto=p
    ${response}=    POST On Session    game    /siirto    data=${form}
    Should Contain    ${response.text}    Pelitilanne: 4 - 2
    Should Contain    ${response.text}    Ensimmäinen pelaaja voitti pelin!
    Should Not Contain    ${response.text}    name="siirto"

*** Keywords ***
Start Game
    [Arguments]    ${mode}
    &{form}=    Create Dictionary    moodi=${mode}
    ${response}=    POST On Session    game    /peli    data=${form}
    Should Contain    ${response.text}    Pelitila:

End Game
    POST On Session    game    /lopeta    expected_status=any

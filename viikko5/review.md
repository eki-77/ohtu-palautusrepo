## Koodin katselmointi tekoälyn avulla

Kokeilin ekaa kertaa katselmointia copilotilla. Alussa oli jälleen hankaluuksia, koska github ei antanut katselmoijien listalle copilot-vaihtoehtoa. Copilotilta kyselin, mikä mättää, ja kävi ilmi että Education-lisenssini ei ollutkaan githubissa aktiivisena, vaikka sen on ollut VS Codessa aktiivinen jo pitkään. Aktivointi oli sitten oikean sivun löydyttyä helppo juttu, ja katselmointi pystyi etenemään.

Muutaman minuutin se raksutti, ja löysi ongelman, joka tosin oli jo alkuperäisessä koodissa. Korjasin ongelman VS Codessa, tein commitin ja pushasin sen. Sitten merkitsin kommentin ratkaistuksi ja mergesin.

En osaa hirveästi arvioida katselmointia näin yksittäistapauksen perusteella. Oletin, että se olisi puuttunut siihen, että en uudelleenfaktoroinut sitä kovinkaan raskaasti vaikka syytä ehkä olisi ollut. Koodi kyllä lyheni ja selkeytyi. Löysi tosiaan yhden ongelman, joka liittyi else-lauseeseen, jossa tarkistetaan vain saiko pelaaja1 pisteen, ja jos ei saanut tai jotakin outoa tapahtui, annetaan se kyselemättä pelaaja2:lle. 

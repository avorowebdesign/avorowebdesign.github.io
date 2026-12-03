# Ravenberg ontwerp 1: bronbestanden

Bouwen: `python3 bouw.py ../ontwerp-1 && cp app.js ../ontwerp-1/`

- `data.py`: diensten en plaatsen (teksten, wijken, netnummers, Pexels-foto's)
- `reviews.py`: de 40 reviews van de klant
- `basis.css` + `extra.css`: stijl (wordt in elke pagina gezet)
- Map begint met `_`, dus GitHub Pages zet hem niet online.

## Altijd testen voor publiceren
`npm i puppeteer-core && node test-breedte.js <map met de html>`: laadt elke pagina op 5 schermbreedtes en meldt alles wat breder is dan het scherm.
Les 3 dec: verborgen tekst (`.vh`, position:absolute) in de review-schuifbalk maakte de pagina op iPhones 4x te breed. Een gewone schermafbeelding liet dat niet zien.

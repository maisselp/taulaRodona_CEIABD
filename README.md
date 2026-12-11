# Presentació Taula Rodona FP — Jornada CES d'IA i Big Data

Presentació web interactiva per a la moderació de la taula rodona **"Projectes integradors en el CES de IA i Big Data"**, dins de la jornada *"Bones pràctiques per al professorat del CES d’Intel·ligència Artificial i Big Data"* (**16/12/2026 · 12:20–13:00 · SEU Universitària La Nucia**).

## Participants

- **Moderació:** M. José Lozano (CEFIRE d'IA i Pensament Computacional)
- **CIPFP Mislata:** Luis García Bonifaz
- **IES Serra Perenxisa (Torrent):** Jose Miguel Blázquez Soriano
- **IES Eduardo Primo Marqués (Carlet):** David Martínez Peña

## Contingut de la carpeta

- `AI-Secrett_-_Maisse.html`: Fitxer principal de la presentació (HTML, CSS i JavaScript autocontinguts).
- `logos/`: Carpeta amb els logotips oficials per a integrar a la presentació:
  - `generalitat-oficial.svg`
  - `logo-conselleria.png`
- `AGENTS.md`: Instruccions i context tècnic per a treballar amb assistents d'IA en este projecte.

## Funcionalitats principals de la presentació

- **7 diapositives horitzontals:** Portada institucional, Presentació dels centres, Bloc 1 (Metodologia i Aterratge), Bloc 2 (La Cara B de la IA a l'Aula), Bloc 3 (Debat Flash), Bloc 4 (La Ronda del Consell d'Or) i Tancament.
- **Temporitzador global (40:00):** Barra superior fixa amb botons d'inici/pausa i reinici.
- **Eines de moderació en directe:** Temporitzador de torn ràpid (*sprint*), control de torn de paraula per als centres i comptador interactiu per al debat.
- **Navegació còmoda:** Fletxes en pantalla, punts d'accés directe a la barra inferior i navegació amb teclat.

## Com obrir-la

1. Obri directament el fitxer `AI-Secrett_-_Maisse.html` amb qualsevol navegador web modern (Chrome, Edge, Firefox).
2. *(Opcional)* Si fas proves amb recursos locals o vols evitar restriccions del navegador amb `file://`, pots servir la carpeta amb un servidor local senzill, per exemple:
   ```powershell
   python -m http.server 8000
   ```
   i accedir a `http://localhost:8000/AI-Secrett_-_Maisse.html`.

> **Nota:** La presentació carrega tipografies de Google Fonts i icones de Lucide des d'un CDN, així que es recomana connexió a internet durant la projecció (o fer-ne una còpia local si s'ha d'usar *offline*).

## Properes millores previstes

- [x] Integrar els logos oficials de la Generalitat Valenciana / Conselleria (`logos/generalitat-oficial.svg` i `logos/logo-conselleria.png`) i les dades oficials del programa (`16/12/2026`, `12:20–13:00`, títol i ponents).
- [ ] Afegir els logos oficials pendents si escau (CEFIRE, La Nucía Ciudad del Deporte, Seu Universitària de la Marina Baixa).
- [ ] Ajustar blocs, preguntes o temps segons el guió definitiu de la moderació.
- [ ] Revisar la visualització final en format projector (16:9).

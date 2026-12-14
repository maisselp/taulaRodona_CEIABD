# AGENTS.md

Guia de treball per a agents d'IA que col·laboren en este projecte de presentació HTML per a la moderació d'una taula rodona.

## Context del projecte

- **Propòsit:** Presentació interactiva en un únic fitxer HTML (`AI-Secrett_-_Maisse.html`) per a moderar la taula rodona *"Projectes integradors en el CES de IA i Big Data"* dins de la jornada *"Bones pràctiques per al professorat del CES d’Intel·ligència Artificial i Big Data"* (16/12/2026, 12:20–13:00, SEU Universitària La Nucia, Formació Professional pública valenciana).
- **Moderació i ponents:** M. José Lozano (CEFIRE d'IA i Pensament Computacional), Luis García Bonifaz (CIPFP Mislata), José Miguel Blázquez (IES Serra Perenxisa) i David Martínez Peña (IES Eduardo Primo Marqués).
- **Idioma:** Valencià / Català (`lang="ca"`). Mantindre la coherència lingüística i el registre institucional/educatiu en tots els textos visibles i etiquetes `aria-label`.
- **Estat actual:** Integrats els logos oficials de la Generalitat Valenciana / Conselleria (`logos/generalitat-oficial.svg` i `logos/logo-conselleria.png`), el títol oficial, la data/franja horària i els noms complets dels ponents. Pendent ajustar blocs, preguntes o afegir la resta de logos oficials (CEFIRE, La Nucía, Seu Universitària) si l'usuari ho necessita.

## Estructura del repositori

- `AI-Secrett_-_Maisse.html` — Presentació completa (HTML + CSS + JS en un sol fitxer, ~1.800 línies).
- `logos/` — Recursos gràfics oficials:
  - `logos/generalitat-oficial.svg`
  - `logos/logo-conselleria.png`
- `README.md` — Documentació general i guia d'ús del projecte.

## Arquitectura de `AI-Secrett_-_Maisse.html`

- **Estil i tokens CSS:** Tema clar (*Carbon light*) adaptat a la identitat visual de la **Generalitat Valenciana** i el **CEFIRE d'IA i Pensament Computacional** (`:root` amb variables `--primary: #0b2d5b`, `--secondary: #1e6fb8`, `--tertiary: #22b8a0`, `--cefire-mint`, `--cefire-sky`, `--gva-gold`, `--gva-crimson`). Tipografies: `Outfit`, `IBM Plex Sans` i `IBM Plex Mono` (Google Fonts) + icones `lucide@1.43.0`.
- **Navegació horitzontal:** 8 diapositives (`TOTAL_SLIDES = 8`, `section.slide[data-slide="0..7"]`) dins de `.slides-viewport`, controlades per teclat, botons inferiors (`.hud-bottom`) i `scroll`.
  - `0` — Portada institucional (`.cover-logos-top`, títol, moderació).
  - `1` — Presentació dels centres protagonistes.
  - `2` — Bloc 1: Metodologia i Aterratge.
  - `3` — Bloc 2: La Cara B de la IA a l'Aula.
  - `4` — Pausa Visual: Vídeo-carrusel d'experiències (`fotos/`).
  - `5` — Bloc 3: Debat Flash (comptador de pols i 3 torns de resposta).
  - `6` — Bloc 4: La Ronda del Consell d'Or (temporitzador de torn/sprint).
  - `7` — Tancament, codis QR dels centres, agraïment i torn obert de preguntes (`.closing-footer` amb logos institucionals i llicència `CC BY-NC-SA 4.0`).
- **HUD i interactivitat JS:**
  - Temporitzador global de 40 minuts (`.hud-top`, `toggleGlobalTimer()`, `resetGlobalTimer()`).
  - Temporitzador de *sprint* (`selectSprintSpeaker()`, `toggleSprintTimer()`, `resetSprintTimer()`).
  - Selecció de torn de paraula (`toggleFloorCenter()`) i votació/pols (`votePulse()`, `resetPulse()`).
  - Persistència d'estat (`persistModerationState()`, `restoreModerationState()`).

## Regles per a futures modificacions

1. **Logos oficials:**
   - Substituir els SVG provisionals/placeholders de la portada (`.cover-logos-top`, línies ~1020-1063) i del peu de tancament (`.closing-footer`, línies ~1404-1436) pels fitxers reals de `logos/` quan l'usuari ho indique, o integrar-los mantenint proporcions, alineació i contrast sobre fons blanc (`#ffffff`).
   - Utilitzar rutes relatives (`logos/...`) o incrustació neta si es busca portabilitat en un sol fitxer, preguntant abans si es preferix enllaç relatiu o SVG/Base64 incrustat.
   - Conservar sempre els atributs `alt` descriptius (o `aria-hidden="true"` si van acompanyats de text).
2. **Integritat de la presentació:**
   - Si s'afegeixen o s'eliminen diapositives (`<section class="slide">`), actualitzar `data-slide`, la constant `TOTAL_SLIDES`, els botons `.nav-dot` dins de `#nav-dots` i el comptador `#slide-counter`.
   - No trencar la navegació horitzontal ni el disseny *responsive* en pantalla completa (16:9 / projector).
   - Preservar els temporitzadors, controls de moderació i dreceres de teclat existents.
3. **Estil del codi:**
   - Mantindre tot el CSS i JS autocontingut dins de `AI-Secrett_-_Maisse.html` llevat que l'usuari demane separar-lo en fitxers externs.
   - Reutilitzar les variables CSS definides a `:root` en lloc d'introduir colors arbitràris.
4. **Verificació visual:**
   - Després de fer canvis visuals o de logos, revisar la presentació al navegador (escriptori i mòbil/tauleta si escau) per comprovar que no hi ha desbordaments ni solapaments amb `.hud-top` i `.hud-bottom`.

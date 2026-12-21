# Pravila za agente u ovom repou

Važi za svakog agenta koji menja ovaj repo. Pre slanja promene pokreni provere iz `CONTRIBUTING.md`.

## Posle izmene skilla postavi-drugi-mozak

Stranica https://skendzic.dev/drugi-mozak služi `SKILL.md` i `PAKET.md` ovog skilla. Sajt ih preuzima sa `main` grane ovog repoa pri svakom buildu (`scripts/preuzmi-drugi-mozak.mjs` u repou sajta). Sajt se ne gradi sam kad se skill promeni.

1. Pre komita: posle izmene u `assets/vault/` ili `references/` pokreni `python3 scripts/paket_drugi_mozak.py`, da `PAKET.md` bude ažuran.
2. Kad izmena `samostalni-skillovi/postavi-drugi-mozak/SKILL.md` ili `PAKET.md` stigne na `main`, pokreni produkcijski build sajta na Netlify-ju. U klonu repoa sajta prvo proveri `netlify status`: projekat mora biti skendzic.dev. Ostale Netlify projekte i organizacije ne diraj. Build pokreni sa `netlify api createSiteBuild --data '{"site_id":"<Project Id iz netlify status>"}'` ili dugmetom Trigger deploy u podešavanjima projekta.
3. Kad deploy prođe, proveri da https://skendzic.dev/drugi-mozak/ daje 200 i da `/drugi-mozak/SKILL.md` i `/drugi-mozak/PAKET.md` imaju isti sha256 kao isti fajlovi na `raw.githubusercontent.com` (grana `main`).
4. Ako build padne, javi vlasniku grešku iz loga. Ništa ne vraćaj i ne menjaj sam.

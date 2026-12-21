# Povratak: isti folder u novom razgovoru

Drugi mozak radi samo ako agent u **novom** razgovoru radi u istom folderu. Agenti uglavnom čitaju `AGENTS.md` (ili `CLAUDE.md`, `GEMINI.md`) samo iz foldera u kojem su pokrenuti. Ovde je kako se taj folder otvara u svakom podržanom agentu. Korisniku daj samo red za njegov agent, njegovim rečima.

| Agent | Kako se otvara isti folder | Bez terminala |
|---|---|---|
| Claude desktop, Cowork | u polju za poruku dodaj folder `Drugi mozak` (dugme za folder) | da |
| Claude desktop, Code | izaberi folder `Drugi mozak` pri početku sesije | da |
| Claude Code u terminalu | uđi u folder (`cd`) pa pokreni `claude` | ne |
| Codex app ili IDE | otvori folder `Drugi mozak` kao projekat | da |
| Codex CLI | uđi u folder (`cd`) pa pokreni `codex` | ne |
| Gemini CLI | uđi u folder (`cd`) pa pokreni `gemini` | ne |
| Cursor, Antigravity, VS Code | File → Open Folder → `Drugi mozak` | da |

Napomene:

- **Codex CLI** pravila traži od korena projekta (obično git) do trenutnog foldera, a van git-a samo u trenutnom folderu. Vault nema git, pa mora da se pokrene baš u folderu `Drugi mozak`, ne u nekom iznad njega.
- **Claude Code** čita `CLAUDE.md` iz foldera u kojem je pokrenut i iz foldera iznad njega; `CLAUDE.md` upućuje na `AGENTS.md`.
- **Cowork** radi u folderu koji dodaš, ali nije potvrđeno da sam čita `CLAUDE.md` iz njega. Zato prva poruka može biti: „Radimo u folderu Drugi mozak. Pročitaj AGENTS.md."
- **Agent u browseru** (Gemini, ChatGPT i slični uz Drive ili OneDrive) može da pročita beleške, ali ne vodi folder.

## Provera

U novom razgovoru, u istom folderu, korisnik pita: „Šta sam zabeležio o <tema prve beleške>?"

Uspeh: agent odgovori i kaže iz koje beleške (`[[ime beleške]]`). Ako odgovori bez izvora, ili kaže da ne zna za folder, prva poruka iz napomene za Cowork popravlja stvar; ako ni to ne pomogne, agent nije pokrenut u pravom folderu.

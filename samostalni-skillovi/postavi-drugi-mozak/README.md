# Postavi drugi mozak

> **Za agenta:** ako ti je korisnik dao ovaj link, ne treba ništa da instaliraš. Pročitaj [`SKILL.md`](https://raw.githubusercontent.com/rskendzic/it-polako-skills/main/samostalni-skillovi/postavi-drugi-mozak/SKILL.md) i [`PAKET.md`](https://raw.githubusercontent.com/rskendzic/it-polako-skills/main/samostalni-skillovi/postavi-drugi-mozak/PAKET.md) i postavi drugi mozak po `SKILL.md`. U `PAKET.md` su svi šabloni i reference, pa drugi fajlovi nisu potrebni. Preuzmi ga doslovno (`curl -fsSL` ili `Invoke-WebRequest`), ne kroz alat koji sažima stranicu.

Folder sa beleškama na vašem računaru koji vi i agent delite. Beleške su obični tekstualni fajlovi; Obsidian je opcion.

## Kako da počnete

Nalepite agentu koji radi sa folderima na vašem računaru (Claude desktop sa Cowork-om, Claude Code, Codex, Gemini CLI, Cursor):

```text
Postavi mi drugi mozak po ovom skillu: https://github.com/rskendzic/it-polako-skills/tree/main/samostalni-skillovi/postavi-drugi-mozak
```

Agent prvo pita šta želite da sačuvate da vam bude pri ruci sledeći put, zapiše to i pokaže gde je. Ostala pitanja mogu i kasnije. Na kraju vam kaže kako da sutradan, u novom razgovoru, pitate „Šta sam zabeležio o …?".

Običan chat u pregledaču ne može da piše u fajlove na vašem računaru. Takav agent će to reći i ponuditi da napravi gotov folder za preuzimanje.

## Direktni linkovi

Za agenta koji ne može da pretražuje GitHub dovoljna su dva fajla:

- `SKILL.md`: https://raw.githubusercontent.com/rskendzic/it-polako-skills/main/samostalni-skillovi/postavi-drugi-mozak/SKILL.md
- `PAKET.md`: https://raw.githubusercontent.com/rskendzic/it-polako-skills/main/samostalni-skillovi/postavi-drugi-mozak/PAKET.md

## Za održavanje

`PAKET.md` se pravi iz `assets/vault/` i `references/`. Posle svake izmene tih fajlova pokrenite:

```bash
python3 scripts/paket_drugi_mozak.py
```

Test u `tests/test_postavi_drugi_mozak.py` pada ako `PAKET.md` nije ažuran.

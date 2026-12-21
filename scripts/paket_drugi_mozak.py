#!/usr/bin/env python3
"""Pravi PAKET.md: sve fajlove vaulta i reference u jednom fajlu.

Agent kome je korisnik dao samo link ne mora da preuzima desetine fajlova
(neki sa razmacima i kvačicama u imenu). Dovoljni su mu SKILL.md i PAKET.md.

Upotreba:
    python3 scripts/paket_drugi_mozak.py           # upiše PAKET.md
    python3 scripts/paket_drugi_mozak.py --provera  # izlaz 1 ako PAKET.md nije ažuran
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "samostalni-skillovi" / "postavi-drugi-mozak"
VAULT = SKILL / "assets" / "vault"
REFERENCES = SKILL / "references"
OUT = SKILL / "PAKET.md"
FENCE = "`````"

ZAGLAVLJE = """# Paket: postavi-drugi-mozak

Ovaj fajl pravi `scripts/paket_drugi_mozak.py` (u korenu repoa) iz `assets/vault/` i `references/`. Ne menjaj ga ručno.

## Za agenta

Ako ti je korisnik dao link na ovaj skill, ne treba ništa da instaliraš. Pročitaj `SKILL.md` i ovaj fajl, pa radi po `SKILL.md`.

- **Fajlovi vaulta** su ispod, svaki pod naslovom sa putanjom u vaultu. Napravi svaki fajl na toj putanji, sa tačno tim sadržajem (sadržaj je između dve ograde od po pet obrnutih apostrofa; same ograde ne idu u fajl).
- **Reference** (`references/…` u `SKILL.md`) su na kraju ovog fajla.
- **Prazni folderi** `Reference/`, `Isecci/`, `Dnevne/`, `Prilozi/` i `Arhiva/` nisu ovde; napravi ih po `SKILL.md`.
- Ako nemaš pristup fajlovima na korisnikovom računaru, vidi „Bez pristupa računaru" u `SKILL.md`.
"""


def blok(naslov: str, tekst: str) -> str:
    if FENCE in tekst:
        raise ValueError(f"{naslov} sadrži {FENCE}")
    if not tekst.endswith("\n"):
        tekst += "\n"
    return f"### `{naslov}`\n\n{FENCE}\n{tekst}{FENCE}\n"


def sastavi() -> str:
    delovi = [ZAGLAVLJE, "## Fajlovi vaulta\n"]
    for putanja in sorted(p for p in VAULT.rglob("*") if p.is_file()):
        rel = putanja.relative_to(VAULT).as_posix()
        delovi.append(blok(rel, putanja.read_text(encoding="utf-8")))
    delovi.append("## Reference\n")
    for putanja in sorted(REFERENCES.glob("*.md")):
        rel = putanja.relative_to(SKILL).as_posix()
        delovi.append(blok(rel, putanja.read_text(encoding="utf-8")))
    return "\n".join(delovi)


def main() -> int:
    tekst = sastavi()
    if "--provera" in sys.argv[1:]:
        if not OUT.is_file() or OUT.read_text(encoding="utf-8") != tekst:
            print("PAKET.md nije ažuran: pokreni scripts/paket_drugi_mozak.py")
            return 1
        print("PAKET.md je ažuran.")
        return 0
    OUT.write_text(tekst, encoding="utf-8")
    print(f"Upisano: {OUT.relative_to(SKILL)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

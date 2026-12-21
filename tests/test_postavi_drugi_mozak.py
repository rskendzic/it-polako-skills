import re
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "samostalni-skillovi" / "postavi-drugi-mozak"
FENCE = "`````"


def raspakuj(tekst: str) -> dict[str, str]:
    """Čita PAKET.md onako kako ga čita agent: naslov sa putanjom, pa sadržaj između ograda."""
    fajlovi: dict[str, str] = {}
    pattern = re.compile(r"^### `([^`]+)`\n\n" + FENCE + r"\n(.*?)" + FENCE + r"\n", re.DOTALL | re.MULTILINE)
    for putanja, sadrzaj in pattern.findall(tekst):
        fajlovi[putanja] = sadrzaj
    return fajlovi


class PaketTests(unittest.TestCase):
    def test_paket_je_azuran(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "paket_drugi_mozak.py"), "--provera"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_paket_vraca_iste_fajlove(self) -> None:
        fajlovi = raspakuj((SKILL / "PAKET.md").read_text(encoding="utf-8"))
        vault = SKILL / "assets" / "vault"
        ocekivano = {p.relative_to(vault).as_posix(): p for p in vault.rglob("*") if p.is_file()}
        for rel, putanja in ocekivano.items():
            with self.subTest(fajl=rel):
                self.assertIn(rel, fajlovi)
                self.assertEqual(fajlovi[rel], putanja.read_text(encoding="utf-8"))
        for ref in (SKILL / "references").glob("*.md"):
            rel = ref.relative_to(SKILL).as_posix()
            with self.subTest(fajl=rel):
                self.assertEqual(fajlovi.get(rel), ref.read_text(encoding="utf-8"))

    def test_skill_upucuje_na_paket(self) -> None:
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("PAKET.md", skill)
        self.assertIn("Bez pristupa računaru", skill)


if __name__ == "__main__":
    unittest.main()

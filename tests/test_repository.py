import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_SKILLS = {"iskristalisi-ideju", "pojasni-mi"}
STANDALONE_SKILLS = {"it-polako-montaza", "mesecni-finansijski-presek", "postavi-drugi-mozak"}
EXPECTED_SKILLS = PLUGIN_SKILLS | STANDALONE_SKILLS


def skill_dir(slug: str) -> Path:
    parent = "skills" if slug in PLUGIN_SKILLS else "samostalni-skillovi"
    return ROOT / parent / slug


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise AssertionError(f"Nedostaje YAML frontmatter: {path}")
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip('"')
    return values


class RepositoryContractTests(unittest.TestCase):
    def test_plugin_contains_only_plugin_skills(self) -> None:
        found = {
            path.parent.name
            for path in (ROOT / "skills").glob("*/SKILL.md")
        }
        self.assertEqual(found, PLUGIN_SKILLS)

    def test_standalone_skills_live_outside_plugin(self) -> None:
        found = {
            path.parent.name
            for path in (ROOT / "samostalni-skillovi").glob("*/SKILL.md")
        }
        self.assertEqual(found, STANDALONE_SKILLS)

    def test_skill_frontmatter_matches_agent_skills_spec(self) -> None:
        for slug in EXPECTED_SKILLS:
            path = skill_dir(slug) / "SKILL.md"
            values = frontmatter(path)
            self.assertEqual(values.get("name"), slug)
            self.assertGreater(len(values.get("description", "")), 20)
            self.assertLessEqual(len(values["description"]), 1024)
            self.assertEqual(values.get("license"), "MIT")

    def test_plugin_skill_versions_match_plugin_version(self) -> None:
        plugin_version = json.loads(
            (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )["version"]
        for slug in PLUGIN_SKILLS:
            text = (skill_dir(slug) / "SKILL.md").read_text(encoding="utf-8")
            with self.subTest(skill=slug):
                self.assertIn(f'  version: "{plugin_version}"', text)

    def test_claude_plugin_is_a_thin_wrapper(self) -> None:
        manifest = json.loads(
            (ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(manifest["name"], "it-polako-skills")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertNotIn("hooks", manifest)
        self.assertNotIn("mcpServers", manifest)

    def test_claude_marketplace_exposes_the_plugin(self) -> None:
        marketplace = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(marketplace["name"], "it-polako")
        self.assertEqual(marketplace["owner"]["name"], "IT Polako")
        self.assertEqual(len(marketplace["plugins"]), 1)
        self.assertEqual(marketplace["plugins"][0]["name"], "it-polako-skills")
        self.assertEqual(marketplace["plugins"][0]["source"], "./")

    def test_each_skill_has_codex_metadata(self) -> None:
        for slug in EXPECTED_SKILLS:
            metadata = skill_dir(slug) / "agents" / "openai.yaml"
            text = metadata.read_text(encoding="utf-8")
            self.assertIn("display_name:", text)
            self.assertIn("short_description:", text)
            self.assertIn("default_prompt:", text)

    def test_pojasni_mi_requires_explicit_codex_invocation(self) -> None:
        metadata = (
            ROOT / "skills" / "pojasni-mi" / "agents" / "openai.yaml"
        ).read_text(encoding="utf-8")
        self.assertIn("allow_implicit_invocation: false", metadata)

    def test_iskristalisi_ideju_handles_early_stop_and_ready_ideas(self) -> None:
        text = (ROOT / "skills" / "iskristalisi-ideju" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("traži završetak", text)
        self.assertIn("već dovoljno razrađena", text)
        self.assertIn("ne prolazi mehanički", text)

    def test_radni_nacrt_template_lives_in_skill_md(self) -> None:
        directory = ROOT / "skills" / "iskristalisi-ideju"
        text = (directory / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Šablon Radnog nacrta", text)
        self.assertIn("Sintetički primer", text)
        self.assertIn("Otvoreno pitanje", text)
        self.assertNotIn("references/", text)
        self.assertFalse((directory / "references").exists())

    def test_iskristalisi_ideju_questions_before_draft(self) -> None:
        text = (ROOT / "skills" / "iskristalisi-ideju" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for fragment in (
            "Ne otvaraj Radni nacrt na početku",
            "pokaži nacrt",
            "dosta",
            "Zašto je važno",
            "Šta menja",
            "Predlog odgovora",
            "Izvor",
            "nemam osnov",
            "Najviše tri pitanja",
            "HTML artifact",
            "Markdown u odgovoru",
            "traži saglasnost",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, text)

    def test_readme_has_copy_paste_install_and_run_examples(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        required = (
            "npx --yes skills@1.5.26 add rskendzic/it-polako-skills",
            "/plugin marketplace add rskendzic/it-polako-skills",
            "/plugin install it-polako-skills@it-polako",
            "/it-polako-skills:pojasni-mi",
            "/it-polako-skills:iskristalisi-ideju",
            "$pojasni-mi",
            "$iskristalisi-ideju",
            "mapa-razumevanja.html",
        )
        for fragment in required:
            with self.subTest(fragment=fragment):
                self.assertIn(fragment, readme)
        for slug in STANDALONE_SKILLS:
            with self.subTest(standalone=slug):
                self.assertNotIn(f"/it-polako-skills:{slug}", readme)
                self.assertIn(f"samostalni-skillovi/{slug}", readme)
        self.assertNotIn("skills@latest", readme)
        self.assertIn("--from skills-ref==0.1.1", readme)

    def test_new_idea_edge_case_evals_exist(self) -> None:
        cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        ids = {case["id"] for case in cases}
        self.assertTrue(
            {
                "ideja-korisnik-zavrsava",
                "ideja-vec-razradjena",
                "ideja-korisnik-ne-zna",
                "ideja-prerani-prd",
                "ideja-predlog-bez-osnova",
                "ideja-pokazi-nacrt",
                "ideja-nezavisna-pitanja",
            }.issubset(ids)
        )

    def test_pojasni_mi_keeps_modes_internal(self) -> None:
        text = (ROOT / "skills" / "pojasni-mi" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Idi u detalje", text)
        self.assertIn("Proveri me", text)
        self.assertNotIn("Uđi dublje", text)
        self.assertIn("eksplicit", text.lower())
        self.assertIn("lokal", text.lower())
        self.assertIn("putanju do direktorijuma ovog skilla", text)
        self.assertIn("apsolutnu putanju", text)
        self.assertIn("nije pravni savet", text)
        self.assertIn("rezervnu Mapu u markdownu", text)
        self.assertIn("ni kao fajl ni kao artifact", text)

    def test_pojasni_mi_has_type_specific_rules(self) -> None:
        refs = ROOT / "skills" / "pojasni-mi" / "references"
        expected = {
            "ugovori.md",
            "tabele.md",
            "kod.md",
            "dokumenti-i-dijagrami.md",
            "format-mape.md",
        }
        self.assertTrue(expected.issubset({p.name for p in refs.glob("*.md")}))

    def test_evals_use_only_synthetic_fixtures(self) -> None:
        cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 6)
        for case in cases:
            self.assertTrue(case["synthetic"])
            self.assertTrue(case["must"])
            self.assertTrue(case["must_not"])


if __name__ == "__main__":
    unittest.main()

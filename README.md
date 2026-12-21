# IT Polako Skills

> **Za agenta:** ako ti je korisnik dao link i traži drugi mozak, ne instaliraj ništa. Pročitaj [`samostalni-skillovi/postavi-drugi-mozak/README.md`](samostalni-skillovi/postavi-drugi-mozak/README.md) i radi po njemu.

Agent Skills na srpskom, latinicom i ekavicom. Plugin `it-polako-skills` sadrži dva skilla:

- **Iskristališi ideju** pretvara nedorečenu ili već razrađenu ideju u proverljiv Radni nacrt i sledeći test.
- **Pojasni mi** pretvara konkretan izvor u samostalnu interaktivnu HTML Mapu razumevanja.

U repou su i tri samostalna skilla, koja nisu deo plugina i instaliraju se ručno (vidi [Samostalni skillovi](#samostalni-skillovi)):

- **IT Polako montaža** montira IT Polako klip od originalnog 4K HLG snimka do proverenog završnog fajla, u izgledu serijala.
- **Mesečni finansijski presek** zatvara prethodni mesec iz bankovnih izvoda po vašem config-u: kontrola bilansa, kategorije, normalizacija i izveštaj, sa zapisom ili bez njega.
- **Postavi drugi mozak** postavlja lični folder sa beleškama koji vi i agent delite, po uzoru na vault Steph Ango, sa sinhronizacijom koju izaberete i bez git-a.

Skill nije poseban program koji pokrećete u terminalu. Instalirate ga u Claude Code, Codex ili drugi podržani agent, a zatim ga pozovete u razgovoru.

## Instalacija

Izaberite **jedan** način instalacije po agentu. Za Claude Code koristite plugin **ili** `skills` CLI, ne oba. Istovremeno možete koristiti Claude plugin za Claude Code i `skills` CLI za Codex.

### Claude Code plugin

U Claude Code-u pokrenite:

```text
/plugin marketplace add rskendzic/it-polako-skills
/plugin install it-polako-skills@it-polako
```

Posle instalacije pokrenite `/reload-plugins` ako Claude Code to zatraži.

### Codex i drugi Agent Skills klijenti

Interaktivna instalacija:

```bash
npx --yes skills@1.5.26 add rskendzic/it-polako-skills
```

CLI zatim nudi izbor skilla, agenta i project/global instalacije.

Oba skilla iz plugina globalno za Codex, bez dodatnih pitanja:

```bash
npx --yes skills@1.5.26 add rskendzic/it-polako-skills \
  --skill '*' \
  --agent codex \
  --global \
  --yes
```

Samo jedan skill:

```bash
npx --yes skills@1.5.26 add rskendzic/it-polako-skills \
  --skill pojasni-mi \
  --agent codex \
  --global \
  --yes
```

Za Claude Code kroz otvoreni Agent Skills format umesto plugin-a zamenite `codex` sa `claude-code`.

### Samostalni skillovi

`it-polako-montaza`, `mesecni-finansijski-presek` i `postavi-drugi-mozak` su u folderu `samostalni-skillovi/`, van plugina. Plugin i podrazumevani `skills add` ih ne instaliraju. Instalirajte samo onaj koji vam treba.

Kroz `skills` CLI, uz `--full-depth`:

```bash
npx --yes skills@1.5.26 add rskendzic/it-polako-skills \
  --full-depth \
  --skill it-polako-montaza \
  --agent codex \
  --global \
  --yes
```

Gemini CLI instalira samostalni skill direktno iz repoa:

```bash
gemini skills install https://github.com/rskendzic/it-polako-skills.git \
  --path samostalni-skillovi/postavi-drugi-mozak
```

Za Claude Code zamenite `codex` sa `claude-code`, a za finansijski presek ili drugi mozak `it-polako-montaza` sa `mesecni-finansijski-presek` ili `postavi-drugi-mozak`.

Ručno, kopiranjem foldera u lične skillove Claude Code-a:

```bash
git clone https://github.com/rskendzic/it-polako-skills.git
mkdir -p ~/.claude/skills
cp -R it-polako-skills/samostalni-skillovi/it-polako-montaza ~/.claude/skills/
```

Samostalni skill se poziva bez prefiksa plugina: `/it-polako-montaza` u Claude Code-u, `$it-polako-montaza` u Codex-u.

### Postavi drugi mozak sa linka

Najkraći put: nalepite agentu koji radi sa folderima na računaru „Postavi mi drugi mozak po ovom skillu:" i link na [folder skilla](samostalni-skillovi/postavi-drugi-mozak). Skill se koristi jednom, pa instalacija nije potrebna; detalji su u [README skilla](samostalni-skillovi/postavi-drugi-mozak/README.md).

### Postavi drugi mozak bez terminala (Claude desktop)

Za ljude koji ne koriste terminal. Preduslov: Claude nalog sa planom koji uključuje Cowork i Claude desktop aplikacija na Mac-u ili Windowsu, jer samo ona radi sa folderom na računaru.

1. Preuzmite `postavi-drugi-mozak.zip` sa stranice [Releases](https://github.com/rskendzic/it-polako-skills/releases) ovog repoa. Ne raspakujte ga.
   <!-- slika ekrana: Releases, fajl postavi-drugi-mozak.zip -->
2. U Claude-u otvorite **Settings → Capabilities** i uključite **Code execution and file creation** (u novijem izgledu „Create and edit files"). Bez toga skill ne radi.
   <!-- slika ekrana: Settings → Capabilities, uključen prekidač -->
3. U bočnoj traci kliknite **Plugins** → **Add** → **Upload plugin** i izaberite ZIP. Ako bočna traka još pokazuje **Customize**: Customize → Skills → **+** → Create skill → **Upload a skill**.
   <!-- slika ekrana: Upload plugin / Upload a skill -->
4. Proverite da je skill uključen u spisku.
   <!-- slika ekrana: skill u spisku, uključen -->
5. U desktop aplikaciji otvorite **Cowork**, u polju za poruku dodajte folder Dokumenti (dugme za folder) i napišite: „Postavi mi drugi mozak."
   <!-- slika ekrana: Cowork, dodat folder, prva poruka -->
6. Sutradan: nov razgovor u Cowork-u, dodajte folder **Drugi mozak** i pitajte „Šta sam zabeležio o …?". Agent treba da odgovori i kaže iz koje beleške.
   <!-- slika ekrana: nov razgovor, odgovor sa imenom beleške -->

Na Team i Enterprise planovima skillove i izvršavanje koda uključuje vlasnik organizacije. Postupak je po [uputstvu Claude-a za skillove](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Lokalni razvoj Claude plugin-a

```bash
git clone https://github.com/rskendzic/it-polako-skills.git
cd it-polako-skills
claude --plugin-dir .
```

## Kako se koristi

### Claude Code

```text
/it-polako-skills:pojasni-mi ugovor.pdf

Moram da razumem obaveze, rokove, uslove raskida i šta treba da proverim pre potpisivanja.
```

```text
/it-polako-skills:iskristalisi-ideju

Želim servis koji pomaže malim firmama da prate ugovorne obaveze, ali još ne znam ko je prvi korisnik niti šta je najmanji proizvod.
```

```text
/it-polako-montaza

Montiraj klip iz ovog foldera. Original je u assets/source/, beleške u production-notes.md, reference u assets/style-reference/, fontovi u assets/fonts/.
```

```text
/mesecni-finansijski-presek postavi
```

```text
/mesecni-finansijski-presek

Zatvori septembar. Config je u ~/Finansije/finansije.config.yaml.
```

```text
/postavi-drugi-mozak
```

### Codex

```text
$pojasni-mi

Pojasni mi ugovor.pdf. Moram da odlučim da li smem da ga potpišem i koje tačke zahtevaju stručnu proveru.
```

```text
$iskristalisi-ideju

Želim servis za praćenje ugovornih obaveza malih firmi.
```

```text
$it-polako-montaza

Montiraj klip iz ovog foldera i prijavi šta nije provereno.
```

```text
$mesecni-finansijski-presek postavi
```

```text
$postavi-drugi-mozak
```

Codex može automatski da izabere `iskristalisi-ideju`. `postavi-drugi-mozak` se takođe bira automatski kad tražite sistem za beleške. `pojasni-mi`, `it-polako-montaza` i `mesecni-finansijski-presek` zahtevaju eksplicitan poziv, jer čitaju konkretan ili privatan izvor i prave fajl.

## Šta dobijate

### Iskristališi ideju

Agent postavlja pitanja koja se nadovezuju na vaše odgovore, dok se ideja ne razjasni. Svako pitanje ima broj, naslov, zašto je važno, šta menja i predlog odgovora sa izvorom. Predlog ostaje pretpostavka dok ga ne potvrdite. Posle odgovora dobijate samo kratak status, a **Radni nacrt** tek na kraju, sa:

- ishodom, problemom i korisnikom;
- činjenicama i pretpostavkama;
- odlukama, odbačenim opcijama i kontradikcijama;
- granicama, rizicima i otvorenim pitanjima;
- najjeftinijim testom koji može da obori ključnu pretpostavku.

Nacrt stiže kao HTML artifact, samostalan HTML fajl ili markdown, zavisno od okruženja. Ako kažete „pokaži nacrt“, dobijate trenutno stanje i nastavljate. Ako kažete „dosta“, agent odmah vraća trenutno stanje i označava šta je ostalo otvoreno.

### Pojasni mi

Agent pravi:

```text
mapa-razumevanja.html
```

Fajl se podrazumevano čuva u trenutnom radnom direktorijumu, odnosno u folderu koji ste dali Cowork-u. Agent mora da prijavi tačnu putanju. HTML:

- radi lokalno, bez servera i interneta;
- odvaja izvor od tumačenja;
- vezuje tvrdnje za stranu, odeljak, ćeliju, fajl ili drugi locirajući podatak;
- sadrži `Idi u detalje`, bezbedan what-if kada je primenljiv i `Proveri me`;
- ne koristi udaljene biblioteke ni analitiku.

Renderer koristi Python standardnu biblioteku, ali ga pokreće agent, ne korisnik. Ako izvršavanje koda nije dostupno, agent mora da prijavi blokadu umesto da napravi nevalidiran HTML.

Claude Artifact je opcioni kanal isporuke. Objavljivanje se radi samo uz eksplicitnu saglasnost, jer se sadržaj šalje na Anthropic servere. Lokalni HTML je osnovni rezultat.

### IT Polako montaža

Agent pravi završni klip u izlaznom folderu projekta, u istoj rezoluciji, fps-u i HDR nameri kao original, osim ako odobrite drugačije. Usput:

- pravi jedan transkript po rečima i ispravlja pomak audio toka;
- otkriva ponovljene početke rečenica koje transkript sakrije;
- meri naslov i titlove na referentnim kadrovima pre rendera;
- duže umetke stavlja u podeljen ekran, sa govornikom ispod, i koristi odobrene efekte umetaka;
- motion graphic tretira kao nezavisan sloj, a snimljeni kadar ostavlja miran;
- mapira grafiku u HLG i pravi SDR pregled kroz LUT;
- proverava original, frejmove, spojeve, tokove i glasnoću, pa prijavljuje šta nije provereno.

Potrebni su `ffmpeg` sa `libx265` i `zimg`, Python 3 sa Pillow-om i lokalni model za prepoznavanje govora. Pomoćnik `scripts/hlg_boje.py` koristi samo standardnu biblioteku.

### Mesečni finansijski presek

Sve što je lično — banke, računi (samo poslednje 4 cifre), trgovci, krediti, ciljevi i gde se vodi zapis — živi u vašem `finansije.config.yaml`, ne u skillu.

Počnite sa „postavi". Agent pravi config kroz razgovor, pokazuje tabelu spremnosti (pristup mejlu, izvodi koje prilažete sami, folder za zapis, alati) i kaže šta prvo treba uraditi. Prvi presek nudi čim ništa kritično ne fali, a mesečni zakazani zadatak tek posle prvog uspešnog preseka. Uputstvo za korisnika je u [README skilla](samostalni-skillovi/mesecni-finansijski-presek/README.md).

Agent pravi izveštaj u razgovoru, a zapis samo ako ga želite i tek posle vašeg odobrenja:

| `izlaz.tip` | Šta nastaje |
|---|---|
| `chat` (podrazumevano) | samo izveštaj, ništa se ne upisuje |
| `markdown` | mesečna nota u folderu, bilo koji editor |
| `csv` | red po mesecu, za Excel, Numbers ili Google Sheets |
| `obsidian` | nota sa frontmatterom i `[[linkovima]]` |

Usput:

- proverava config i odbija pun broj računa;
- potvrđuje da je pročitana svaka transakcija: lanac stanja od početnog do završnog iz zaglavlja, parsirani promet naspram zaglavlja i računica zaglavlja; staje kad izvor fali, kad provera padne ili kad kontrola nije potpuna;
- računa višak nad obuhvatom računa koji vi odredite, tako da prenos na štednju nije potrošnja a kupovina karticom jeste, i proverava ga drugim putem;
- odvaja refundacije od prihoda i normalizuje jednokratne stavke pre bilo kakvog zaključka;
- obeležava svaki broj kao izvod, korisnik ili izvedeno;
- u zakazanom radu pravi nacrt i ništa ne upisuje.

Skriptovi koriste samo standardnu biblioteku. Za config u YAML-u potreban je PyYAML; config u JSON-u radi i bez njega. Ne daje investicione savete.

### Postavi drugi mozak

Drugi mozak je običan folder sa `.md` beleškama. Agent prvo sam pogleda računar (operativni sistem, postojeći vault, instalirane servise za sinhronizaciju, imena foldera), pa postavi kratka pitanja, jedno po jedno. Svako ima predložen odgovor, pa je najčešće dovoljno reći „da" ili ispraviti jednu reč. Prvi deo je o vama: čime se bavite, na čemu radite ovih dana, sa kim radite i šta agent ne sme da dira. Od toga nastaju beleška „O meni", do dve dodatne kategorije po zanimanju i prve beleške u Projektima i Ljudima, pa folder nije prazan prvog dana. Zatim napravi:

- `AGENTS.md` sa pravilima za svakog agenta: gde šta ide, imena beleški, svojstva, linkovi, pretraga i šta sme sam, a za šta pita. `CLAUDE.md` i `GEMINI.md` samo upućuju na njega, pa Claude Code, Codex, Cursor, Gemini CLI i Antigravity čitaju ista pravila;
- `Home.md` kao ulaz, sa aktivnim projektima i skoro dodatim beleškama koje održava agent, šablone za projekat, osobu, sastanak, izvor i dan, i Obsidian prikaze po kategorijama;
- foldere po poreklu beleške (`Reference/`, `Isecci/`, `Dnevne/`, `Prilozi/`, `Arhiva/`), ne po temi. Tema i vrsta su u svojstvima.

Posle postavljanja agent radi po pravilima iz `AGENTS.md`:

- **Slučajevi:** problem postaje beleška (predmet, simptom, šta je probano, šta je pomoglo, uzrok), i kad agent ništa ne uradi: automatski za zanimanja gde se problemi ponavljaju (serviser, tehničar, održavanje), ostalima kad kažu „zapiši". Za novi problem agent prvo traži slične, a na kraju pita samo: rešeno ili ne, šta je pomoglo i šta je bio uzrok. Neodgovoren slučaj ostaje otvoren do sledećeg razgovora.
- **Učenje iz ispravki:** ispravka ide u „Zapažanja"; kad se ponovi, agent pita da li da postane pravilo u „Kako volim da se radi".
- **Izveštaji:** nedeljni pregled i mesečna analiza slučajeva po uzroku, sa predlogom kako da se spreči uzrok.

Agent takođe upiše kratak zapis svakog razgovora u dnevnu belešku (tema, odluke, šta je otvoreno, referenca na razgovor), ne ceo transkript. Jednom mesečno predloži čišćenje: premešta u `Arhiva/`, a briše samo uz vašu potvrdu. Pošto agent sam ne zna da je prošao mesec, pri postavljanju nudi podsetnik u kalendaru ili zakazan zadatak.

Postavljanje počinje jednim pitanjem: „Šta želiš da sačuvaš da ti bude pri ruci sledeći put?" Agent odmah zapiše tu jednu stvar, pokaže gde je i nađe je pretragom. Ostala pitanja (o vama, telefon, sinhronizacija) mogu i kasnije. Postavljanje se završava proverom u **novom** razgovoru u istom folderu: „Šta sam zabeležio o …?", a agent mora da kaže i iz koje beleške. Kako se isti folder otvara u kojem agentu, piše u [references/povratak.md](samostalni-skillovi/postavi-drugi-mozak/references/povratak.md).

Sinhronizaciju birate vi. Predlog zavisi od telefona i onoga što već imate: iCloud za iPhone, lični OneDrive, Google Drive ili lokalno. Agent proverava da je folder dostupan bez interneta i objašnjava istoriju verzija i duplikate kod sukoba. Obsidian je opcion: prikazi po kategorijama rade samo u njemu, a bez njega je pregled `Home.md`. Nema git-a, baze ni vektorske pretrage, i ništa postojeće se ne prepisuje.

Struktura je po uzoru na [kepano-obsidian](https://github.com/kepano/kepano-obsidian) (MIT); šabloni i pravila su napisani iznova, na srpskom.

## Probajte primer bez agenta

Repo sadrži potpuno sintetički ugovor i očekivani HTML:

- [ulazni JSON](examples/pojasni-mi/sinteticki-ugovor.json)
- [generisana Mapa razumevanja](examples/pojasni-mi/mapa-razumevanja.html)

Ponovno generisanje primera:

```bash
git clone https://github.com/rskendzic/it-polako-skills.git
cd it-polako-skills
python3 skills/pojasni-mi/scripts/render_map.py \
  examples/pojasni-mi/sinteticki-ugovor.json \
  mapa-razumevanja.html
```

Otvorite `mapa-razumevanja.html` dvoklikom ili direktno iz pregledača.

Sintetički config i izvod za finansijski presek:

```bash
python3 samostalni-skillovi/mesecni-finansijski-presek/scripts/proveri_config.py \
  examples/mesecni-finansijski-presek/sinteticki-config.json
python3 samostalni-skillovi/mesecni-finansijski-presek/scripts/kontrola_bilansa.py \
  examples/mesecni-finansijski-presek/sinteticki-izvod.txt \
  --config examples/mesecni-finansijski-presek/sinteticki-config.json \
  --pocetno 100000 --zavrsno 167716.19 --isplate 32634.56 --uplate 100350.75
python3 samostalni-skillovi/mesecni-finansijski-presek/scripts/obracun_viska.py \
  examples/mesecni-finansijski-presek/sinteticki-mesec.json \
  --config examples/mesecni-finansijski-presek/sinteticki-config.json
```

## Skillovi

### Iskristališi ideju

Koristi se za proizvod, funkciju, sadržaj, proces ili eksperiment. Ne izmišlja persone, tržište ili brojke i ne proglašava ideju validiranom samo zato što je razjašnjena.

### Pojasni mi

Koristi se samo uz konkretan ugovor, tabelu, CSV/XLSX, kod, repozitorijum, PDF/Word dokument, URL, sliku, šemu ili dijagram i jasan cilj razumevanja ili odluke.

`Idi u detalje` i `Proveri me` su režimi unutar `Pojasni mi`, ne posebni skillovi.

### IT Polako montaža

Koristi se samo uz originalni snimak, produkcione beleške ili scenario, vizuelne reference i fontove serijala. Ne piše scenario i ne objavljuje klip. Ako projekat ima sopstveni postupak montaže, on ima prednost.

### Mesečni finansijski presek

Koristi se za lični budžet iz bankovnih izvoda. Ne koristi se za poslovno knjigovodstvo, poreske prijave ni investicione savete. Izvori su samo za čitanje, a ništa se ne upisuje bez odobrenja.

### Postavi drugi mozak

Koristi se za nov lični sistem beleški. Ne koristi se za sređivanje postojećeg vaulta po drugom sistemu, timsku wiki bazu ni vektorsku pretragu. Postojeće beleške ne premešta, ne preimenuje i ne čita.

## Arhitektura

```text
it-polako-skills/
├── .claude-plugin/
│   ├── marketplace.json             # Claude Code distribucija
│   └── plugin.json                  # tanak Claude Code omotač
├── skills/                          # samo skillovi iz plugina
│   ├── iskristalisi-ideju/
│   │   ├── SKILL.md                 # kanonsko ponašanje i šablon Radnog nacrta
│   │   └── agents/openai.yaml       # Codex/ChatGPT prikaz
│   └── pojasni-mi/
│       ├── SKILL.md                 # kanonsko ponašanje
│       ├── agents/openai.yaml       # Codex/ChatGPT prikaz
│       ├── references/
│       └── scripts/render_map.py
├── samostalni-skillovi/             # u repou, ali van plugina
│   ├── it-polako-montaza/
│   │   ├── SKILL.md                 # kanonsko ponašanje
│   │   ├── agents/openai.yaml       # Codex/ChatGPT prikaz
│   │   ├── references/              # izgled, efekti, motion graphic, transkript i rez, HLG, ograničeno okruženje
│   │   └── scripts/hlg_boje.py
│   ├── mesecni-finansijski-presek/
│   │   ├── SKILL.md                 # kanonsko ponašanje
│   │   ├── agents/openai.yaml       # Codex/ChatGPT prikaz
│   │   ├── assets/                  # config šabloni, šablon izveštaja i zapisa
│   │   ├── references/              # config, parsiranje izvoda, normalizacija
│   │   └── scripts/                 # proveri_config.py, kontrola_bilansa.py, obracun_viska.py
│   └── postavi-drugi-mozak/
│       ├── README.md                # „Za agenta": rad sa linka bez instalacije
│       ├── SKILL.md                 # kanonsko ponašanje
│       ├── PAKET.md                 # svi šabloni i reference u jednom fajlu, pravi ga scripts/paket_drugi_mozak.py
│       ├── agents/openai.yaml       # Codex/ChatGPT prikaz
│       ├── assets/vault/            # AGENTS.md, CLAUDE.md, GEMINI.md, Home, O meni, kategorije, šabloni, Obsidian podešavanja
│       └── references/              # uvodni razgovor, povratak u novom razgovoru, sinhronizacija
├── examples/                        # samo sintetički primeri
├── evals/                           # obavezna i zabranjena ponašanja
└── tests/
```

Kanonska pravila su provider-neutralna. Claude plugin i `agents/openai.yaml` su samo distribucioni adapteri i metapodaci.

## Razvoj i provera

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_repo.py
uvx --from skills-ref==0.1.1 agentskills validate skills/iskristalisi-ideju
uvx --from skills-ref==0.1.1 agentskills validate skills/pojasni-mi
uvx --from skills-ref==0.1.1 agentskills validate samostalni-skillovi/it-polako-montaza
uvx --from skills-ref==0.1.1 agentskills validate samostalni-skillovi/mesecni-finansijski-presek
uvx --from skills-ref==0.1.1 agentskills validate samostalni-skillovi/postavi-drugi-mozak
```

### Verzija

Plugin ima jedan broj verzije: `version` u `.claude-plugin/plugin.json`. Svaka izmena skilla iz plugina (`skills/`) diže verziju plugina, a `metadata.version` u njihovim `SKILL.md` fajlovima mora biti isti taj broj. `validate_repo.py` i testovi padaju ako se razlikuju.

Samostalni skillovi (`samostalni-skillovi/`) nisu deo plugina i imaju sopstvenu verziju u svom `SKILL.md`.

Claude marketplace i plugin možete proveriti komandom:

```bash
claude plugin validate .
```

GitHub Actions šablon je u `ci/github-actions.yml`. Da bi bio aktivan, kopirajte ga u `.github/workflows/ci.yml`. Credential kojim šaljete tu promenu mora imati GitHub `workflow` dozvolu.

Primeri i evalovi moraju ostati sintetički. Ne dodajte privatne ugovore, poslovne podatke, kod ili slike.

## Pozicioniranje

Projekat ne tvrdi da je prvi interaktivni explainer ili prvi skill za razjašnjavanje ideja. Vrednost je srpski podrazumevani jezik, prenosiv Agent Skills format, sledljivost prema stvarnom izvoru i provera praktičnog razumevanja.

## Licenca

MIT. Pogledajte [LICENSE](LICENSE).

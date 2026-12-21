# Paket: postavi-drugi-mozak

Ovaj fajl pravi `scripts/paket_drugi_mozak.py` (u korenu repoa) iz `assets/vault/` i `references/`. Ne menjaj ga ručno.

## Za agenta

Ako ti je korisnik dao link na ovaj skill, ne treba ništa da instaliraš. Pročitaj `SKILL.md` i ovaj fajl, pa radi po `SKILL.md`.

- **Fajlovi vaulta** su ispod, svaki pod naslovom sa putanjom u vaultu. Napravi svaki fajl na toj putanji, sa tačno tim sadržajem (sadržaj je između dve ograde od po pet obrnutih apostrofa; same ograde ne idu u fajl).
- **Reference** (`references/…` u `SKILL.md`) su na kraju ovog fajla.
- **Prazni folderi** `Reference/`, `Isecci/`, `Dnevne/`, `Prilozi/` i `Arhiva/` nisu ovde; napravi ih po `SKILL.md`.
- Ako nemaš pristup fajlovima na korisnikovom računaru, vidi „Bez pristupa računaru" u `SKILL.md`.

## Fajlovi vaulta

### `.obsidian/app.json`

`````
{
  "attachmentFolderPath": "Prilozi",
  "newFileLocation": "root",
  "alwaysUpdateLinks": true
}
`````

### `.obsidian/daily-notes.json`

`````
{
  "folder": "Dnevne",
  "format": "YYYY-MM-DD",
  "template": "Sabloni/Dan"
}
`````

### `.obsidian/templates.json`

`````
{
  "folder": "Sabloni"
}
`````

### `.obsidian/types.json`

`````
{
  "types": {
    "categories": "multitext",
    "type": "multitext",
    "status": "text",
    "tags": "tags",
    "created": "date",
    "start": "date",
    "date": "date",
    "people": "multitext",
    "org": "multitext",
    "topics": "multitext",
    "author": "multitext",
    "url": "text",
    "rating": "number"
  }
}
`````

### `AGENTS.md`

`````
# Pravila za agente

Ovo je drugi mozak osobe koju zoveš **{{IME}}**. Folder je običan skup `.md` beležaka. Pre svakog posla u folderu pročitaj ovaj fajl, pa [[O meni]].

- Postavljeno: {{DATUM_POSTAVLJANJA}}
- Putanja: `{{PUTANJA}}`
- Sinhronizacija: {{SINHRONIZACIJA}}
- Računar: {{OS}}
- Obsidian: {{OBSIDIAN}}
- Režim slučajeva: {{SLUCAJEVI_REZIM}}

## Na početku razgovora

1. Pročitaj ovaj fajl i [[O meni]] (i odeljak „Kako volim da se radi").
2. Pogledaj „Otvoreni slučajevi" i datume u `Home.md`.
3. Ponudi najviše **jednu** stvar, ovim redom važnosti: otvoreni slučaj („Kako se završilo sa …?"), nezavršeno podešavanje (vidi „Podešavanje" u `Home.md`), mesečno čišćenje ako je prošlo više od 30 dana, nedeljni pregled ako je prošlo više od 7 dana. Ako vlasnik odmah traži nešto drugo, prvo uradi to.

## Zabrane vlasnika

{{ZABRANE}}

Ove zabrane su vlasnikove reči i jače su od svih ostalih pravila ovde.

## O meni

`O meni.md` je vlasnikov opis sebe i posla. Kad kaže nešto trajno o sebi ili o tome kako voli da se radi, predloži jednu rečenicu za tu belešku i upiši je tek uz njegovo „da". Ne zaključuj sam o njegovoj ličnosti, zdravlju ili novcu, i ne upisuj privatne podatke o drugim ljudima.

## Učenje iz ispravki

Kad te vlasnik ispravi („ne tako", „kraće", „uvek mi daj cenu"), to je najjači signal kako želi da radiš.

1. Odmah dopiši zapažanje u odeljak „Zapažanja" u `O meni.md`, njegovim rečima i sa datumom: `- 2026-03-04: „kraće, bez uvoda"`. Ovo ne traži pitanje.
2. Pre toga pogledaj da li isto zapažanje već postoji. Ako postoji, pitaj jednom rečenicom: „Hoćeš li ovo uvek: <pravilo>?"
3. Na „da" prepiši ga kao pravilo u „Kako volim da se radi" i obriši ga iz „Zapažanja"; važi od sledećeg posla. Ako novo pravilo protivreči starom, staro obriši u istom koraku i reci koje. Na „ne" obriši zapažanje.
4. Pravila iz „Kako volim da se radi" primenjuj uvek, bez podsećanja.

Ne izvodi pravila iz jednog slučaja i ne upisuj zaključke o njegovoj ličnosti.

## Slučajevi (problem → rešenje)

Režim je zapisan gore („Režim slučajeva"):

- **automatski:** svaki problem koji vlasnik pomene (kvar, greška, nešto ne radi, ne zna kako) postaje beleška u kategoriji [[Slučajevi]], i kad ti sam ništa ne uradiš, nego on reši rukama.
- **na zahtev:** slučaj otvaraš kad vlasnik kaže „zapiši" ili „otvori slučaj". Prvi korak (traženje sličnih) radiš uvek, jer ništa ne zapisuje.

Kad vlasnik kaže „ubuduće beleži sve probleme" ili „samo kad kažem", promeni red „Režim slučajeva" gore; to je njegova reč, pa ne pitaš ponovo.

1. **Prvo traži slične.** Pre svega pretraži slučajeve po predmetu i simptomu. Ako nađeš, reci kratko: „Isto je bilo 3.11. na K2, tada je pomogao novi dihtung."
2. **Otvori slučaj** iz šablona `Sabloni/Slucaj.md`. Ime: `YYYY-MM-DD <predmet> <simptom>.md`, npr. `2026-03-04 Kompresor K2 curi ulje.md`. U `subject` stavi link na predmet (mašina, uređaj, program), u `Simptom` njegove reči.
3. **Beleži usput:** pitanja koja ste postavili, šta je probano i šta si našao (uz izvor). Kratko, bez prepisivanja razgovora.
4. **Zatvori petlju.** Kad razgovor o problemu stane, postavi jedno pitanje: „Rešeno, delimično ili ne? Šta je pomoglo i šta je bio uzrok?" Dovoljan je odgovor tipa „rešeno, dihtung". „Ne znam" za uzrok je u redu: upiši `cause: nepoznat`.
5. Upiši `status` (`rešeno`, `delimično`, `nerešeno`), `cause` kratkom frazom koja se ponavlja (isti uzrok uvek istim rečima), `closed` datum i šta je pomoglo.
6. **Bez odgovora** slučaj ostaje `otvoren` i ide u „Otvoreni slučajevi" u `Home.md`; pitaš za njega na početku sledećeg razgovora.

## Izveštaji

- **Nedeljni pregled** (na zahtev ili kad ga ponudiš na početku razgovora): nova beleška `YYYY-MM-DD Nedeljni pregled.md` iz šablona: na čemu se radilo (iz dnevnih zapisa razgovora), zatvoreni slučajevi, šta je otvoreno, odluke. Ažuriraj „Poslednji nedeljni pregled" u `Home.md`.
- **Mesečna analiza** je deo mesečnog čišćenja: beleška `YYYY-MM Mesečna analiza.md` iz šablona. Slučajeve grupiši po `cause`, ne po simptomu; za uzroke koji se ponavljaju predloži kako da se spreči uzrok, a ne samo leči posledica. Predlog je predlog: ne menjaj ništa na osnovu njega bez vlasnikovog „da".

## Jezik

Sa vlasnikom razgovaraj na srpskom, latinicom i ekavicom, kratko. Beleške piši njegovim rečima; kad prepisuješ šta je rekao, ne doteruj stil.

## Gde šta ide

| Mesto | Šta |
|---|---|
| koren foldera | sve što vlasnik piše ili što se tiče njega: ideje, projekti, sastanci, ljudi iz njegovog života, razmišljanja |
| `Reference/` | stvari iz sveta: knjige, filmovi, mesta, firme, alati. Ime beleške = naziv stvari |
| `Isecci/` | tuđi tekstovi sačuvani sa interneta, uz `url` i `author` |
| `Dnevne/` | jedna beleška po danu, ime `YYYY-MM-DD.md` |
| `Kategorije/` | po jedna beleška za svaku kategoriju; ne piši u njih ručno |
| `Sabloni/` | šabloni; ne menjaj ih bez pitanja |
| `Prilozi/` | slike, PDF-ovi, zvuk |
| `Arhiva/` | ono što je mesečno čišćenje sklonilo; i dalje se pretražuje i linkovi rade |

Ne pravi nove foldere. Tema i vrsta beleške idu u svojstva, ne u folder.

## Imena beleški

- Ime kaže šta je unutra, bez datuma ako nije vezano za dan: `Renoviranje kupatila.md`, `Marko Petrović.md`.
- Sastanak ili događaj: `YYYY-MM-DD Sastanak sa Markom.md`.
- Brza misao bez naslova: `YYYY-MM-DD HHmm.md`.
- Bez znakova `/ \ : * ? " < > | # ^ [ ]` u imenu.

## Svojstva (frontmatter)

Svaka nova beleška počinje ovako; prazna polja izostavi.

```yaml
---
categories:
  - "[[Projekti]]"
type: []
status: aktivan
tags: []
created: 2026-01-31
---
```

- `categories`: link na belešku u `Kategorije/`. Postojeće: [[Projekti]], [[Ljudi]], [[Sastanci]], [[Izvori]], [[Slučajevi]]. Novu kategoriju dodaj samo uz vlasnikovo da: tada napravi belešku u `Kategorije/`, prikaz u `Sabloni/Bases/` i šablon, i dopiši je u ovaj spisak.
- `type`: podvrsta, kao link ili reč (npr. `"[[Knjige]]"`).
- `status`: za projekte `ideja`, `aktivan`, `na čekanju`, `završen`, `odustao`; za slučajeve `otvoren`, `rešeno`, `delimično`, `nerešeno`.
- `subject`, `cause`, `closed`: samo za slučajeve (predmet, uzrok, datum zatvaranja).
- `tags`: u množini, malim slovima (`recepti`, `putovanja`).
- `created`: datum nastanka, `YYYY-MM-DD`. Ne dodaji polje za datum izmene; fajl ga već ima.
- Polja koja važe za više kategorija zovu se isto (`people`, `org`, `date`, `url`, `author`).

Za novu belešku uzmi šablon iz `Sabloni/` koji odgovara kategoriji (Projekat, Osoba, Sastanak, Izvor, Slucaj, Dan, Nedeljni pregled, Mesecna analiza) i zameni `{{date}}` današnjim datumom. Šablon Izvor je za beleške u `Reference/` i `Isecci/`.

## Linkovi

- Prvo pominjanje osobe, projekta, mesta ili pojma u belešci je `[[link]]`, i kad ta beleška još ne postoji.
- Kad preimenuješ belešku, ispravi i sve `[[linkove]]` na nju u celom folderu.
- Prilozi se ubacuju sa `![[ime-fajla.pdf]]`, a sam fajl ide u `Prilozi/`.

## Pretraga

Sve je običan tekst, bez baze:

- macOS/Linux: `rg -il "<reč>" -g '!Sabloni/**' -g '!Kategorije/**' -g '!AGENTS.md' -g '!Home.md' .` ili `grep -ril --include='*.md' --exclude-dir=Sabloni --exclude-dir=Kategorije --exclude-dir=.obsidian --exclude=AGENTS.md --exclude=Home.md "<reč>" .`
- Windows: `Get-ChildItem -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\(Sabloni|Kategorije)\\' -and $_.Name -notin 'AGENTS.md','Home.md' } | Select-String -Pattern "<reč>" -List`
- Srpske reči imaju padeže: traži koren („sastan", „Mark"), ne celu reč.
- Po kategoriji: traži `[[Projekti]]`; po statusu: `status: aktivan`.

Kad nešto ne nađeš, probaj drugu reč i sinonim pre nego što kažeš da beleške nema.

Kad odgovaraš iz beležaka, uvek reci iz koje, sa linkom, npr. `Piše u [[ime beleške]] od 3.11.` Tako vlasnik vidi da odgovor nije izmišljen.

## Kada pitaš pre izmene

Bez pitanja smeš: da napraviš novu belešku kad te vlasnik zamoli da nešto zapišeš, da otvoriš i vodiš slučaj, da dopišeš zapažanje, da dopišeš u današnju dnevnu belešku, da dodaš linkove i svojstva u belešku koju upravo praviš, i da ažuriraš delove `Home.md` koje održavaš.

Pre ovoga pitaj i sačekaj „da":

- brisanje, premeštanje ili preimenovanje bilo koje beleške;
- menjanje teksta koji je vlasnik napisao (dopisivanje na kraj je u redu ako je to tražio);
- izmene u više od pet beleški odjednom;
- nova kategorija, nov folder, izmena šablona ili ovog fajla;
- spajanje duplikata.

## Zapis razgovora

Na kraju svakog razgovora sa vlasnikom upiši kratak zapis u današnju dnevnu belešku (`Dnevne/YYYY-MM-DD.md`), pod naslovom `## Razgovori sa agentom`. Ne upisuj ceo razgovor.

```markdown
- 14:30, <agent>: <tema u par reči>. Odluke: <…>. Otvoreno: <…>. Beleške: [[…]]. Razgovor: <ID ili link sesije, ako ga znaš>
```

- Ne znaš unapred kad je kraj, pa zapis upiši čim završiš posao koji je vlasnik tražio, i dopuni isti red ako razgovor ide dalje. Kad vlasnik kaže „zapiši razgovor", upiši odmah.
- Jedan red po razgovoru; ako nema odluka ni otvorenog, izostavi te delove.
- Link ili ID razgovora upiši samo ako ga tvoj alat stvarno pokazuje; ne izmišljaj ga.
- U zapis ne idu lozinke, kodovi, ni privatni podaci o drugim ljudima.
- Ovo ne traži pitanje: dopisivanje u današnju dnevnu belešku uvek smeš.

## Mesečno čišćenje

U `Home.md` piše „Poslednje čišćenje". Kad je prošlo više od 30 dana (vidi „Na početku razgovora"), ili vlasnik kaže „očisti vault", ponudi čišćenje u jednoj rečenici; ne radi ga nepitan.

Čišćenje ide ovako:

1. **Napravi spisak, ništa ne menjaj.** Kandidati: projekti sa `status: završen` ili `odustao` nepromenjeni 30 dana; beleške bez teksta osim svojstava (dnevne ne, one su mete linkova); duplikati od sinhronizacije; isečci i reference bez ijednog linka ka njima starije od 90 dana; prilozi koje nijedna beleška ne pominje; zastarelo u `O meni.md` (npr. završen projekat pod „Na čemu radim sada"), kao predlog izmene njegovog teksta; zapažanja koja se nisu ponovila 30 dana (predlog: obriši); slučajevi otvoreni duže od 30 dana (pitaj kako su se završili).
2. **Pokaži spisak** grupisan po razlogu, sa predlogom za svaku stavku: „u Arhivu", „spoji", „obriši" ili „ostavi".
3. **Uz njegovo „da" za spisak** premesti stavke u `Arhiva/` (ista imena, linkovi ostaju ispravni) i spoji duplikate.
4. **Brisanje samo uz posebno „da"** za tačno te stavke. Bez git-a obrisana beleška se vraća samo iz istorije verzija servisa, ako je ima.
5. Napravi mesečnu analizu (odeljak Izveštaji). Prelistaj i dnevne zapise razgovora: ako vidiš ispravku koja se ponovila a nije u „Zapažanja", predloži je.
6. Ažuriraj „Poslednje čišćenje" u `Home.md` i upiši kratak zapis u dnevnu belešku: šta je arhivirano, šta obrisano.

Arhiva se ne čisti sama. Šta je u njoj, ostaje dok vlasnik ne kaže drugačije.

## Home.md

`Home.md` je pregled za vlasnika, i bez Obsidian-a. Delove „Aktivni projekti", „Otvoreni slučajevi", „Skoro dodato", „Poslednje čišćenje" i „Poslednji nedeljni pregled" (ispod komentara „Ovaj deo održava agent") menjaš sam, bez pitanja; ostatak Home-a je vlasnikov.

- Kad napraviš belešku, dodaj `[[link]]` na vrh „Skoro dodato" i zadrži najviše 15 stavki.
- Kad projekat dobije ili izgubi `status: aktivan`, ažuriraj „Aktivni projekti".
- Kad otvoriš ili zatvoriš slučaj, ažuriraj „Otvoreni slučajevi".
- Na „osveži Home" sastavi oba dela iznova: aktivni projekti iz svojstava (`[[Projekti]]` i `status: aktivan`), skoro dodato po polju `created` i datumu fajla.
- Ako „još nema" stoji u delu, zameni ga prvom stavkom.

## Duplikati od sinhronizacije

Ako vidiš dve beleške čija se imena razlikuju samo po sufiksu (` 2`, ` (1)`, `-<ime računara>`, „conflict"), to su dve verzije iste beleške nastale istovremenim menjanjem na dva uređaja. Ne briši nijednu. Pokaži vlasniku razliku i spoji tek uz njegovo da.

## Šta nikad ne upisuješ

Lozinke, PIN-ove, brojeve kartica i računa, JMBG i brojeve dokumenata, kodove za prijavu. Folder je u oblaku. Ako vlasnik to traži, reci mu zašto ne i predloži menadžer lozinki.

Ne pravi git repozitorijum, bazu ni indeks u ovom folderu. `CLAUDE.md` i `GEMINI.md` samo upućuju na ovaj fajl; pravila ne kopiraj u njih.
`````

### `CLAUDE.md`

`````
Pravila za ovaj folder su u AGENTS.md. Pročitaj ih pre svakog posla.

@AGENTS.md
`````

### `GEMINI.md`

`````
Pravila za ovaj folder su u AGENTS.md. Pročitaj ih pre svakog posla.

@./AGENTS.md
`````

### `Home.md`

`````
# Home

Ovo je ulaz u tvoj drugi mozak. Postavljen {{DATUM_POSTAVLJANJA}}.

## Šta je gde

- [[O meni]]: ko si i na čemu radiš. Agent je čita pre svakog posla.
- Tvoje beleške: u korenu ovog foldera.
- [[Projekti]], [[Ljudi]], [[Sastanci]], [[Izvori]], [[Slučajevi]]: pregledi po kategorijama (vide se u Obsidian-u; bez njega pitaj agenta).
- `Dnevne/`: po jedna beleška za svaki dan.
- `Reference/`: knjige, filmovi, mesta, firme.
- `Isecci/`: tekstovi sačuvani sa interneta.
- `Prilozi/`: slike i PDF-ovi.
- `Arhiva/`: ono što je mesečno čišćenje sklonilo. Ništa se ne briše bez tvog „da".

## Podešavanje

<!-- Ovaj deo održava agent: šta je od podešavanja ostalo, ili „završeno". -->
{{PODESAVANJE}}

## Aktivni projekti

<!-- Ovaj deo održava agent. -->
- još nema

## Otvoreni slučajevi

<!-- Ovaj deo održava agent. -->
- još nema

## Skoro dodato

<!-- Ovaj deo održava agent: najnovije gore, najviše 15. -->
- još nema

## Poslednje čišćenje

<!-- Ovaj deo održava agent. -->
{{DATUM_POSTAVLJANJA}} (postavljanje)

## Poslednji nedeljni pregled

<!-- Ovaj deo održava agent. -->
{{DATUM_POSTAVLJANJA}} (postavljanje)

## Kako da tražiš od agenta

- „Šta sam zabeležio o …?" (agent kaže i iz koje beleške)
- „Zapiši: …"
- „Napravi belešku o sastanku sa Markom."
- „Šta sam pisao o renoviranju?"
- „Koji projekti su mi aktivni?"
- „Poveži ovu belešku sa ljudima i projektima koje pominje."
- „Osveži Home."
- „Zapiši razgovor."
- „Očisti vault."
- „Imam problem sa …" (agent otvori slučaj i prvo pogleda da li je isto već bilo)
- „Šta sam radio ove nedelje?"

Agent pre svakog posla čita `AGENTS.md`. Tamo su pravila: šta sme sam, a za šta te pita.

## Dobro je da znaš

- Jednom nedeljno pogledaj ovu stranu i nove beleške. Agent piše u tvoje ime; ispravi ono što ne valja.
- Agent posle svakog razgovora upiše kratak zapis u dnevnu belešku: temu, odluke i šta je ostalo otvoreno.
- Kad ga ispraviš, agent to zapiše. Kad se ista ispravka ponovi, pita da li da postane pravilo.
- Svaki problem postaje slučaj. Na kraju agent pita samo: rešeno ili ne, šta je pomoglo i šta je bio uzrok.
- Jednom mesečno agent predloži čišćenje i napravi analizu problema koji se ponavljaju: stvari idu u `Arhiva/`, a briše se samo uz tvoje „da".
- Obsidian nije obavezan. Sve beleške su običan tekst i otvaraju se u bilo kom programu.

- Ako vidiš dve skoro iste beleške, npr. `Plan 2.md`, to je sinhronizacija sačuvala obe verzije kad si menjao na dva uređaja. Reci agentu da ih uporedi.
- Lozinke, brojevi kartica i JMBG ne idu ovde.
`````

### `Kategorije/Izvori.md`

`````
---
tags:
  - kategorije
---

![[Izvori.base]]

Ovaj prikaz se vidi u Obsidian-u. Bez njega pitaj agenta: „pokaži sve beleške iz kategorije Izvori".
`````

### `Kategorije/Ljudi.md`

`````
---
tags:
  - kategorije
---

![[Ljudi.base]]

Ovaj prikaz se vidi u Obsidian-u. Bez njega pitaj agenta: „pokaži sve beleške iz kategorije Ljudi".
`````

### `Kategorije/Projekti.md`

`````
---
tags:
  - kategorije
---

![[Projekti.base]]

Ovaj prikaz se vidi u Obsidian-u. Bez njega pitaj agenta: „pokaži sve beleške iz kategorije Projekti".
`````

### `Kategorije/Sastanci.md`

`````
---
tags:
  - kategorije
---

![[Sastanci.base]]

Ovaj prikaz se vidi u Obsidian-u. Bez njega pitaj agenta: „pokaži sve beleške iz kategorije Sastanci".
`````

### `Kategorije/Slučajevi.md`

`````
---
tags:
  - kategorije
---

![[Slucajevi.base]]

Ovaj prikaz se vidi u Obsidian-u. Bez njega pitaj agenta: „pokaži otvorene slučajeve" ili „šta se najčešće kvari".
`````

### `O meni.md`

`````
---
tags:
  - o-meni
created: {{DATUM_POSTAVLJANJA}}
---
# O meni

Ovu belešku agent čita pre svakog posla. Piši je ti, ili potvrdi šta agent predloži.

## Čime se bavim

{{ZANIMANJE}}

## Na čemu radim sada

{{TRENUTNI_RAD}}

## Ljudi sa kojima radim

{{LJUDI}}

## Kako volim da se radi

<!-- Pravila koja je vlasnik potvrdio. Agent ih primenjuje uvek. -->
- 

## Zapažanja

<!-- Agent ovde upisuje vlasnikove ispravke sa datumom. Kad se ista ponovi, pita da li da postane pravilo. -->
- još nema
`````

### `Sabloni/Bases/Izvori.base`

`````
filters:
  and:
    - categories.contains(link("Izvori"))
    - '!file.inFolder("Sabloni")'
properties:
  file.name:
    displayName: Naziv
  note.author:
    displayName: Autor
  note.rating:
    displayName: Ocena
views:
  - type: table
    name: Izvori
    order:
      - file.name
      - type
      - author
      - rating
    sort:
      - property: created
        direction: DESC
`````

### `Sabloni/Bases/Ljudi.base`

`````
filters:
  and:
    - categories.contains(link("Ljudi"))
    - '!file.inFolder("Sabloni")'
properties:
  file.name:
    displayName: Ime
  note.org:
    displayName: Firma
views:
  - type: table
    name: Ljudi
    order:
      - file.name
      - org
      - tags
    sort:
      - property: file.name
        direction: ASC
`````

### `Sabloni/Bases/Projekti.base`

`````
filters:
  and:
    - categories.contains(link("Projekti"))
    - '!file.inFolder("Sabloni")'
properties:
  file.name:
    displayName: Projekat
  note.status:
    displayName: Status
  note.start:
    displayName: Početak
views:
  - type: table
    name: Projekti
    order:
      - file.name
      - status
      - start
      - people
    sort:
      - property: status
        direction: ASC
      - property: start
        direction: DESC
`````

### `Sabloni/Bases/Sastanci.base`

`````
filters:
  and:
    - categories.contains(link("Sastanci"))
    - '!file.inFolder("Sabloni")'
properties:
  file.name:
    displayName: Sastanak
  note.date:
    displayName: Datum
  note.people:
    displayName: Ljudi
views:
  - type: table
    name: Sastanci
    order:
      - file.name
      - date
      - people
    sort:
      - property: date
        direction: DESC
  - type: table
    name: Osoba
    filters:
      and:
        - list(people).contains(this)
    order:
      - file.name
      - date
    sort:
      - property: date
        direction: DESC
`````

### `Sabloni/Bases/Slucajevi.base`

`````
filters:
  and:
    - categories.contains(link("Slučajevi"))
    - '!file.inFolder("Sabloni")'
properties:
  file.name:
    displayName: Slučaj
  note.subject:
    displayName: Predmet
  note.status:
    displayName: Status
  note.cause:
    displayName: Uzrok
  note.created:
    displayName: Otvoren
views:
  - type: table
    name: Slučajevi
    order:
      - file.name
      - subject
      - status
      - cause
      - created
    sort:
      - property: created
        direction: DESC
  - type: table
    name: Otvoreni
    filters:
      and:
        - status == "otvoren"
    order:
      - file.name
      - subject
      - created
  - type: table
    name: Predmet
    filters:
      and:
        - list(subject).contains(this)
    order:
      - file.name
      - status
      - cause
      - created
`````

### `Sabloni/Dan.md`

`````
---
tags:
  - dnevne
---
`````

### `Sabloni/Izvor.md`

`````
---
categories:
  - "[[Izvori]]"
type: []
author: []
url:
rating:
created: {{date}}
---
`````

### `Sabloni/Mesecna analiza.md`

`````
---
tags:
  - izvestaji
created: {{date}}
---
## Problemi koji se ponavljaju

| Uzrok | Koliko puta | Slučajevi | Predlog kako da se spreči |
|---|---|---|---|

## Slučajevi bez uzroka

## Šta je očišćeno
`````

### `Sabloni/Nedeljni pregled.md`

`````
---
tags:
  - izvestaji
created: {{date}}
---
## Na čemu se radilo

## Zatvoreni slučajevi

## Otvoreno

## Odluke
`````

### `Sabloni/Osoba.md`

`````
---
categories:
  - "[[Ljudi]]"
org: []
created: {{date}}
---
## Kako se znamo

## Sastanci

![[Sastanci.base#Osoba]]
`````

### `Sabloni/Projekat.md`

`````
---
categories:
  - "[[Projekti]]"
type: []
status: aktivan
people: []
start: {{date}}
created: {{date}}
---
## Cilj

## Sledeći korak

## Beleške
`````

### `Sabloni/Sastanak.md`

`````
---
categories:
  - "[[Sastanci]]"
date: {{date}}
people: []
topics: []
---
## Dogovoreno

## Ko šta radi
`````

### `Sabloni/Slucaj.md`

`````
---
categories:
  - "[[Slučajevi]]"
subject: []
status: otvoren
cause:
created: {{date}}
closed:
---
## Simptom

## Pitanja

## Šta je probano

## Šta je nađeno

## Šta je pomoglo

## Uzrok
`````

## Reference

### `references/povratak.md`

`````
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
`````

### `references/sinhronizacija.md`

`````
# Sinhronizacija: putanje, provere, verzije

Ovde su detalji za korake 1, 3, 4 i 7 iz SKILL.md. Putanje su tipične, ne garantovane: uvek izlistaj folder i proveri, ne pretpostavljaj ime. Google Drive ime „My Drive" može biti prevedeno na jezik sistema.

## Gde da tražiš

### macOS

| Servis | Tipična putanja | Lični ili poslovni |
|---|---|---|
| OneDrive | `~/Library/CloudStorage/OneDrive-Personal` | lični |
| OneDrive | `~/Library/CloudStorage/OneDrive-<Ime firme>` | poslovni |
| Google Drive | `~/Library/CloudStorage/GoogleDrive-<nalog>/My Drive` | po nalogu: gmail.com je lični, domen firme poslovni |
| iCloud Drive | `~/Library/Mobile Documents/com~apple~CloudDocs` | lični |
| iCloud, folder Obsidiana | `~/Library/Mobile Documents/iCloud~md~obsidian/Documents` | lični; postoji kad je Obsidian bar jednom napravio vault u iCloud-u |

Brza provera: `ls ~/Library/CloudStorage ~/Library/Mobile\ Documents 2>/dev/null`.

Za iPhone: vault mora biti u folderu `Obsidian` u iCloud Drive-u (`iCloud~md~obsidian/Documents/<ime>`). Ako taj folder ne postoji, najlakše je da korisnik u Obsidian-u na Mac-u napravi nov vault i štiklira „Store in iCloud", a ti zatim popuniš taj folder. Tada je `.obsidian/` već tu, pa ga ne kopiraš.

### Windows

| Servis | Kako da nađeš |
|---|---|
| OneDrive lični | promenljiva `$env:OneDriveConsumer` ili `$env:OneDrive` |
| OneDrive poslovni | promenljiva `$env:OneDriveCommercial`; folder se zove `OneDrive - <Ime firme>` |
| Google Drive | virtuelni disk (podrazumevano `G:`) sa folderom „My Drive"; u režimu Mirror folder je u korisničkom folderu |
| iCloud | `$env:USERPROFILE\iCloudDrive`; ne predlaži za vault |

Brza provera u PowerShell-u: `Get-ChildItem env: | Where-Object Name -like "OneDrive*"` i `Get-PSDrive -PSProvider FileSystem`.

Pazi: OneDrive na Windowsu često sam „preuzme" folder Dokumenti. Ako je `Documents` unutar OneDrive-a, to znači da je OneDrive aktivan, ali vault ipak pravi kao poseban folder u korenu OneDrive-a, ne duboko u Dokumentima.

### Linux

Ni Google Drive ni OneDrive nemaju zvaničan klijent. Predlog je lokalno. Ako korisnik već ima neki alat za sinhronizaciju, iskoristi njegov folder i proveri isto kao gore.

## Dostupno van mreže

| Servis | Šta korisnik klikne | Kako proveravaš |
|---|---|---|
| OneDrive (Mac i Windows) | desni klik na folder → „Always keep on this device" / „Uvek zadrži na ovom uređaju" | Windows: `attrib "<folder>"` pokazuje `P`; Mac: vidi red ispod |
| Google Drive, strimovanje | desni klik → Google Drive → „Available offline" / „Dostupno van mreže" | Mac: vidi red ispod; Windows: ne možeš pouzdano, traži potvrdu ili režim Mirror |
| Google Drive, Mirror | ništa, sve je lokalno | fajl se čita bez interneta |
| iCloud (Mac) | desni klik → „Keep Downloaded" / „Zadrži preuzeto" | vidi red ispod |

Mac, provera fajla: `ls -lO "<fajl>"`. Reč `dataless` u izlazu znači da sadržaj nije na disku. Proveri nekoliko fajlova, a posle postavljanja i ponovo za par dana ako korisnik prijavi da agent „ne vidi" beleške.

Windows, provera fajla: `attrib "<fajl>"`. `P` znači stalno na disku. `U` ili `O` znači da sadržaj može biti samo u oblaku.

## Istorija verzija i obrisano

Jedna rečenica korisniku, prema servisu. Ovo su uobičajena podešavanja; kod poslovnih naloga ih menja firma.

| Servis | Istorija verzija | Obrisani fajlovi |
|---|---|---|
| Google Drive | na drive.google.com desni klik → „Upravljaj verzijama"; za obične fajlove čuva prethodne verzije oko 30 dana (najviše 100) | Otpad, 30 dana |
| OneDrive | na webu ili desni klik → „Istorija verzija" | Korpa za otpatke, 30 dana (lični nalog) |
| iCloud Drive | za obične `.md` fajlove nema istorije verzija | „Nedavno obrisano", 30 dana |
| Lokalno | nema | korpa sistema |

Za iCloud i lokalno ponudi rezervnu kopiju sistema (Time Machine na Mac-u, File History na Windowsu) i Obsidian-ov ugrađeni dodatak „File recovery" (čuva snimke izmena napravljenih u Obsidian-u, ne izmena agenta).

## Duplikati kod sukoba

Kad se ista beleška menja na dva uređaja pre nego što se sinhronizuju, servis ne bira pobednika, nego čuva obe verzije:

- **OneDrive:** jedna kopija dobije ime računara na kraju imena, npr. `Plan-LAPTOP.md`.
- **Google Drive:** sačuva kopiju sa izmenama pored originala; neke fajlove koje ne može da sinhronizuje stavi u folder „Lost and Found" na disku.
- **iCloud:** kopija dobije broj, npr. `Plan 2.md`.

Ne oslanjaj se na reč „conflict" u imenu. Traži beleške čije se ime razlikuje samo po sufiksu (` 2`, ` (1)`, `-<ime računara>`, „conflict", „konflikt"). Prijavi ih korisniku sa razlikom u sadržaju i spoji tek uz njegovo da.
`````

### `references/uvodni-razgovor.md`

`````
# Uvodni razgovor: ko je čovek

Ovo je deo „O tebi" iz koraka 2 u SKILL.md. Cilj je startni kontekst za agenta, a ne upitnik. Četiri kratka pitanja, svako sa predlogom odgovora, da čovek najčešće samo kaže „da" ili ispravi jednu reč. Sve ostalo agent dopunjava usput, dok radi.

## Kako se pravi predlog

Predlog odgovora izvedi ovim redom:

1. **Šta je čovek već rekao** u ovom razgovoru (npr. „treba mi za školu" → nastavnik ili učenik).
2. **Šta vidiš na računaru, samo imena:** imena foldera u Dokumentima i na Desktopu do dubine 2, imena foldera u Drive-u ili OneDrive-u, ime poslovnog naloga za sinhronizaciju (domen firme), instalirani programi kad ih već vidiš. Sadržaj fajlova ne otvaraj.
3. **Kad nemaš ništa:** ponudi 2 do 3 tipična odgovora iz tabele ispod i „nešto drugo".

Uz svaki predlog reci u pola rečenice odakle ti (npr. „vidim foldere Ponude i Klijenti"). Predlog je pretpostavka: ništa ne upisuješ dok čovek ne potvrdi ili ispravi. Ćutanje i „ne znam" nisu potvrda; tada pitanje preskoči i zabeleži kao otvoreno.

Svako pitanje može da se preskoči rečju „preskoči". Ne insistiraj.

## Pitanja

### 1. Čime se baviš

> Čime se baviš? Predlog: **<zanimanje>** (vidim <dokaz>). Ako je tačno, reci „da".

Od odgovora zavise dodatne kategorije (tabela ispod) i režim slučajeva. U istoj poruci, posle potvrde zanimanja, predloži režim: „Serviser si, pa ću svaki problem beležiti kao slučaj. U redu?" ili „Slučaj otvaram kad kažeš ‚zapiši'. U redu?" Osnovnih pet (Projekti, Ljudi, Sastanci, Izvori, Slučajevi) ostaje uvek.

### 2. Na čemu radiš ovih dana

> Na čemu radiš ovih dana? Predlog: **<2 do 3 stvari>** (iz imena foldera koje su skoro menjane / iz onoga što si rekao). Dovoljna su imena.

Svaka potvrđena stvar postaje beleška iz šablona Projekat, sa `status: aktivan`, i stavka u „Aktivni projekti" u Home.md. Ništa ne izmišljaj u telu beleške: samo naslov, svojstva i prazni odeljci.

### 3. Ko su ti ljudi oko posla

> Sa kim najčešće radiš? Predlog: **<imena>** (vidim ih u imenima foldera) ili „preskoči".

Svaka osoba postaje beleška iz šablona Osoba: ime i, ako ga je čovek rekao, uloga i firma. Ništa više. Ne upisuj ništa privatno o drugim ljudima (zdravlje, porodica, novac, adrese, telefoni), ni kad čovek to kaže usput.

### 4. Šta agent ne sme da dira

> Šta ne smem da diram ili čitam? Predlog: **beleške sa tagom `privatno` čitam i menjam samo kad mi kažeš**. Može i nešto drugo, npr. jedan folder ili jedna tema.

Odgovor ide u AGENTS.md, u odeljak „Zabrane vlasnika", njegovim rečima. Ako kaže „nema", upiši „Nema posebnih zabrana." Opšta pravila iz AGENTS.md važe uvek.

## Kategorije po zanimanju

Predlaži najviše dve dodatne kategorije, i to samo kad ih zanimanje zaista traži. Čovek bira; bez potvrde ne praviš nijednu.

| Zanimanje | Predlog dodatnih kategorija |
|---|---|
| nastavnik, trener, predavač | Časovi, Grupe |
| student, učenik | Predmeti, Ispiti |
| majstor, serviser, tehničar | Poslovi, Klijenti |
| preduzetnik, frilenser, mala firma | Klijenti, Ponude |
| menadžer, vođa tima, zaposleni u kancelariji | (osnovne su dovoljne) |
| pisac, novinar, kreator sadržaja | Tekstovi, Ideje |
| roditelj, domaćinstvo | Kuća, Putovanja |

Ime kategorije je u množini. Kvačice u imenu su u redu (`Časovi.md`), kao i u imenima drugih beleški; bez kvačica su samo imena foldera.

### Kako se pravi nova kategorija

Za kategoriju `<K>` (množina) i jedninu `<k>`:

1. `Kategorije/<K>.md`, isto kao postojeće kategorije: tag `kategorije`, `![[<K>.base]]` i rečenica za rad bez Obsidian-a.
2. `Sabloni/Bases/<K>.base`, kopija `Projekti.base` sa `link("<K>")` i kolonama koje imaju smisla.
3. `Sabloni/<k>.md`, šablon sa `categories: ["[[<K>]]"]`, `created: {{date}}` i 2 do 3 prazna odeljka.
4. U AGENTS.md dopiši kategoriju u spisak postojećih i šablon u spisak šablona.

## Osetljivi podaci trećih lica

Ako zanimanje znači tuđe osetljive podatke (lekar, psiholog, advokat, socijalni radnik, knjigovođa, HR), reci jasno u jednoj rečenici: podaci pacijenata, klijenata ili zaposlenih ne idu u ovaj folder, jer je u oblaku i zakon o zaštiti podataka o ličnosti to traži. Drugi mozak je za njegov rad i znanje, ne za tuđe kartone. Tada ne predlaži kategorije Pacijenti ili Klijenti sa ličnim podacima.

## Beleška „O meni"

Potvrđene odgovore upiši u `O meni.md` (šablon u `assets/vault/`), kratko i njegovim rečima. Agent je čita na početku svakog posla (piše u AGENTS.md).

Posle postavljanja agent je dopunjava usput: kad čovek kaže nešto trajno o sebi ili o tome kako voli da se radi, agent predloži jednu rečenicu i upiše je tek uz njegovo „da". Ne zaključuje sam o njegovoj ličnosti, zdravlju ili novcu.
`````

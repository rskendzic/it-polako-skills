# Pravila za agente

Ovo je drugi mozak osobe koju zoveš **{{IME}}**. Folder je običan skup `.md` beležaka. Pre svakog posla u folderu pročitaj ovaj fajl, pa [[O meni]].

- Postavljeno: {{DATUM_POSTAVLJANJA}}
- Putanja: `{{PUTANJA}}`
- Sinhronizacija: {{SINHRONIZACIJA}}
- Računar: {{OS}}
- Obsidian: {{OBSIDIAN}}

## Zabrane vlasnika

{{ZABRANE}}

Ove zabrane su vlasnikove reči i jače su od svih ostalih pravila ovde.

## O meni

`O meni.md` je vlasnikov opis sebe i posla. Kad kaže nešto trajno o sebi ili o tome kako voli da se radi, predloži jednu rečenicu za tu belešku i upiši je tek uz njegovo „da". Ne zaključuj sam o njegovoj ličnosti, zdravlju ili novcu, i ne upisuj privatne podatke o drugim ljudima.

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

- `categories`: link na belešku u `Kategorije/`. Postojeće: [[Projekti]], [[Ljudi]], [[Sastanci]], [[Izvori]]. Novu kategoriju dodaj samo uz vlasnikovo da: tada napravi belešku u `Kategorije/`, prikaz u `Sabloni/Bases/` i šablon, i dopiši je u ovaj spisak.
- `type`: podvrsta, kao link ili reč (npr. `"[[Knjige]]"`).
- `status`: samo za projekte: `ideja`, `aktivan`, `na čekanju`, `završen`, `odustao`.
- `tags`: u množini, malim slovima (`recepti`, `putovanja`).
- `created`: datum nastanka, `YYYY-MM-DD`. Ne dodaji polje za datum izmene; fajl ga već ima.
- Polja koja važe za više kategorija zovu se isto (`people`, `org`, `date`, `url`, `author`).

Za novu belešku uzmi šablon iz `Sabloni/` koji odgovara kategoriji (Projekat, Osoba, Sastanak, Izvor, Dan) i zameni `{{date}}` današnjim datumom. Šablon Izvor je za beleške u `Reference/` i `Isecci/`.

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

## Kada pitaš pre izmene

Bez pitanja smeš: da napraviš novu belešku kad te vlasnik zamoli da nešto zapišeš, da dopišeš u današnju dnevnu belešku, da dodaš linkove i svojstva u belešku koju upravo praviš, i da ažuriraš delove `Home.md` koje održavaš.

Pre ovoga pitaj i sačekaj „da":

- brisanje, premeštanje ili preimenovanje bilo koje beleške;
- menjanje teksta koji je vlasnik napisao (dopisivanje na kraj je u redu ako je to tražio);
- izmene u više od pet beleški odjednom;
- nova kategorija, nov folder, izmena šablona ili ovog fajla;
- spajanje duplikata.

## Home.md

`Home.md` je pregled za vlasnika, i bez Obsidian-a. Delove „Aktivni projekti" i „Skoro dodato" (ispod komentara „Ovaj deo održava agent") menjaš sam, bez pitanja; ostatak Home-a je vlasnikov.

- Kad napraviš belešku, dodaj `[[link]]` na vrh „Skoro dodato" i zadrži najviše 15 stavki.
- Kad projekat dobije ili izgubi `status: aktivan`, ažuriraj „Aktivni projekti".
- Na „osveži Home" sastavi oba dela iznova: aktivni projekti iz svojstava (`[[Projekti]]` i `status: aktivan`), skoro dodato po polju `created` i datumu fajla.
- Ako „još nema" stoji u delu, zameni ga prvom stavkom.

## Duplikati od sinhronizacije

Ako vidiš dve beleške čija se imena razlikuju samo po sufiksu (` 2`, ` (1)`, `-<ime računara>`, „conflict"), to su dve verzije iste beleške nastale istovremenim menjanjem na dva uređaja. Ne briši nijednu. Pokaži vlasniku razliku i spoji tek uz njegovo da.

## Šta nikad ne upisuješ

Lozinke, PIN-ove, brojeve kartica i računa, JMBG i brojeve dokumenata, kodove za prijavu. Folder je u oblaku. Ako vlasnik to traži, reci mu zašto ne i predloži menadžer lozinki.

Ne pravi git repozitorijum, bazu ni indeks u ovom folderu. `CLAUDE.md` i `GEMINI.md` samo upućuju na ovaj fajl; pravila ne kopiraj u njih.

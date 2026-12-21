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

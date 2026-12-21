---
name: postavi-drugi-mozak
description: Postavlja lični drugi mozak, folder beleški koji dele čovek i agent. Koristi kad neko traži sistem beleški, ličnu bazu znanja ili Obsidian vault. Kepano struktura, sinhronizacija po izboru, bez git-a.
license: MIT
metadata:
  author: IT Polako
  version: "0.1.0"
  language: sr-Latn-RS
---

# Postavi drugi mozak

Postavljaš jednom čoveku folder sa beleškama koji on i bilo koji agent (Claude Code, Codex, Cursor, Gemini CLI, Antigravity i drugi) mogu da čitaju i pišu. Drugi mozak je **običan folder sa `.md` fajlovima**. Obsidian je opcioni prozor na taj folder. Nema baze, nema git-a, nema servera.

Korisnik nije programer. Ti izvršavaš komande; on ne mora da otvara terminal.

## Jezik i ton

- Piši na srpskom, latinicom i ekavicom, kratko. Drugi jezik samo kad ga korisnik traži.
- Bez žargona: „folder", „sinhronizacija", „beleška". Ako moraš tehnički izraz, objasni ga u pola rečenice.
- Jedno pitanje po poruci, uz tvoj predlog odgovora. Korisnik treba samo da kaže „da" ili da ispravi.

## Šta pravi

```text
<Drugi mozak>/
├── AGENTS.md          pravila za svakog agenta koji radi u folderu
├── CLAUDE.md          upućuje na AGENTS.md (Claude Code)
├── GEMINI.md          upućuje na AGENTS.md (Gemini CLI)
├── Home.md            ulaz: šta je gde, aktivni projekti, skoro dodato
├── O meni.md          ko je vlasnik i na čemu radi; agent je čita prvu
├── <beleške>.md       sve što korisnik sam piše ide u koren
├── Reference/         stvari iz sveta: knjige, filmovi, mesta, firme
├── Isecci/            tuđi tekstovi sačuvani sa interneta
├── Dnevne/            dnevne beleške, ime YYYY-MM-DD.md
├── Kategorije/        po jedna beleška za svaku kategoriju (Projekti, Ljudi, Slučajevi…)
├── Sabloni/           šabloni beleški (+ Sabloni/Bases za Obsidian prikaze)
├── Prilozi/           slike, PDF-ovi i ostali fajlovi
├── Arhiva/            ono što mesečno čišćenje skloni (ne briše)
└── .obsidian/         tri mala podešavanja, samo ako folder još nije vault
```

Sve to postoji kao gotovi fajlovi u `assets/vault/` ovog skilla. Razreši putanju do direktorijuma ovog skilla i kopiraj odatle.

### Rad sa linka, bez instalacije

Skill se koristi jednom: posle postavljanja pravila žive u `AGENTS.md` u vaultu. Zato ga ne treba instalirati. Ako ti je korisnik dao samo link, pročitaj ovaj `SKILL.md` i `PAKET.md` iz istog foldera: u `PAKET.md` su svi fajlovi iz `assets/vault/` i `references/`, svaki pod naslovom sa putanjom. Gde ovde piše „kopiraj iz `assets/vault/`" ili „pročitaj `references/…`", uzmi to iz `PAKET.md`. Ne izmišljaj fajl koji nisi pročitao; ako ne možeš da pročitaš `PAKET.md`, reci to korisniku.

### Bez pristupa računaru

Ako radiš u pregledaču ili aplikaciji koja ne može da piše u fajlove na korisnikovom računaru (običan chat bez foldera), ne pretvaraj se da si postavio vault. Reci to jednom rečenicom i ponudi jedno od dva:

1. **Gotov folder za preuzimanje:** ako možeš da praviš fajlove (npr. izvršavanje koda), napravi ceo vault po ovom skillu sa prvom beleškom, spakuj ga kao `Drugi mozak.zip` i daj korisniku da ga preuzme i raspakuje u Dokumente. Sinhronizaciju i proveru u novom razgovoru onda radi agent na računaru.
2. **Agent na računaru:** reci mu da isti link nalepi u agenta koji radi sa folderom (Claude desktop sa Cowork-om, Claude Code, Codex, Gemini CLI, Cursor).

### Zašto baš ovako (kepano model)

- **Folderi po poreklu, ne po temi.** Folder kaže *odakle* je beleška (moja, iz sveta, isečak, dnevna), nikad *o čemu* je. Tema i vrsta su u svojstvima, pa se beleška nikad ne seli kad projekat završi.
- **Kategorija je link, ne folder.** `categories: ["[[Projekti]]"]`. Jedna beleška može biti u više kategorija.
- **Linkuj bogato.** Prvo pominjanje osobe, projekta ili pojma je `[[link]]`, i kad ta beleška još ne postoji.
- **Kategorije i tagovi u množini.** Datumi uvek `YYYY-MM-DD`.

Ovo je prilagođeni kepano model. Kepano u ličnom vaultu drži kategorije u korenu; ovde su u `Kategorije/` da koren ostane pregledan čoveku koji ne koristi Obsidian.

### Svaki agent, sa Obsidian-om ili bez njega

- **Pravila za agenta su na jednom mestu**, u `AGENTS.md`. Codex, Cursor i Antigravity ga čitaju sami. `CLAUDE.md` i `GEMINI.md` samo upućuju na njega, jer Claude Code i Gemini CLI podrazumevano traže svoj fajl. Pravila ne kopiraj u njih, da se ne raziđu.
- **Obsidian je dodatak.** Prikazi u `Kategorije/` (Obsidian Bases) rade samo u Obsidian-u. Bez njega pregled je `Home.md`: delove „Aktivni projekti", „Otvoreni slučajevi" i „Skoro dodato" održava agent, a na „osveži Home" ih ponovo sastavi iz svojstava beležaka.
- **Agent u browseru** (Gemini, ChatGPT i slični uz Drive ili OneDrive) može da čita beleške, ali ne vodi folder. Za pisanje i održavanje treba agent na računaru.
- **Isti folder u svakom razgovoru.** Agenti čitaju pravila samo iz foldera u kojem su pokrenuti. Kako se folder otvara u kojem agentu je u `references/povratak.md`; to je poslednji korak postavljanja.

### Šta agent radi posle postavljanja

Skill samo postavlja folder. Ono što agent radi svaki dan piše u `AGENTS.md` u vaultu, jer posle postavljanja skill možda nije ni instaliran. Ukratko:

- **Slučajevi.** Problem (kvar, greška, „ne znam kako") postaje beleška u kategoriji Slučajevi, i kad agent ništa ne uradi: automatski za zanimanja gde se problemi ponavljaju, ostalima na „zapiši". Pre toga agent traži slične slučajeve. Na kraju pita jedno kratko pitanje: rešeno ili ne, šta je pomoglo, šta je bio uzrok. Bez odgovora slučaj ostaje otvoren i agent pita za njega sledeći put.
- **Učenje iz ispravki.** Ispravka ide u „Zapažanja" u `O meni.md`. Kad se ista ponovi, agent pita „Hoćeš li ovo uvek?", i na „da" ona postaje pravilo u „Kako volim da se radi".
- **Zapis razgovora** u dnevnoj belešci, jedan red, ne transkript.
- **Izveštaji.** Nedeljni pregled; mesečna analiza grupiše slučajeve po uzroku i predlaže kako da se spreči uzrok, ne samo leči posledica. Ide uz mesečno čišćenje u `Arhiva/`.
- **Najviše jedan predlog na početku razgovora:** otvoren slučaj, pa čišćenje, pa nedeljni pregled. Agent sam ne zna da je prošlo vreme; vidi datume u `Home.md` tek kad ga čovek pozove.

Polje `cause` (uzrok) je ono što analizu čini korisnom: bez njega bi se brojali simptomi. Zato agent isti uzrok uvek piše istim rečima.

## Postupak

### 1. Izviđanje (bez pitanja)

Utvrdi sam, pre prvog pitanja:

1. **Operativni sistem** (macOS, Windows, Linux) i koji si agent.
2. **Postojeći vault.** Potraži foldere sa `.obsidian/` ili `AGENTS.md` u kućnom folderu do dubine 3 i u folderima sinhronizacije (`references/sinhronizacija.md`). Ne ulazi dublje i ne čitaj sadržaj beleški, samo imena foldera i broj `.md` fajlova.
3. **Sinhronizacija.** Koji klijenti su instalirani i koji su lični, a koji poslovni. Putanje i provere su u `references/sinhronizacija.md`. Pročitaj ga sada.

Ako nađeš postojeći vault, idi na [Postojeći vault](#postojeći-vault) i ne pravi novu strukturu preko njega.

### 2. Prva beleška, pre svih pitanja

Čovek treba da vidi vrednost u prvom minutu, ne posle osam pitanja.

1. **Napravi strukturu** (korak 6, tačke 1 do 5) u `Drugi mozak` u njegovom folderu Dokumenti. Polja koja još ne znaš popuni sa „još nije podešeno"; režim slučajeva je za sada „na zahtev". Ime foldera ne pitaj; reci da može da ga preimenuje.
2. **Pitaj:** „Šta želiš da sačuvaš da ti bude pri ruci sledeći put?" Uz pitanje daj 2 do 3 primera koji mu odgovaraju po onome što si video ili čuo (npr. „kako si poslednji put podesio ruter", „broj dela za mašinu", „recept koji uvek tražiš"). Lozinke i kodovi ne idu.
3. **Zapiši tu jednu stvar** kao belešku u korenu, njegovim rečima, sa `created` i linkovima na ono što pominje. Dodaj je u „Skoro dodato" u `Home.md` i upiši red u današnju dnevnu belešku (pravila u `AGENTS.md`).
4. **Pokaži gde je:** putanja i ime beleške, i otvori je u njegovom programu za tekst. Zatim je nađi pretragom po jednoj njegovoj reči (vidi [Pretraga](#pretraga)) i reci: „Ovako ću je naći i sledeći put."
5. **Pitaj da li sada ili kasnije:** „Hoćeš sad još par kratkih pitanja da prilagodim folder tebi i podesim telefon i rezervnu kopiju, ili kasnije?" Ako kaže kasnije, u `Home.md` pod „Podešavanje" upiši šta je ostalo i pređi na [Predaja](#9-predaja-povratak-u-novom-razgovoru). Agent to nudi na početku sledećeg razgovora.

### 3. Pitanja o tebi

Jedno pitanje po poruci. **Svako pitanje ima predložen odgovor**, izveden iz izviđanja, prve beleške i onoga što je čovek rekao, da on najčešće samo kaže „da" ili ispravi jednu reč. Uz predlog reci u pola rečenice odakle ti. Predlog nije odgovor: ništa ne upisuješ dok ga čovek ne potvrdi ili ispravi. Preskoči pitanje na koje već znaš odgovor, i dozvoli „preskoči". Detalji, predlozi i primeri su u `references/uvodni-razgovor.md`; pročitaj ga pre prvog pitanja.

1. **Kako da te zovem?** Predlog: ime sa naloga na računaru.
2. **Čime se baviš?** Od toga zavise najviše dve dodatne kategorije i režim slučajeva (vidi ispod).
3. **Na čemu radiš ovih dana?** 2 do 3 stvari postaju prve beleške u Projektima.
4. **Sa kim najčešće radiš?** Imena postaju prve beleške u Ljudima.
5. **Šta ne smem da diram ili čitam?** Ide u AGENTS.md kao pravilo.

**Režim slučajeva.** Kad je zanimanje takvo da se problemi ponavljaju i vredi ih pratiti (serviser, tehničar, održavanje, majstor, IT podrška, proizvodnja), predlog je „svaki problem beležim kao slučaj". Ostalima je predlog „slučaj otvaram kad kažeš ‚zapiši'". Pitaj to u istoj poruci kao potvrdu zanimanja, sa predlogom. Upiši izbor u `AGENTS.md`; čovek ga kasnije menja rečima „ubuduće beleži sve probleme" ili obrnuto.

### 4. Tehnika

1. **Telefon.** „Hoćeš li beleške da otvaraš i na telefonu? Koji telefon?" Ovo menja izbor sinhronizacije, pa ide pre nje.
2. **Gde da sinhronizujem.** Predlog po pravilu iz [Izbor sinhronizacije](#5-izbor-sinhronizacije). Navedi šta si video na računaru i zašto predlažeš baš to.
3. **Obsidian.** „Hoćeš li Obsidian kao prozor na beleške? Nije obavezan." Ako kaže da, a nije instaliran, uputi ga na obsidian.md; instalaciju radi on.

### 5. Izbor sinhronizacije

Predlog se bira ovim redom. Prvi koji važi je predlog; korisnik bira.

1. **iPhone i hoće Obsidian na telefonu** → iCloud, folder `Obsidian` u iCloud Drive-u (samo uz Mac). Obsidian na iOS-u zvanično ne podržava Google Drive ni OneDrive. Ako je računar Windows, a telefon iPhone, reci da besplatnog pouzdanog puta nema i ponudi: lokalno + Obsidian Sync (plaćen, odluka je njegova) ili beleške na telefonu samo za čitanje kroz aplikaciju Drive/OneDrive.
2. **Lični OneDrive je instaliran** (Microsoft okruženje) → OneDrive.
3. **Google Drive za desktop je instaliran** → Google Drive.
4. **Mac bez ičega od toga** → iCloud Drive.
5. **Ništa** → lokalno, bez sinhronizacije. Reci da tada nema rezervne kopije ni istorije verzija, i ponudi da kasnije premestite folder.

Pravila koja važe uvek:

- **Poslovni OneDrive ili Google nalog firme ne predlaži** za lične beleške. Firma upravlja tim nalogom; kad čovek promeni posao, beleške ostaju firmi. Ako je jedini klijent poslovni, reci to otvoreno i predloži lokalno ili lični nalog. Ako on ipak izabere poslovni, poštuj izbor i upiši ga u AGENTS.md.
- **iCloud na Windowsu ne predlaži.** Obsidian upozorava da tamo pravi duplikate i kvari fajlove.
- **Jedan folder, jedna sinhronizacija.** Ne stavljaj vault u folder koji već sinhronizuju dva servisa. Ako je Dokumenti već u OneDrive-u (čest slučaj na Windowsu), folder je već sinhronizovan i premeštanje ne treba.
- **Ne menjaj podešavanja klijenta za sinhronizaciju sam.** Kaži korisniku gde da klikne, pa proveri rezultat.

**Premeštanje.** Ako izabrano mesto nije gde je folder sada, pitaj jednom i premesti ceo folder `Drugi mozak` (to je folder koji si napravio pre nekoliko minuta). Posle premeštanja ažuriraj putanju u `AGENTS.md` i proveri da je prva beleška tu.

**Dostupno van mreže.** Drive, OneDrive i iCloud podrazumevano mogu da drže samo „senku" fajla, a sadržaj spuste tek kad ga neko otvori; agent i pretraga tada ne vide beleške. Uputi korisnika da folder označi kao stalno dostupan na računaru (tačan klik za svaki servis je u `references/sinhronizacija.md`) i proveri komandom iz istog fajla. Ako ne možeš da proveriš (npr. Google Drive u režimu strimovanja na Windowsu), traži da ti potvrdi šta vidi, ili predloži režim „Mirror" (preslikavanje). Lokalni folder preskače ovaj korak.

### 6. Pravljenje i popunjavanje strukture

Tačke 1 do 5 radiš već u koraku 2; tačke 6 i 7 posle pitanja.

1. Kopiraj `assets/vault/` u folder, osim `.obsidian/` (tačka 3). **Pravilo bez prepisivanja:** fajl koji već postoji ne diraš; preskočiš ga i to zabeležiš.
2. Napravi prazne foldere `Reference/`, `Isecci/`, `Dnevne/`, `Prilozi/` i `Arhiva/`.
3. Iz `.obsidian/` kopiraj samo fajlove kojih u folderu nema, i to dok Obsidian nije otvoren na tom folderu (inače ih Obsidian prepiše). U njima su samo folderi za šablone, dnevne beleške i priloge, i tipovi svojstava.
4. `CLAUDE.md` i `GEMINI.md` kopiraj uvek, bez obzira koji si agent: čovek sutra može da pređe na drugog. Ako neki već postoji, ne diraj ga, nego proveri da li upućuje na `AGENTS.md` i reci korisniku ako ne upućuje.
5. U `AGENTS.md`, `Home.md` i `O meni.md` popuni polja pisana velikim slovima u `{{…}}`; ono što još ne znaš je „još nije podešeno". Oznake `{{date}}` u šablonima ostavi; njih popunjava Obsidian, a agent ih menja datumom kad sam pravi belešku.
6. **Posle tehnike:** u `AGENTS.md` upiši sinhronizaciju, putanju i Obsidian da/ne.
7. **Posle pitanja o tebi:** popuni `O meni.md` potvrđenim odgovorima, njegovim rečima (nepotvrđeno ostaje „još nije rečeno"). Napravi potvrđene dodatne kategorije po `references/uvodni-razgovor.md`. Za svaki potvrđeni posao napravi belešku iz šablona Projekat (`status: aktivan`) i upiši je u „Aktivni projekti" u `Home.md`. Za svaku potvrđenu osobu napravi belešku iz šablona Osoba, samo sa imenom i ulogom. Zabrane i režim slučajeva upiši u `AGENTS.md`. Kad je sve podešeno, u `Home.md` pod „Podešavanje" upiši „završeno".

Imena foldera i sistemskih fajlova su bez kvačica (`Sabloni`, `Isecci`), jer Mac i Windows različito zapisuju š, č, ž u imenima fajlova i sinhronizacija ume od toga da napravi duplikat. Imena beleški smeju da imaju kvačice.

### 7. Proba

1. Kod sinhronizacije: zamoli korisnika da na drugom uređaju ili na webu servisa vidi da li se pojavila prva beleška. Ako nema drugog uređaja, preskoči i reci to.
2. Ako je Obsidian instaliran: neka otvori folder kao vault („Open folder as vault") i potvrdi da vidi Home. Ako nije, otvori mu `Home.md` u običnom programu za tekst i pokaži da se sve čita i bez Obsidian-a.
3. Ne briši prvu belešku. Nema probnih beleški; prava beleška je proba.

### 8. Šta reći pre kraja

Kratko, i samo ono što se tiče njegovog izbora:

1. Gde je folder i kako se sinhronizuje.
2. **Kako da ti se obraća:** „zapiši…", „šta sam zabeležio o…", „imam problem sa…". Agent pre posla čita `AGENTS.md`.
3. **Duplikati kod sukoba.** Kad se ista beleška menja na dva uređaja pre nego što se sinhronizuju, servis čuva obe verzije pod dva imena. To nije kvar. Agent ih prijavi i spoji tek uz njegovo da.
4. **Istorija verzija** za njegov servis, jednom rečenicom (`references/sinhronizacija.md`). Za iCloud i lokalno reci otvoreno da istorije verzija nema i ponudi Time Machine (Mac) ili File History (Windows), ili Obsidian-ov dodatak „File recovery".
5. **Šta agent radi sam.** Posle razgovora upiše kratak zapis u dnevnu belešku, ne ceo transkript. Probleme beleži kao slučajeve po izabranom režimu i na kraju pita samo „rešeno ili ne, šta je pomoglo, šta je bio uzrok". Kad ga ispraviš dvaput isto, pita da li da to postane pravilo. Jednom mesečno predloži čišćenje u `Arhiva/` i analizu problema koji se ponavljaju; briše samo uz posebno „da". Pravila su u `AGENTS.md`.
6. **Podsetnik za čišćenje.** Agent sam ne zna da je prošao mesec; vidi to tek kad ga čovek pozove i pogleda datum u `Home.md`. Zato ponudi podsetnik za 1. u mesecu (i, ako želi, nedeljni za petak): događaj u njegovom kalendaru ili zakazan zadatak u agentu, ako tvoj alat to ima. Pravi ga tek uz njegovo „da"; ako alata nema, reci mu da ga upiše sam, jednom rečenicom: „Podsetnik 1. u mesecu: reci agentu ‚očisti vault'".
7. **Navika:** jednom nedeljno pogleda `Home.md` i nove beleške koje je agent napravio, i ispravi ono što ne valja.
8. **Šta ne ide u beleške:** lozinke, brojevi kartica i računa, JMBG, kodovi.

### 9. Predaja: povratak u novom razgovoru

Postavljanje je gotovo tek kad čovek nađe svoju belešku u **novom** razgovoru. Ovo je poslednji korak, i kad je ostatak podešavanja odložen.

1. Iz `references/povratak.md` uzmi kako se u njegovom agentu otvara isti folder i reci mu to u dve do tri rečenice, njegovim rečima (bez terminala gde god može).
2. Daj mu tačnu rečenicu za proveru: „Šta sam zabeležio o <tema prve beleške>?"
3. Reci šta je uspeh: agent odgovori i kaže iz koje beleške je odgovor (`[[ime beleške]]`).
4. Reci šta ako agent ne zna za folder: prva poruka u novom razgovoru je „Radimo u folderu <putanja>. Pročitaj AGENTS.md."
5. Upiši ovu rečenicu i u `Home.md` pod „Kako da tražiš od agenta", da je ima i sutra.

## Postojeći vault

- Ne premeštaj, ne preimenuj i ne menjaj postojeće beleške.
- Ponudi jedno od dva:
  1. **Dodaj pravila:** samo `AGENTS.md` (prilagođen stvarnoj strukturi koju vidiš, ne kepano strukturi) i `Home.md` ako ga nema.
  2. **Nov folder** pored starog, po ovom skillu. Stare beleške ostaju gde jesu; selidba je poseban posao i ne radiš je bez izričitog „da" za svaki korak.
- Ako je vault u gitu, ne diraj git i ne uklanjaj ga.

## Pretraga

Bez vektorske baze. Beleške su tekst:

- macOS i Linux: `rg -il "<reč>" -g '!Sabloni/**' -g '!Kategorije/**' -g '!AGENTS.md' -g '!Home.md' "<vault>"`, a ako `rg` ne postoji, `grep -ril --include='*.md' --exclude-dir=Sabloni --exclude-dir=Kategorije --exclude-dir=.obsidian --exclude=AGENTS.md --exclude=Home.md "<reč>" "<vault>"`.
- Windows (PowerShell): `Get-ChildItem "<vault>" -Recurse -Filter *.md | Where-Object { $_.FullName -notmatch '\\(Sabloni|Kategorije)\\' -and $_.Name -notin 'AGENTS.md','Home.md' } | Select-String -Pattern "<reč>" -List`.
- Šabloni, kategorije, `AGENTS.md` i `Home.md` su isključeni jer sadrže reči kao „sastanak" i „projekat", pa bi zatrpali svaki rezultat.
- Po svojstvima: traži red u frontmatter-u, npr. `categories:` pa `[[Projekti]]`, ili `status: aktivan`.
- Srpske reči imaju padeže: traži koren („sastan", „Marko"), ne celu reč.

Isto uputstvo je u `AGENTS.md`, da ga ima svaki agent posle postavljanja. Za „koji su mi projekti aktivni" bez Obsidian-a traži `[[Projekti]]` pa `status: aktivan` u istim fajlovima.

## Zabranjeno

- Ne instaliraj ništa na računar korisnika (Obsidian, klijente za sinhronizaciju, `rg`) bez njegovog izričitog „da". Najčešće je bolje da instalira on.
- Ne menjaj podešavanja sinhronizacije, sistema ni drugih aplikacija.
- Ne čitaj sadržaj tuđih ili postojećih beleški pri izviđanju.
- Ne uvodi git, bazu, vektorsku pretragu, dodatke za Obsidian ni skripte koje korisnik mora da pokreće.
- Ne pravi foldere po temama (Posao, Zdravlje, Projekti…). Tema je u svojstvima.
- Ne obećavaj istoriju verzija koju izabrani servis nema.
- Ne pravi podsetnik, događaj u kalendaru ni zakazan zadatak bez čovekovog „da".
- Ne upisuj ceo razgovor u vault; samo kratak zapis.

## Provera pre predaje

- Struktura postoji i nijedan postojeći fajl nije prepisan.
- `AGENTS.md`, `Home.md` i `O meni.md` nemaju nepopunjeno polje velikim slovima u `{{…}}`.
- Svaki predlog odgovora koji je upisan čovek je potvrdio.
- `CLAUDE.md` i `GEMINI.md` postoje i upućuju na `AGENTS.md`.
- Folder je dostupan van mreže ili je korisnik potvrdio da jeste (osim lokalno).
- Prva beleška postoji, nađena je pretragom i čovek zna gde je.
- Polja koja nisu podešena piše „još nije podešeno", a „Podešavanje" u `Home.md` kaže šta je ostalo.
- Korisnik zna kako da otvori isti folder u novom razgovoru i kojom rečenicom da proveri.
- Korisnik zna: gde je folder, kako se obraća agentu, šta su duplikati, ima li istoriju verzija (ako je podešavanje završeno).

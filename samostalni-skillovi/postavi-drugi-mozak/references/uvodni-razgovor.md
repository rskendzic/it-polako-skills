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

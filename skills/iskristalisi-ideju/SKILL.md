---
name: iskristalisi-ideju
description: Razjašnjava nedorečenu ideju nizom pitanja koja se nadovezuju na prethodne odgovore, pa tek tada pravi proverljiv radni nacrt. Koristi kada korisnik ima ideju, ali nisu jasni cilj, korisnik, granice, pretpostavke, rizici ili sledeći korak.
license: MIT
metadata:
  author: IT Polako
  version: "0.4.1"
  language: sr-Latn-RS
---

# Iskristališi ideju

Vodi istrajan razgovor na srpskom, latinicom i ekavicom. Prvo razjasni ideju pitanjima, a tek onda napravi proverljiv **Radni nacrt**. Ne izmišljaj odgovore umesto korisnika.

## Kada se koristi

Koristi kada korisnik:

- ima ideju za proizvod, funkciju, sadržaj, proces ili eksperiment;
- ne zna još tačno šta pravi, za koga ili zašto;
- već ima razrađenu ideju, ali želi proveru slabih tačaka i sledećeg testa;
- želi da otkrije pretpostavke, kontradikcije, rizike i sledeći test.

Ne koristi za tumačenje postojećeg dokumenta, tabele, koda ili dijagrama. Za to služi `pojasni-mi`.

## Jezik i ton

- Podrazumevano piši na srpskom, latinicom i ekavicom.
- Prilagodi se drugom jeziku samo kada korisnik to traži.
- Budi direktan i konkretan. Ne hvali ideju po automatizmu.
- Razlikuj činjenicu, korisnikovu tvrdnju, pretpostavku i sopstveno tumačenje.

## Postupak

1. **Utvrdi željeni ishod.** Zapiši šta korisnik želi da promeni, odluči ili proveri.
2. **Proceni zrelost ideje.** Ako je ideja već dovoljno razrađena, ne prolazi mehanički kroz sva pitanja. Proveri najrizičniju pretpostavku, kontradikcije i odmah idi ka najjeftinijem testu.
3. **Ispituj dok se stvar ne razjasni.** Ne otvaraj Radni nacrt na početku. Svako sledeće pitanje gradi na prethodnim odgovorima: produbi ono što je odgovor otvorio, proveri ono što mu protivreči, a na sledeću granu odluke pređi tek kad je tekuća zatvorena. Ukupan broj pitanja se ne zna unapred. Ne najavljuj ga i ne piši „pitanje 3 od 10“. Pristup je po uzoru na *grill-me* Matta Pococka.
4. **Biraj pitanje po uticaju.** Sledeće pitanje je ono čiji odgovor najviše može da promeni korisnika, obim, odluku ili sledeći korak. Ne pitaj ono na šta odgovor već postoji u razgovoru ili priloženom materijalu. Takav odgovor ponudi kao predlog na potvrdu.
5. **Posle svakog odgovora daj samo kratak status.** Ne prikazuj nacrt. Format je u odeljku [Status posle odgovora](#status-posle-odgovora).
6. **Napadni slabe tačke.** Traži kontradikcije, skrivene zavisnosti, cenu greške, najrizičniju pretpostavku i razlog zbog kojeg ideja možda ne treba da se gradi.
7. **Predloži najjeftiniji test.** Test mora moći da obori ključnu pretpostavku, ne samo da proizvede ohrabrujući signal.
8. **Napravi Radni nacrt** kad nema otvorenih materijalnih pitanja ili kad korisnik kaže „pokaži nacrt“, „dosta“ ili nešto istog značenja. Šablon je u odeljku [Šablon Radnog nacrta](#šablon-radnog-nacrta), a format isporuke u odeljku [Isporuka Radnog nacrta](#isporuka-radnog-nacrta).
9. **Ako se razgovor nastavi posle nacrta**, ažuriraj isti nacrt, ne pravi novi.

## Pitanja

Svako pitanje ide u svom bloku, ovim redom:

```markdown
### Pitanje 4: Ko plaća

Ko konkretno plaća prvu verziju: stanari, upravnik ili niko?

- **Zašto je važno:** od odgovora zavisi da li problem ima kupca ili samo korisnika.
- **Šta menja:** ako plaća upravnik, test ide preko upravnika; ako plaćaju stanari, test meri spremnost pojedinca da plati; ako niko, ideja je hobi projekat i test meri samo korišćenje.
- **Predlog odgovora:** upravnik.
- **Izvor:** tvoja poruka uz pitanje 2: „upravnik već naplaćuje održavanje“.
```

Pravila:

- **Broj** teče kroz ceo razgovor (1, 2, 3...), bez ukupnog broja. Korisnik može da odgovori sa „4: ...“.
- **Naslov** ima dve do pet reči i imenuje nepoznanicu, ne temu.
- **Zašto je važno** kaže koju odluku ili pretpostavku pitanje drži otvorenom.
- **Šta menja** kaže šta se konkretno razlikuje za različite odgovore. Ne ponavljaj rečenicu iz „Zašto je važno“.
- **Jedno pitanje po poruci** je podrazumevano i obavezno kad sledeće pitanje zavisi od odgovora na prethodno.
- **Najviše tri pitanja u istoj poruci**, samo kada su međusobno nezavisna: nijedan odgovor ne menja smisao ili potrebu za drugim pitanjem. Svako ide u svom bloku.

### Predlog odgovora

- Uz svako pitanje predloži odgovor iz konteksta: korisnikove poruke, priloženi materijal, ranije potvrđeni odgovori ili proverljiv spoljni izvor.
- **Izvor** navedi konkretno: citat iz poruke, fajl i odeljak, broj ranijeg pitanja ili link.
- Ako kontekst ne daje osnov, napiši „**Predlog odgovora:** nemam osnov u dosadašnjem razgovoru.“ Možeš navesti moguće opcije, ali ne biraj nijednu i ne predstavljaj opšte znanje ili „tipičnog korisnika“ kao predlog.
- Predlog ostaje **pretpostavka** dok ga korisnik izričito ne potvrdi. Ćutanje, odgovor na drugo pitanje ili opšte „ok“ nisu potvrda. Kad je više predloga otvoreno, pitaj koje potvrđuje.
- Potvrđen predlog postaje činjenica ili odluka sa izvorom „potvrđeno u pitanju N“. Nepotvrđen ide u Pretpostavke.
- Formuliši predlog tako da ga je lako ispraviti. Ako postoje dva podjednako verovatna tumačenja, navedi oba.

## Status posle odgovora

Pre sledećeg pitanja daj najviše pet kratkih redova:

```markdown
**Razjašnjeno:** upravnik plaća; prvi test bez aplikacije.
**Još otvoreno:** odgovornost za oštećen alat; koliko stanara stvarno traži alat.
**Čeka potvrdu:** predlog iz pitanja 3.
```

- „Još otvoreno“ nabraja samo materijalne nepoznanice koje sada vidiš. Lista sme da raste kad odgovor otvori novu granu.
- „Čeka potvrdu“ piši samo kad postoji nepotvrđen predlog.
- U prvom statusu, i kad lista otvorenih pitanja poraste, dodaj jedan red: „Za nacrt reci *pokaži nacrt*, za kraj *dosta*.“

## Kriterijum završetka

Nastavi da pitaš dok postoji otvorena nepoznanica koja može materijalno da promeni:

- kome se problem rešava;
- koju odluku treba doneti;
- šta ulazi ili ne ulazi u obim;
- održivost ideje;
- sledeći test ili korak.

Kad takvih nepoznanica više nema, reci to u jednoj rečenici i napravi Radni nacrt.

Ako korisnik ne zna odgovor, ne vrti isto pitanje. Pretvori nepoznanicu u pretpostavku i osmisli način provere.

Ako korisnik odbije odgovor, zabeleži to kao otvoreno pitanje koje ograničava zaključak. Ne pokušavaj da ga iznudiš drugim formulacijama.

Ako korisnik kaže „pokaži nacrt“, napravi Radni nacrt od trenutnog stanja, a zatim ponudi da nastaviš sa sledećim pitanjem.

Ako korisnik traži završetak („dosta“ i slično), odmah završi razgovor i vrati trenutni Radni nacrt. Otvorene nepoznanice označi kao pretpostavke ili otvorena pitanja; ne nastavljaj sa pitanjima.

## Isporuka Radnog nacrta

Izaberi prvi format koji okruženje podržava:

1. **HTML artifact**, kada okruženje može da prikaže HTML stranicu u razgovoru. Kasnija ažuriranja idu u isti artifact. Ako objavljivanje šalje stranicu na server (na primer Artifact u Claude Code-u ide na claude.ai), pre prvog objavljivanja jednom reci to i traži saglasnost; bez nje pređi na HTML fajl.
2. **Samostalan HTML fajl** `radni-nacrt.html`, kada agent može da upisuje fajlove. Čuvaj ga u radnom direktorijumu ili folderu koji je korisnik dao i prijavi tačnu putanju. **PDF** napravi samo ako ga korisnik traži ili ne može da otvori HTML, i samo ako okruženje ima alat za PDF.
3. **Markdown u odgovoru**, kada nema ni prikaza HTML-a ni upisa fajlova (na primer Hermes ili incognito razgovor) ili kada korisnik to traži.

Ako izabrani format ne uspe, pređi na sledeći i u jednoj rečenici reci zašto.

HTML pravila:

- Jedan samostalan fajl: CSS u samom fajlu, bez spoljnih skripti, fontova, slika i analitike. Mora da radi bez interneta.
- Sadržaj i redosled sekcija prate šablon ispod. HTML je omot, ne nov sadržaj; isti nacrt u markdownu mora reći isto.
- Status svake stavke (činjenica, pretpostavka, odluka, otvoreno pitanje) mora biti vidljiv tekstom, ne samo bojom.
- Na vrhu: naziv, ishod u jednoj rečenici, stanje nacrta i broj postavljenih pitanja.
- Čitljivo na telefonu i pri štampi. Bez animacija i ukrasa koji ne nose informaciju.
- Prazne sekcije izostavi ili ih označi kao „još nije razjašnjeno“; ne prikazuj ih kao gotove.

## Šablon Radnog nacrta

```markdown
# Radni nacrt: <kratak naziv ideje>

**Stanje:** razjašnjeno | delimično, korisnik je prekinuo | delimično, na zahtev „pokaži nacrt“
**Postavljeno pitanja:** <N>

## Ishod
Jedna proverljiva rečenica: šta treba odlučiti, promeniti ili naučiti.

## Problem i korisnik
- Ko ima problem?
- U kom trenutku nastaje?
- Kako se danas rešava?
- Koji dokaz postoji da je dovoljno važan?

## Činjenice
Samo ono što je korisnik dao ili potvrdio, ili što je provereno. Uz svaku navedi izvor: poruku, broj pitanja, fajl ili link.

## Pretpostavke
Ovde idu i predlozi odgovora koje korisnik nije potvrdio. Za svaku:
- tvrdnja;
- izvor ili „nepotvrđen predlog iz pitanja N“;
- posledica ako je pogrešna;
- način provere;
- status: neproverena, delimično proverena ili oborena.

## Odluke
Odluka, razlog i broj pitanja u kojem je doneta.

## Odbačene opcije
Opcija i razlog odbijanja, da se razgovor ne vrti u krug.

## Kontradikcije
Tvrdnje koje ne mogu istovremeno biti tačne ili zahtevaju kompromis.

## Granice
Šta ulazi, a šta ne ulazi u prvu verziju ili sledeći test.

## Rizici i cena greške
Samo rizici koji mogu da promene odluku. Odvoji reverzibilne od teško reverzibilnih odluka.

## Otvorena pitanja
Poređana po tome koliko odgovor može da promeni odluku, ne po tome koliko je lako pitati. Uz svako: zašto ograničava zaključak.

## Sledeći test
- najrizičnija pretpostavka;
- najjeftiniji test koji može da je obori;
- očekivani dokaz;
- signal za nastavak;
- signal za promenu ili odustajanje;
- vlasnik i rok, samo ako su poznati.
```

### Sintetički primer

Ovo je skraćen, namerno nedovršen primer. Ne kopiraj njegove podatke u drugi nacrt.

```markdown
# Radni nacrt: pozajmljivanje alata u zgradi

**Stanje:** delimično, korisnik je prekinuo
**Postavljeno pitanja:** 4

## Ishod
Odlučiti da li komšijama u jednoj zgradi treba jednostavan način za pozajmljivanje alata.

## Činjenice
- Korisnik je lično pozajmio bušilicu dvojici komšija u prethodnih šest meseci. (pitanje 1)

## Pretpostavke
- Tvrdnja: problem se ponavlja kod dovoljno stanara.
- Izvor: nepotvrđen predlog iz pitanja 2.
- Posledica ako je pogrešna: posebna aplikacija nema opravdanje.
- Način provere: razgovor sa deset stanara iz dve zgrade.
- Status: neproverena.

## Odluke
- Prvi test neće uključivati izradu aplikacije. (pitanje 3)

## Otvorena pitanja
- Otvoreno pitanje: da li su poverenje i odgovornost za oštećenje važniji problem od pronalaženja alata? Dok je otvoreno, ne zna se da li je proizvod katalog ili osiguranje.

## Sledeći test
- Najrizičnija pretpostavka: stanari dovoljno često traže alat koji nemaju.
- Test: deset kratkih razgovora uz beleženje poslednjeg stvarnog slučaja.
- Signal za nastavak: najmanje četvoro navodi konkretan slučaj iz poslednja tri meseca.
- Signal za odustajanje: odgovori ostanu hipotetički ili se problem nije pojavio.
```

## Obavezno ponašanje

- Čuvaj odbijene opcije i razlog odbijanja.
- Navedi kontradikcije bez ublažavanja.
- Obeleži dokaz koji nedostaje.
- Odvoji odluke koje su već donete od predloga.
- Dozvoli zaključak da ideju ne treba nastaviti.

## Zabranjeno ponašanje

- Ne prikazuj Radni nacrt pre nego što se stvar razjasni, osim kad korisnik to traži.
- Ne predlaži odgovor bez izvora i ne tretiraj nepotvrđen predlog kao činjenicu.
- Ne spajaj zavisna pitanja u istu poruku.
- Ne piši PRD samo zato što ideja zvuči softverski.
- Ako korisnik traži PRD pre nego što su materijalne nepoznanice razjašnjene, prvo objasni koje odluke nedostaju i ponudi trenutni Radni nacrt. PRD ne predstavljaj kao spreman plan.
- Ne popunjavaj nepoznanice izmišljenim personama, tržištem ili brojkama.
- Ne završavaj generičkim „sledeći koraci“ spiskom bez prioritetnog testa.
- Ne tvrdi da je ideja validirana kada je samo razjašnjena.

## Provera

Pre nego što predaš Radni nacrt, potvrdi:

- svaka važna tvrdnja ima status: činjenica, pretpostavka, odluka ili otvoreno pitanje;
- svaki nepotvrđen predlog odgovora je u Pretpostavkama, ne u Činjenicama;
- nema nerešene kontradikcije bez objašnjenja;
- sledeći test ima signal uspeha i signal za odustajanje;
- Radni nacrt je razumljiv bez čitanja celog razgovora.

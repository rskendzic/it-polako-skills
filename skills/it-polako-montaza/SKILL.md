---
name: it-polako-montaza
description: Montira IT Polako talking-head klip od originalnog snimka telefona (4K HLG) do završnog fajla, sa transkriptom po rečima, izborom tejkova, naslovom i titlovima u stilu serijala, umecima kao podeljen ekran, HDR renderom i proverom. Koristi samo kada postoje originalni snimak, produkcione beleške ili scenario, vizuelne reference i fontovi serijala.
license: MIT
metadata:
  author: IT Polako
  version: "0.4.0"
  language: sr-Latn-RS
---

# IT Polako montaža

Montiraj jedan IT Polako klip od originalnog snimka do završnog fajla. Snimak je izvor istine za govor, reference su izvor istine za izgled, a završni fajl se proverava pre nego što se prijavi uspeh.

## Kada se koristi

Koristi kada postoje:

- jedan originalni snimak govornika, obično telefon, vertikalno, 4K, HLG;
- produkcione beleške ili scenario klipa;
- vizuelne reference objavljenih klipova, bar jedan kadar sa naslovom i jedan sa običnim titlom;
- font fajlovi serijala.

Ne koristi za pisanje ili popravku scenarija, za objavu ni za montažu bez originala.

Ako projekat ima sopstveni postupak montaže, na primer projektni `SKILL.md` sa odeljcima Inputs, Workflow i Verification, on ima prednost. Ovaj skill dodaje proverena pravila izgleda i izvršenja.

## Jezik i ton

- Titlovi prate izgovoreno, ne scenario.
- Izveštaj je na srpskom, latinicom i ekavicom, kratak i bez ulepšavanja.

## Postupak

1. **Ulazi.** Pročitaj zadatak, produkcione beleške, scenario, reference i fontove (`fc-scan`). Ako fajl nedostaje, prijavi tačno koji pre prvog koraka montaže i dopuni ga iz šablona projekta ili ranijeg klipa uz saglasnost korisnika. Bez referenci i fontova ne pravi grafiku u zamenskom izgledu. Zapiši sha256, veličinu i vreme izmene originala. Proveri da li u istom folderu radi drugi agent (`find . -newer <fajl zadatka> -type f`). Ako radi, rad i izlaz drži u svom podfolderu (`work/<agent>/`, `output/<agent>/`) i ne presnimavaj tuđe fajlove. Fontovi po ulozi: `title-heavy.ttf` za naslov i poentu, `typewriter-medium.ttf` za titl, `title.ttf` nije za naslove.
2. **Snimak.** Pokreni `ffprobe` i zapiši rezoluciju, rotaciju, fps, kodek, prenosnu funkciju, primarne boje, Dolby Vision i `start_time` audio toka. Pre bilo kakve konverzije pitaj. Podrazumevano: isti kadar i fps, HEVC 10-bit HLG BT.2020, a Dolby Vision metapodaci se gube.
3. **Jedan transkript po rečima.** Prati [transkript i rez](references/transkript-i-rez.md). Ispravi vremena za `start_time` audio toka. Nejasne reči razreši bodovanjem kandidata nad celom rečenicom iz snimka, ne scenarijem. Titl piše izgovoreni oblik, i kada je kolokvijalan.
4. **Izbor tejkova i rez.** Za svaki tejk proveri da li je početak ponovljen, jer prepoznavanje govora spaja ponovljene fraze. Neprekinut tejk ima prednost nad rezom usred rečenice. Izmeri energiju zvuka na ivicama svakog segmenta i 1,2 s oko njih: kratka reč posle pauze ume da ostane van granice tišine. Kada naslov ili poenta citiraju rečenicu, izaberi tejk čije reči odgovaraju i isti oblik koristi u oba.
5. **Jedan tretman.** Svaki vizuelni element ima narativni posao: naslov, obični titlovi, naglasci, umeci i kraj. Izgled prati [izgled serijala](references/izgled.md). Animirani svet, kada ga klip ima, prati [motion graphic](references/motion-graphic.md). Kvalitet grafike prati [kvalitet grafike](references/kvalitet-grafike.md), a snimak ekrana kao umetak [snimak ekrana](references/snimak-ekrana.md). Pre punog pregleda pokaži grubi rez, pa animatik u maloj rezoluciji, ali već u pravom izgledu.
6. **Pregled.** Pre pregleda pokreni prepoznavanje govora nad isečenim zvukom i uporedi ga sa titlovima reč po reč. Napravi lak pregled u nižoj rezoluciji kroz HLG→SDR LUT (`scripts/hlg_boje.py lut`). Sam pogledaj ključne frejmove: naslov uz referencu, ulaz i izlaz iz umetka, poentu i poslednji frejm. Kadriranje i raspored se rešavaju na pregledu. Ako je korisnik tu, pokaži mu pregled i sačekaj odobrenje pre 4K rendera.
7. **Završni render.** Prati [HLG postupak](references/hlg.md). Ako okruženje ograničava trajanje poziva ili memoriju, radi po [ograničenom okruženju](references/ograniceno-okruzenje.md). Iz HLG mastera napravi jedan SDR fajl za objavu na svim platformama, po odeljku „Izvoz za objavu” u istoj referenci. HLG fajl ne ide na Facebook ni Instagram.
8. **Izveštaj.** Navedi tačnu putanju fajla, šta je kreativno urađeno, kako je postupak primenjen i šta nije provereno.

## Obavezno ponašanje

- Govor iz snimka ima prednost nad scenarijem. Titl piše ono što je rečeno, i u kolokvijalnom obliku („upustvo”), ne standardni pravopis.
- Naslov se meri na referenci i pre rendera stavlja uporedo sa njom.
- Klip ima dva naslovna trenutka: hook na početku i poentu. Između njih nema naslova odeljaka.
- Efekat u umetku pokazuje ideju rečenice, po [efektima umetaka](references/efekti.md). Nijedan efekat nije ukras.
- Umetak koji traje duže od jedne rečenice ide u podeljen ekran: gore umetak, dole govornik.
- Snimljeni kadar govornika se ne rotira i ne menja mu se perspektiva. Motion graphic je nezavisan sloj i sme da kruži, menja perspektivu i ima sopstveni ritam.
- Original ostaje netaknut. Rezolucija, fps i kolor namera ostaju kao u originalu, osim ako korisnik odobri drugačije.
- Za objavu ide jedan SDR fajl (H.264, BT.709) za sve platforme, napravljen kroz LUT pregleda. HLG master se ne objavljuje: na Meti je dao 360p i 720p sa ispranim bojama.
- Stvarni dokument se prikazuje stvarnim tekstom. Ilustracija se označava kao ilustracija, a prazan šablon je vidljivo prazan.
- Maketa telefona, kartica ili umetak nikad ne prekrivaju lice. Poenta iza govornika mora da ostane čitljiva.
- Za pojmove se koriste stvarni snimci i fotorealistične prazne podloge sa animiranim tekstom, ne predmeti i ikone nacrtani od nule.
- Bez muzike i risera, osim ako produkcione beleške traže drugačije. Zvučni efekat uz motion graphic je izuzetak koji korisnik odobrava po klipu.

## Zabranjeno ponašanje

- Ne biraj font po imenu fajla i ne zamenjuj dostavljenu porodicu drugom bez odobrenja.
- Ne veruj transkriptu da u tejku nema ponovljenih fraza.
- Ne seci po granici tišine bez provere energije posle nje.
- Ne dodaji međunaslove između naslova i poente.
- Ne tvrdi da je nešto preslušano ako nije preslušano uhom. Napiši čime je provereno.
- Ne tvrdi da je klip montiran po veštini ako postupak nije stvarno primenjen.
- Ne objavljuj klip.
- Ne predaj HLG master kao fajl za objavu i ne pravi različite fajlove po platformi.
- Ne briši i ne presnimavaj tuđe fajlove.
- Ne šalji animatik u zamenskom izgledu kao predlog ideje.
- Ne spajaj ilustraciju i stvaran snimak prelazom koji ih predstavlja kao isti događaj.

## Provera

Završeno je tek kada:

- sha256 originala je isti pre i posle;
- broj frejmova po delu i ukupno odgovara planu, a na spojevima nema duplikata ni skokova (`tblend` razlika);
- `ffprobe` HLG mastera pokazuje očekivanu rezoluciju i fps, HEVC Main10, `arib-std-b67` i `bt2020`;
- `ffprobe` fajla za objavu pokazuje istu rezoluciju i fps, H.264 High, `bt709`, `yuv420p`, i isto trajanje kao master; boje grafike na SDR frejmu odgovaraju pregledu;
- naslov stoji uporedo sa referencom i odgovara joj po težini, nagibu, širini i senci;
- prepoznavanje govora nad finalom daje sve rečenice redom, uz napomenu da ponavljanja ne otkriva;
- glasnoća je izmerena: cilj oko −14 LUFS, true peak najviše −1 dBTP; ako true peak ograniči pojačanje, prijavljena je postignuta vrednost;
- svaki deo ima grafiku i na poslednjem frejmu; par jednakih skokova `tblend` razlike oko jednog frejma znači jedan loš frejm;
- prepoznavanje govora nad finalom poklapa se sa titlovima reč po reč;
- RMS na svakoj ivici reza je na nivou šuma;
- ako je traženo poređenje sa verzijom drugog agenta, uzorkovani su isti trenuci iz oba finala i poređeni kadriranje, bezbedne zone, izgled serijala, titlovi, vernost govoru i bitrate;
- izveštaj navodi šta nije provereno: preslušavanje uhom, označene reči, prikaz na HDR ekranu, sinhronizaciju usana.

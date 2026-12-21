# Kvalitet grafike

Naučeno na klipovima o skijama, čitanju koda i botovima (novembar 2026). Korisnik prvo ocenjuje izgled; tehnički ispravna, ali jeftina grafika se vraća.

## Šta izgleda dobro

- Stvarno: snimak aplikacije ili stranice, zvanični logotip, stvaran kadar iz snimka. Logotipi se uzimaju sa zvaničnih stranica ili press materijala, uz zapisan izvor i datum.
- Za pojam bez stvarnog snimka: fotorealistična **prazna podloga** (pisaća mašina sa praznim papirom, otvorena prazna knjiga, laptop sa praznim ekranom, telefon sa tamnim ekranom, sveska) i preko nje animirano kucanje, mastilo, marker, precrtavanje. Tekst na podlozi je izgovoreni ili stvarni tekst, ne izmišljen rezultat.
- Podlogu može da napravi alat za generisanje slika. Ako agent nema takav alat, traži je od korisnika ili drugog agenta, sa praznim površinama i bez teksta, logotipa i lica.
- Panel sa tamnoplavom podlogom i tankom mrežom, staklene kartice i žute pilule daju dosledan okvir.
- Za složeniju animaciju HTML sa GSAP-om ili three.js, renderovan kroz pregledač, daje glađe ivice i pokret od crtanja sliku po sliku.

## Šta izgleda loše

- Predmeti i ikone nacrtani od nule: patika od poligona, domaće ikonice, papirne kartice od pravougaonika.
- Previše malih elemenata u panelu koji se na telefonu ne čitaju.

## Raspored

- Maketa telefona, kartica ili umetak nikad ne prekrivaju lice. Kada nema slobodnog prostora pored glave, ide u gornji panel.
- Poenta iza govornika stoji iznad temena, a kosa pokriva samo donji deo slova. Visinu meri na maski.
- Kartice na zidu iza govornika idu u slobodan prostor oko glave i ramena, ne iza tela, inače se ne vide.

## Redosled

1. Grubi rez bez grafike, odobren.
2. Animatik u maloj rezoluciji, ali već u pravom izgledu i sa pravim fontovima.
3. Pregled sa svim slojevima.
4. Završni render.

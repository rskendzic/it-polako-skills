# Snimak ekrana kao umetak

Važi za snimak rada u aplikaciji ili pregledaču koji ide u gornji panel.

- Snimci ekrana na računaru često imaju promenljiv broj frejmova u sekundi. Kadrove biraj po vremenu (`CAP_PROP_POS_MSEC` u OpenCV-u), ne po rednom broju frejma.
- Iseci meni sistema, tabove i adresnu traku. Zamaskiraj ime naloga, plan i sve što nije deo priče.
- Izbaci lažne početke: kucanje pa brisanje, zalutale klikove.
- Za panel zumiraj oko 2,5× i vodi virtuelnu kameru za radnjom: polje za unos, odgovor, klik u bočnoj traci, rezultat. Između položaja glatko (smoothstep), ne skokom.
- Ubrzaj čekanje i kucanje (kucanje oko 8×), odgovor sporije, rezultat skoro realno, pa kratko zadrži poslednji kadar.
- Snimak dokazuje ono što se vidi, na primer da je zadatak podešen, a ne da je kasnije izvršen. Ne dodaj obaveštenje ili rezultat koji se nije desio.
- Ilustraciju i stvaran snimak razdvoji tvrdim rezom.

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

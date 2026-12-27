# Proiect de licență — Petre Horia-Ioan

## Etapa 01 — Webcam-ul laptopului

Aplicația afișează în timp real imaginea de la camera aleasă. Cadrele rămân
în memoria calculatorului. Aplicația nu salvează fotografii sau filmări și
nu trimite imagini în rețea.

### Pornire în VS Code pe Windows

Deschide folderul proiectului în VS Code, apoi deschide un terminal PowerShell.
Dacă mediul `.venv` este deja pregătit, rulează direct comanda de mai jos.

```powershell
.\.venv\Scripts\python.exe .\main.py
```

1. Așteaptă să apară fereastra **Webcam - Q pentru oprire**.
2. Mișcă mâna în fața camerei și verifică dacă imaginea se actualizează.
3. Selectează fereastra video și apasă **Q**. Funcționează și **q** sau butonul **X**.
4. Rulează din nou aceeași comandă. Dacă imaginea reapare, camera a fost eliberată la oprire. Închide din nou cu **Q**.

### Alegerea camerei și verificarea erorilor

Indexul este numărul prin care OpenCV alege camera. Implicit se folosește
`0`. Pentru a încerca o altă cameră, schimbă indexul în comandă.

```powershell
.\.venv\Scripts\python.exe .\main.py --camera 1
```

Pentru a verifica mesajul de eroare, încearcă un index inexistent pe laptop.

```powershell
.\.venv\Scripts\python.exe .\main.py --camera 99
```

La un index inexistent, programul afișează „Nu pot deschide camera cu indexul 99.”
și se oprește. OpenCV poate afișa și avertismente tehnice în engleză înaintea
mesajului. Un index negativ sau un text este respins înainte de accesarea camerei.

Dacă webcam-ul nu se deschide sau imaginea este neagră, verifică următoarele.

- Închide aplicațiile care pot folosi camera, inclusiv aplicația Cameră din Windows, Teams și filele de apel video.
- În Setările Windows, caută „Cameră” și verifică permisiunile pentru cameră și pentru aplicațiile desktop.
- Verifică obturatorul fizic, tasta de dezactivare a camerei și, pentru o cameră externă, conexiunea USB.
- Încearcă indexul `0`, apoi `1` dacă există mai multe dispozitive. Poți verifica webcam-ul și în aplicația Cameră din Windows. Închide-o înainte de a retesta programul.

### Pregătirea unui mediu nou

Acești pași sunt necesari doar dacă lipsește `.venv`. Versiunea testată local
este Python 3.14.4 pe 64 de biți. Din rădăcina proiectului, rulează în PowerShell
cu Python 3.14 instalat.

```powershell
py -3.14 --version
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Comenzile folosesc direct interpretorul din `.venv`, deci activarea manuală
este opțională. Pentru butonul de rulare din VS Code, alege din
**Python: Select Interpreter** interpretorul `.venv\Scripts\python.exe`.

### Cum funcționează programul

- `citeste_index_camera()` citește opțiunea `--camera` și verifică dacă reprezintă un număr întreg nenegativ.
- `afiseaza_webcam()` deschide camera cu OpenCV. La fiecare trecere prin buclă, `read()` citește un cadru, adică o imagine din fluxul video. Dacă citirea reușește, `imshow()` afișează cadrul.
- `waitKey(1)` permite actualizarea ferestrei și întoarce codul tastei apăsate. La **q** sau **Q**, funcția se încheie. Programul verifică și închiderea din **X**.
- Blocul `finally` se execută și la o eroare. `release()` eliberează camera, iar `destroyAllWindows()` închide ferestrele OpenCV ale aplicației.

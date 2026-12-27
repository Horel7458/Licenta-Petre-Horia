# Jurnalul proiectului de licență

## Etapa 01 — Proiectul minim și webcam-ul laptopului

- Data și versiunea locală verificată — 27.12.2026, commit local `85df861` („Initial commit”), plus modificările locale ale etapei 01. Folderul VS Code este `LicentaPetreHoria`. Fișierul `AGENTS.md` exista deja, neurmărit de Git, și a rămas nemodificat.
- Stare — gata pentru verificare de către student.
- Ce funcționează — alegerea camerei prin `--camera` (implicit `0`), afișarea locală a fluxului video, oprirea cu **q**, **Q** sau **X** și eliberarea camerei inclusiv la eroare. Aplicația nu salvează și nu transmite imagini.
- Fișiere modificate — am creat `main.py`, `requirements.txt`, `.gitignore` și `PROGRES.md`. Am actualizat `README.md`. Mediul local `.venv` este exclus din Git.

### Comenzi și rezultate

- `py -3.14 --version` — Python 3.14.4 pe 64 de biți. Comanda globală `python` a indicat scurtătura Microsoft Store. Am folosit `py -3.14 -m venv .venv`, apoi interpretorul din proiect.
- `.\.venv\Scripts\python.exe -m pip install --only-binary=:all: opencv-python` — s-au instalat `opencv-python` 5.1.0.95 și dependența NumPy 2.5.5.
- `.\.venv\Scripts\python.exe -m pip install -r .\requirements.txt` și `.\.venv\Scripts\python.exe -m pip check` — cerințe îndeplinite, fără conflicte.
- `.\.venv\Scripts\python.exe -m py_compile .\main.py` — compilare reușită. Am corectat afișarea diacriticelor când ieșirea era redirecționată prin Windows și am retestat `--help` și mesajele de eroare.
- `.\.venv\Scripts\python.exe .\main.py --camera 99` — OpenCV a emis avertismente tehnice, apoi programul a semnalat în română că nu poate deschide camera și s-a oprit cu codul 1. Valorile `-1` și `abc` au fost respinse înainte de deschiderea camerei, cu codul 2.
- `git check-ignore -v .venv/Scripts/python.exe __pycache__/main.pyc` — ambele căi sunt ignorate. `git diff --check` — fără erori.

### Verificări pe echipament și prin simulare

- **Cameră reală** — Windows a detectat USB2.0 HD UVC WebCam. Am apelat funcția `afiseaza_webcam()` de două ori pe indexul 0, dintr-un test rulat în memorie cu `.\.venv\Scripts\python.exe -X utf8 -`. La fiecare pornire s-au afișat 10 cadre de 640 × 480 pixeli. OpenCV a raportat fereastra vizibilă și a recepționat caracterul trimis automat ferestrei, întâi `q`, apoi `Q`. Ambele rulări s-au încheiat cu codul 0. A doua deschidere a reușit.
- **Simulare** — șapte cazuri verificate cu `unittest.mock` în memorie. Am simulat camera ocupată, citirea nereușită, lipsa imaginii, erori OpenCV la citire și la afișare, întreruperea de la tastatură și închiderea ferestrei. În toate cazurile s-au apelat o singură dată `release()` și `destroyAllWindows()`. Am verificat separat închiderea unei ferestre OpenCV printr-un mesaj de închidere, cu imagini sintetice.
- Verificări manuale rămase — studentul verifică vizual mișcarea în timp real și apasă fizic **Q** cu fereastra video activă. Nu am evaluat vizual conținutul imaginilor.
- Punctul exact de reluare — din terminalul PowerShell al proiectului, rulează `.\.venv\Scripts\python.exe .\main.py`, închide cu **Q** și repetă pentru a confirma redeschiderea.
- Următoarea etapă propusă, încă neîncepută — 02, localizarea plăcuței în imagine. Se așteaptă comanda studentului.

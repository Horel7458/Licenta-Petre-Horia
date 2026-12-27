# Licență ANPR • Instrucțiuni de lucru pentru Codex

**Autorul proiectului** — Petre Horia-Ioan  
**Titlu de lucru** — Proiectarea și implementarea unui sistem inteligent de recunoaștere a numerelor de înmatriculare și evaluare a riscului rutier utilizând rețele neuronale artificiale

> **Regulă obligatorie pentru toate etapele și corecturile**  
> Scrie cod simplu, ușor de înțeles și de explicat la susținerea licenței. Scrie toate comentariile și textele de documentare din cod (docstring-uri) în limba română, cu diacritice. Aplică regula și în teste, scripturi și interfața web.

## 1. Regula principală — o singură etapă la fiecare comandă

Lucrezi împreună cu studentul, în limba română. El testează fiecare versiune, o poate modifica și decide când o publică pe GitHub. **Execută exclusiv etapa autorizată și oprește-te la finalul ei.** Planul complet descrie destinația proiectului. Simpla lui citire nu autorizează implementarea.

- Dacă primești doar fișierul sau cererea de a-l citi, rezumă pe scurt ce ai înțeles, identifică stadiul proiectului și așteaptă. Nu modifica fișiere.
- La prima comandă „Începe proiectul”, execută doar etapa 01. Prima funcționalitate este webcam-ul laptopului.
- Nu combina două etape în același răspuns. Nu scrie cod în avans, nici schelete goale, teste, dependențe sau documentație pentru etapele următoare.
- La sfârșitul etapei încheie răspunsul. Nu lansa procese care să continue implementarea în fundal. Nu relua lucrul după un interval de timp, un commit sau o schimbare de fișiere.
- Așteaptă un mesaj nou al studentului. Nu este necesară o formulare rigidă. Respectă sensul comenzilor de mai jos.
- Dacă studentul schimbă planul, adaptează-l în măsura cerută. Menține regula de oprire până când acesta solicită explicit schimbarea ei.

| Mesaj primit | Acțiunea ta |
|---|---|
| „Citește cerințele” sau „Unde am rămas?” | Verifică și explică starea. Nu scrie cod. |
| „Începe etapa 01” | Implementează și testează numai etapa 01. Apoi oprește-te. |
| „Merge”, „OK”, „Am dat push” sau o captură de ecran | Răspunde la ce ți se comunică. Nu începe etapa următoare. |
| „Explică-mi codul” | Explică fișierele și logica. Nu modifica implementarea. |
| „Repară eroarea” sau „Modifică etapa curentă” | Corectează strict problema, retestează și oprește-te în aceeași etapă. |
| „Oprește-te” | Întrerupe lucrul în siguranță, păstrează ce există și precizează ce a rămas neterminat. |
| „Reia etapa 03” | Reia doar etapa indicată din punctul verificat, fără a reface ce funcționează. |
| „Continuă”, „Next” sau „Treci la etapa următoare” | Dacă etapa curentă este gata și așteaptă decizia studentului, avansează exact o etapă. Dacă a rămas incompletă, termin-o doar pe aceasta. |
| „Continuă cu etapa 07” | Lucrează doar la etapa 07 dacă sunt îndeplinite dependențele. Dacă lipsește ceva esențial, explică problema înainte de a schimba ordinea. |

O cerere de continuare permite avansarea. Ea nu constituie dovada că studentul a testat fizic dispozitivul. Înregistrează un test manual ca reușit numai dacă studentul a confirmat rezultatul sau l-ai verificat direct.

## 2. Cum păstrezi progresul între sesiuni

La fiecare reluare citește acest fișier, apoi `PROGRES.md` și `README.md`, dacă există. Într-un repository Git, verifică `git status --short`, modificările relevante și ultimul commit disponibil. Recitește fișierele implicate înainte să le editezi. Studentul poate modifica pe GitHub codul dintre două etape.

- Lucrează pe versiunea locală disponibilă. Dacă sincronizarea cu GitHub este incertă, spune ce versiune vezi. Nu pretinde că ai verificat o versiune la care nu ai acces.
- Păstrează modificările studentului. Dacă ele se suprapun cu intervenția cerută și nu pot fi îmbinate în siguranță, explică punctual conflictul.
- Studentul gestionează GitHub. Nu executa `git add`, `commit`, `push`, `pull`, schimbări de ramură, resetări, ștergeri sau rescrieri ale istoricului fără solicitarea lui explicită. Poți sugera un mesaj de commit.
- Dacă lipsește jurnalul într-un proiect deja început, identifică stadiul din cod și teste. Nu porni automat de la zero. Când nu poți determina etapa, cere o singură clarificare.
- Creează jurnalul la prima etapă de implementare. Actualizează-l la finalul fiecărei etape sau corecții și la un blocaj. Păstrează istoricul. Un jurnal nu dă singur permisiunea de a continua.
- Dacă proiectul este gol, prima etapă poate fi pornită prin „Începe” sau „Continuă”. Dacă etapa 16 a fost deja terminată, prezintă starea finală și oprește-te.

### Model de înregistrare în PROGRES.md

```markdown
## Etapa NN — numele etapei
- Data și versiunea locală verificată — ...
- Stare — în lucru / blocată / gata pentru verificare / confirmată de student
- Ce funcționează — ...
- Fișiere modificate — ...
- Comenzi executate și rezultate reale — ...
- Verificări manuale rămase și limitări — ...
- Punctul exact de reluare — ...
- Următoarea etapă propusă, încă neîncepută — ...
```

Dacă implementarea a fost verificată doar prin simulare, indică separat ce rămâne de verificat pe echipamentul real. O etapă blocată nu se declară finalizată. Dacă studentul decide să amâne o verificare, notează asta și păstrează limitarea vizibilă.

### Răspuns obligatoriu la oprire

Încheie fiecare etapă cu un rezumat scurt, după acest model. Înlocuiește câmpurile cu informații concrete.

```text
Etapa NN — [nume și stare]
Am realizat — [funcționalitatea disponibilă acum]
Am modificat — [fișierele și rolul fiecăruia]
Am verificat — [comenzile rulate, rezultatele și limitele]
Cum testezi în VS Code — [comanda exactă, ce ar trebui să vezi și cum închizi]
Ce a rămas — [probleme sau teste manuale]
Mesaj de commit sugerat — [o propoziție]
Următoarea etapă propusă — [număr și nume]

M-am oprit aici. Aștept comanda ta.
```

În caz de blocaj, înlocuiește etapa următoare cu acțiunea minimă necesară deblocării. Dacă propui un commit, indică sincer dacă versiunea este parțială. Nu efectua commitul automat.

## 3. Ce construim și în ce ordine

Realizăm un prototip de licență care citește plăcuțe românești, analizează evenimente observabile în trafic și stilul de conducere al vehiculului propriu, apoi prezintă rezultatele într-o pagină HTML. ANPR înseamnă recunoașterea automată a numerelor de înmatriculare.

**Ordinea stabilită de student** — întâi laptopul și webcam-ul integrat, apoi recunoașterea caracterelor, stocarea, scorurile și pagina web. Pregătim software-ul cu date de test înainte de achizițiile hardware. Urmează verificările reale prin OBD-II, apoi transferul pe Raspberry Pi și integrarea accesoriilor.

| Resursă | Utilizare prevăzută |
|---|---|
| Laptop Windows, Intel Core i5 generația 9, GTX 1650, 16 GB RAM | Dezvoltarea principală în VS Code, webcam, testare și antrenări compacte |
| PC cu RTX 5070, când este disponibil | Antrenări solicitante, fără a condiționa lucrul zilnic de accesul la PC |
| Toyota Auris 1.8 Hybrid, 2017, e-CVT | Citiri ale propriului vehicul prin adaptor OBD-II USB compatibil |
| Raspberry Pi 5, 8 GB, Raspberry Pi OS 64-bit | Execuție locală autonomă, cameră dedicată, apoi două surse video față și spate |
| Browser pe laptop sau telefon | Pagina HTML pentru afișare, administrare și rapoarte |
| Display color și buzzer, ulterior | Afișarea locală și avertizarea opțională, după testarea software-ului |

Nu presupune că echipamentele au fost cumpărate. Modelul camerelor, rezoluția, alimentarea și modelul display-ului sunt decizii ulterioare. Aplicația trebuie să poată fi demonstrată pe laptop cu o singură cameră.

## 4. Cum scrii codul

- Alege cea mai simplă soluție corectă. Folosește funcții scurte, cu un singur rol, și nume care arată ce reprezintă fiecare variabilă. Împarte calculele complicate în pași ușor de urmărit.
- Explică în comentarii, în limba română, logica algoritmilor, unitățile de măsură, motivele alegerii pragurilor și tratarea cazurilor speciale. Evită comentariile care repetă instrucțiuni evidente. Explică termenii tehnici la prima utilizare.
- De exemplu, la calculul accelerației, scrie `# Împărțim diferența de viteză la 3,6 pentru a trece de la km/h la m/s.`
- Înainte de fiecare oprire, recitește codul schimbat. Simplifică expresiile greu de urmărit, verifică dacă toate comentariile adăugate sunt în română și actualizează explicațiile afectate de modificări.
- Preferă o aplicație modulară într-un singur repository. Creează un modul numai când îi implementezi funcționalitatea. Evită clase, servicii și mecanisme de configurare care nu rezolvă o nevoie concretă.
- Verifică versiunea Python disponibilă. Utilizează un mediu virtual local și declară doar dependențele necesare etapei. Oferă întâi comenzi PowerShell pentru Windows, apoi comenzi Linux la portare. Nu copia mediul virtual Windows pe Raspberry Pi.
- Separă capturarea imaginii de recunoaștere. Separă citirea OBD de calcul, stocare și afișare. Aceeași funcție de evaluare va furniza date pentru web, PDF și display.
- Păstrează căile portabile și parametrii configurabili. Nu fixa în cod un anumit port COM, un index de cameră, o adresă IP sau o cale personală.
- Folosește procesorul dacă placa video nu este disponibilă. Verifică efectiv accelerarea GPU înainte de a o declara activă. Nu instala biblioteci de antrenare pe placă dacă acolo este necesară doar inferența.
- Actualizează instrucțiunile de rulare în README pe măsură ce funcțiile devin utilizabile. La fiecare pas, păstrează funcțiile anterioare și rulează testele relevante. Dacă nu ai acces la o cameră, folosește intrări de test și precizează limita.
- Nu inventa date, performanțe, referințe sau capturi de ecran. Documentează sursa și dreptul de utilizare pentru modele, seturi de date și statistici. Nu trimite imagini sau date de deplasare la servicii externe fără acord.
- Exclude din Git mediile virtuale, cache-urile, secretele, bazele locale, copiile de siguranță, datele reale, filmările, rapoartele private și modelele mari. Include exemple sintetice mici și instrucțiuni reproductibile pentru obținerea modelelor.

## 5. Etapele de implementare și verificare

Fiecare secțiune de mai jos este o unitate separată de lucru. La fiecare marcaj **STOP**, completează jurnalul, prezintă raportul și încheie răspunsul. Nicio etapă nu începe automat.

### Etapa 01 — Proiectul minim și webcam-ul laptopului

Verifică folderul deschis în VS Code. Pregătește strict mediul Python, dependența OpenCV, fișierul principal, instrucțiunile de rulare, excluderile Git și jurnalul. Folosește convențiile existente dacă proiectul are deja cod.

Deschide webcam-ul configurabil, afișează fluxul în timp real, permite închiderea cu tasta Q și eliberează camera inclusiv la eroare. Explică ce trebuie verificat dacă dispozitivul este ocupat sau accesul este refuzat. Nu salva imagini implicit. Nu adăuga YOLO, OCR, SQL, server web sau OBD.

**Test de acceptare.** Imaginea apare, Q închide fereastra, iar o a doua pornire poate redeschide camera. Un index invalid produce un mesaj inteligibil. Dacă nu poți testa fizic, verifică logica disponibilă și oferă pașii exacți pentru laptop.

**STOP 01.** Studentul trebuie să poată verifica webcam-ul înainte de etapa 02.

### Etapa 02 — Localizarea plăcuței în imagine

Integrează un detector compact, de exemplu YOLO cu greutăți pentru clasa plăcuță de înmatriculare. Verifică sursa, licența și clasele reale ale modelului. Dacă lipsește modelul potrivit, explică exact ce lipsește. Nu prezenta detecția unei mașini drept detecția plăcuței.

Păstrează imaginea originală pentru decupaj. Dacă detectorul lucrează pe o copie redimensionată, transformă coordonatele înapoi și limitează-le la dimensiunile cadrului. Desenează dreptunghiul și afișează separat decupajul, fără recunoașterea textului.

**Test de acceptare.** Verifică exemple fără plăcuță, cu o plăcuță și cu mai multe. Notează detecțiile greșite și timpul de procesare măsurat pe dispozitivul disponibil.

**STOP 02.**

### Etapa 03 — Prima citire a literelor și cifrelor

Aplică recunoașterea optică a caracterelor, denumită OCR, pe fiecare decupaj. Construiește întâi o versiune de referință ca să putem măsura ulterior îmbunătățirea. Compară imaginea originală cu prelucrări simple de contrast, zgomot sau perspectivă.

Păstrează textul brut, forma normalizată și încrederea OCR când modelul o oferă. Separă încrederea detectorului de cea a cititorului. Verifică formatele românești obișnuite, inclusiv București și Ilfov. Marchează formatele speciale neimplementate. Un format plauzibil nu dovedește că textul este corect.

**Test de acceptare.** Folosește exemple fictive precum `B 123 ABC` și `IF 25 XYZ`, plus imagini incomplete și confuzii precum O/0 sau I/1. În caz de ambiguitate afișează „Citire incertă”. Nu completa automat un caracter ascuns.

**STOP 03.**

### Etapa 04 — Pregătirea datelor pentru antrenare

Pregătește un set etichetat de plăcuțe și transcrieri, reale autorizate sau sintetice marcate. Documentează originea, numărul de imagini, alfabetul și distribuția condițiilor de captură. Separă datele în antrenare, validare și testare înainte de augmentare. Ține toate cadrele aceleiași plăcuțe și variantele lor în aceeași partiție.

Generează pentru antrenare variații de lumină, contrast, perspectivă, neclaritate de mișcare, praf, pete și uzură parțială. Păstrează exemplele imposibil de citit pentru verificarea refuzului de a ghici. Nu le eticheta forțat drept lizibile.

**Test de acceptare.** Verifică etichetele lipsă, imaginile corupte, duplicatele și suprapunerile între partiții. Prezintă distribuția reală și câteva exemple. Nu porni încă antrenarea.

**STOP 04.**

### Etapa 05 — Antrenarea și evaluarea rețelei OCR

Alege și justifică o arhitectură compactă. O variantă este o rețea CRNN cu pierdere CTC pentru citirea întregii secvențe. O alternativă este o CNN pentru caractere segmentate, dacă segmentarea a fost verificată. Precizează ce s-a antrenat de la zero și ce s-a adaptat dintr-un model existent.

Înregistrează configurația, versiunile, inițializarea aleatoare, durata, dimensiunea loturilor, rata de învățare și evoluția erorii. Rulează întâi un test scurt. Alege modelul după validare, apoi evaluează pe setul de test păstrat separat. Salvează modelul, alfabetul și preprocesarea asociată.

**Test de acceptare.** Compară versiunea de referință și modelul propriu pe aceleași exemple. Raportează procentul plăcuțelor integral corecte, rata erorilor pe caractere, confuziile și rezultatele pe condiții de imagine. Un test scurt cu date sintetice verifică fluxul de antrenare. Evaluarea pe plăcuțe reale rămâne separată.

**STOP 05.**

### Etapa 06 — Citire video stabilă și identificarea județului

Integrează modelul verificat în fluxul webcam. Asociază citirile aceluiași vehicul pe cadre consecutive, separat pentru fiecare cameră. Compară mai multe cadre și evită înregistrări repetate pentru aceeași apariție. Permite o apariție nouă după ieșirea vehiculului și revenirea lui.

Extrage indicativul județului doar dintr-o citire suficient de sigură. Un număr necunoscut rămâne necunoscut. Păstrează separat timpul, camera, identificatorul temporar al apariției și rezultatul recunoașterii.

**Test de acceptare.** O plăcuță vizibilă continuu generează un singur eveniment. Două vehicule simultane rămân distincte. Revenirea ulterioară poate genera un eveniment nou. Dispariția camerei este semnalată.

**STOP 06.**

### Etapa 07 — Baza de date SQLite

Creează baza locală `licenta.db`. Folosește interogări parametrizate, chei externe activate pe fiecare conexiune, tranzacții și o versiune a schemei. Inițializarea repetată trebuie să păstreze datele existente. Proiectează legături care permit o deplasare fără OBD sau o scanare fără județ identificat.

| Tabel | Ce păstrăm |
|---|---|
| `judete` | Identificator, indicativ unic și denumire pentru cele 41 de județe și municipiul București |
| `statistici_judete` | Județ, an, definiția statisticii, accidente, accidente grave, parc auto, sursă, mod real/simulare, versiune, scor calculat și scor manual opțional pentru simulare |
| `deplasari` | Început, sfârșit, surse active, mod de lucru și observații |
| `scanari` | Deplasare, timp, cameră, identificatorul apariției, text OCR brut, rezultat normalizat, corecție manuală, încredere, stare, județ și versiunea statisticii folosite |
| `date_obd` | Deplasare, timp efectiv al citirii, parametru, valoare, unitate, sursă și validitate |
| `istoric_risc` | Moment, deplasare, scanare dacă există, componentă evaluată, scor, motiv, calitatea datelor, versiunile algoritmului, parametrilor și statisticilor |
| `istoric_modificari` | Moment, înregistrare afectată, operație, câmp, motiv, valori vechi și noi pentru datele administrative |
| `setari` | Parametri configurabili, praguri, ponderi, mod de lucru și versiune |

Inițializează județele dintr-o listă verificată. Lasă statisticile necunoscute necompletate. Păstrează datele simulate distincte în toate operațiile. Indexează căutările frecvente după timp, număr, județ, cameră și deplasare. Prevede o copie de siguranță înaintea migrărilor. Testele folosesc o bază temporară.

**Test de acceptare.** Verifică cele 42 de indicative unice, reinițializarea, salvarea unei scanări fără OBD, filtrarea și restaurarea unei copii de test. O schimbare a statisticilor nu rescrie scorurile istorice.

**STOP 07.**

### Etapa 08 — Indicatorii de risc și modul de simulare

Implementează calcule explicabile, independente de interfață, cu intrări și rezultate verificabile. Afișează pe fiecare rezultat sursa, momentul, explicația și starea datelor.

1. **Indicator statistic pe județ.** Permite administrarea valorilor pe ani. Dacă numărătorul și numitorul se referă la aceeași populație și perioadă, o rată descriptivă posibilă este `10000 × accidente / vehicule`. Documentează definiția, unitatea și normalizarea către 0–100. Dacă lipsesc date, numitorul este zero sau populațiile diferă, lasă rezultatul necalculat. Locul accidentului și județul de înmatriculare sunt informații diferite.
2. **Vehiculul din față și cel din spate.** Evaluează separat evenimente vizuale observabile în timp, de exemplu o apropiere rapidă. Începe cu secvențe de test și marchează simulările. Nu afișa distanțe în metri sau viteze relative fără calibrare și validare. Numărul citit și județul nu permit atribuirea unui comportament periculos unei persoane. Nu declanșa alerte din indicativul județului.
3. **Stilul propriu de condus.** Această componentă va utiliza datele propriului vehicul. Până la integrarea OBD folosește doar exemple marcate sau „Date insuficiente”.
4. **Scor general experimental.** Definește explicit intrările, fereastra temporală, ponderile și tratamentul datelor lipsă. Separă scorul de simulare de cel obținut din măsurători. Păstrează statistica județului separat de riscul individual. Orice combinație demonstrativă cu statisticile trebuie indicată ca simulare. Scorul 0–100 nu reprezintă o probabilitate validată de accident.

Pentru demonstrație se pot configura intervalele `0–25` scăzut, `26–50` moderat, `51–75` ridicat și `76–100` foarte ridicat, aplicate scorului întreg afișat. „Date insuficiente” are stare proprie. Păstrează separat valorile calculate și suprascrierile manuale din simulare.

**Test de acceptare.** Verifică limitele de interval, lipsa unei camere, datele expirate, împărțirea la zero și independența scorurilor față/spate. Modificarea unui județ în simulare nu afectează istoricul real și nu transformă singură un vehicul într-un pericol.

**STOP 08.**

### Etapa 09 — Prima pagină HTML și comunicarea în timp real

Construiește o aplicație locală cu Python, FastAPI, HTML, CSS și JavaScript simplu. Folosește HTTP pentru încărcarea stării și WebSocket pentru actualizări. Păstrează dependențele vizuale local, astfel încât pagina să poată funcționa fără internet. Designul final rămâne la alegerea studentului.

Prima pagină trebuie să arate fluxul webcam, ultima citire și încrederea ei, camera, județul, indicatorul statistic separat, riscul față/spate, stilul propriu, scorul general, sursele active și ora ultimei actualizări. Datele simulate au etichetă vizibilă. Nu duplica imaginea webcam-ului ca flux real pentru spate.

Pornește local pe laptop. Separă procesarea de conexiunile browserului. Închiderea paginii nu trebuie să oprească procesarea. La deconectare marchează valorile ca expirate și permite reconectarea. Nu porni un nou cititor al camerei pentru fiecare filă.

**Test de acceptare.** Deschide pagina în două file, observă actualizarea fără reîncărcare, închide una și verifică funcționarea celeilalte. Testează reconectarea și starea „Cameră indisponibilă”.

**STOP 09.** Prezintă pagina studentului înainte de extinderea interfeței.

### Etapa 10 — Administrarea datelor din browser

Adaugă secțiunile Județe, Numere scanate, Deplasări, Istoric risc și Setări. Integrează următoarele operații fără editarea codului Python.

- Selectarea județului și anului, editarea numărului de accidente, accidentelor grave, parcului auto, sursei și observațiilor. Recalculează indicatorul când datele permit. Solicită motivul unei corecții asupra datelor reale.
- Mod real pentru statistici documentate și mod simulare pentru valori de probă și scor manual. Păstrează o separare vizibilă și în datele salvate.
- Căutare după număr și filtre după județ, interval orar, dată, cameră și deplasare. Afișează câte apariții distincte are numărul căutat.
- Corectarea manuală a OCR cu păstrarea citirii originale până la ștergere. Confirmare înainte de ștergere. Aplică politica de ștergere și datelor asociate, fără să păstrezi numărul integral în jurnalele tehnice.
- Istoric al modificărilor, validare pe server, valori nenegative și verificarea că accidentele grave nu depășesc totalul pentru aceeași definiție. Limitează comenzile de editare la utilizatorul autorizat.

**Test de acceptare.** În simulare, deschide Ilfov, modifică numărul de accidente, salvează și reîncarcă pagina. Verifică rezultatul actualizat, versiunea anterioară și lipsa modificărilor în modul real. Corectează o scanare fictivă, caut-o, apoi verifică ștergerea în baza de test.

**STOP 10.**

### Etapa 11 — OBD-II pe laptop, întâi cu date de test

Implementează o sursă de date din CSV, un simulator marcat și un cititor opțional pentru adaptorul USB compatibil cu `python-OBD`. Intrările trebuie să aibă aceeași structură. Nu solicita cumpărarea cablului pentru a verifica această etapă.

Prevede timpul fiecărei citiri, viteza în km/h, turația motorului termic în RPM, poziția pedalei dacă este suportată, sarcina motorului și temperatura lichidului de răcire. Distinge poziția pedalei de deschiderea clapetei. Nu presupune că toate comenzile sunt suportate sau că senzorii au aceeași frecvență.

Calculează accelerația medie în m/s² din două măsurători valide ale vitezei prin `a = (v2 - v1) / (3,6 × Δt)`, cu vitezele în km/h și timpul în secunde. Pentru durate folosește timp monoton la captură sau diferențele din înregistrare la redare. Respinge intervalele nule, negative sau excesive. Tratează separat lipsa răspunsului și valoarea zero.

**Test de acceptare.** O secvență sintetică de la 0 la 36 km/h în 5 s produce 2 m/s². Testează viteza constantă, frânarea, turația zero, lipsa pedalei și deconectarea sursei. Arată valorile și starea conexiunii în pagina HTML.

**STOP 11.**

### Etapa 12 — Clasificarea stilului propriu de condus

Pregătește programul de antrenare pe laptop. Compară un algoritm cu praguri cu o rețea neuronală MLP. Formează ferestre temporale pentru plecări de pe loc, accelerări și frânări. Analizează împreună viteza, turația, poziția pedalei când există, accelerația și variațiile în timp ale turației și pedalei.

Pe Auris Hybrid, 0 RPM poate fi o citire validă în deplasare electrică. O turație mare la viteză mică este un indiciu de verificat. Nu atribui automat intenții șoferului. Include cazuri de staționare cu motorul termic pornit, pornire electrică, date lipsă și accelerație susținută.

Ca ipoteză inițială, încearcă o rețea cu straturi de 32, 16 și 8 neuroni, activare ReLU și ieșire pentru patru clase propuse — calm, normal, agresiv și foarte agresiv. Adaptează numărul intrărilor la caracteristicile efectiv disponibile. Documentează criteriile de etichetare și cum tratezi evenimentele ambigue. Etichetele produse de aceleași praguri nu validează independent modelul.

Separă seturile pe deplasări înainte de extragerea ferestrelor. Învață normalizarea doar pe setul de antrenare. Păstrează modelul, transformările și ordinea intrărilor. Raportează numărul de exemple pe clasă, matricea de confuzie, precizia, rata de identificare și F1 pe clasă. Raportează evenimentele la timp sau distanță pentru compararea deplasărilor.

**Test de acceptare.** Verifică fluxul complet pe date de probă și compară manual câteva secvențe cu rezultatul. În lipsa datelor reale etichetate, marchează modelul drept demonstrativ. Programează validarea reală la etapa 14.

**STOP 12.**

### Etapa 13 — Integrarea pe laptop și rapoartele

Leagă recunoașterea, baza de date, evaluarea riscului și sursele OBD într-o versiune software demonstrabilă fără Raspberry Pi. Adaugă grafice pentru viteză, turație, accelerație și evoluția scorurilor.

Oferă export CSV și Excel pentru datele filtrate și un buton „Generează raport PDF” pentru deplasarea aleasă. Folosește biblioteci simple, de exemplu Matplotlib și ReportLab, cu fonturi care redau diacriticele. Permite opțional generarea raportului la închiderea deplasării.

PDF-ul va cuprinde perioada, durata, proveniența datelor, parametrii disponibili cu unități, valori agregate, grafice, evenimente, scoruri, versiunile modelelor și limitări. Permite o anexă paginată cu toate citirile OBD înregistrate. Oferă compararea a două deplasări și mascarea implicită a numerelor în rapoartele de prezentare.

**Test de acceptare.** Pornește o sesiune demonstrativă, citește o plăcuță fictivă, redă o secvență OBD, verifică pagina, închide deplasarea și generează raportul. Compară totalurile cu baza de date. Verifică și un raport fără date OBD, precum și unul cu mai multe pagini. Niciun export de simulare nu trebuie confundat cu măsurători reale.

**STOP 13.** Acesta este punctul de verificare a versiunii software înaintea achizițiilor. Nu trece automat la hardware.

### Etapa 14 — OBD-II real pe Toyota Auris

Când studentul are adaptorul, verifică pe laptop conexiunea, portul și parametrii suportați. Folosește numai citiri. Nu modifica ECU, nu șterge erori și nu comanda actuatoare. Parametrii suplimentari ai sistemului hibrid se includ doar dacă există documentație și compatibilitate verificate.

Începe cu verificări la staționare și continuă cu înregistrări autorizate, fără operarea laptopului de către șofer în mers. Nu cere manevre periculoase pentru obținerea exemplelor. Măsoară frecvența reală și lipsurile fiecărui parametru înainte de alegerea ferestrelor de analiză.

**Test de acceptare.** Verifică înregistrarea, reconectarea, graficele și raportul pentru o sesiune reală. Dacă există date etichetate suficiente, reantrenează și evaluează separat modelul. În caz contrar, raportează ce date lipsesc, fără a declara clasificatorul validat.

**STOP 14.**

### Etapa 15 — Raspberry Pi 5 și prima cameră dedicată

Transferă prin SSH/SCP sau prin fluxul Git ales de student numai fișierele necesare. Configurează mediul Python pe Raspberry Pi OS 64-bit și verifică dependențele ARM. Folosește Picamera2 pentru camera CSI compatibilă și păstrează modul webcam pentru laptop.

Verifică întâi un mesaj de test etichetat, trimis din Raspberry Pi către browserul laptopului. Continuă cu rezultatele camerei. Păstrează procesarea și SQLite pe placă. Pentru acces din rețeaua locală, protejează administrarea și nu publica serverul pe internet. Opțional, placa va putea crea propria rețea Wi-Fi.

Compară rezultatele modelului optimizat cu cele de pe laptop, folosind aceleași exemple. Măsoară cadrele procesate pe secundă, latența, memoria, temperatura și stabilitatea. Nu promite performanțe înainte de măsurare.

**Test de acceptare.** Camera dedicată furnizează o citire, pagina de pe laptop sau telefon se actualizează, iar închiderea browserului și a sesiunii SSH nu întrerupe aplicația pornită independent. Verifică ce se salvează în lipsa conexiunii.

**STOP 15.**

### Etapa 16 — Două camere și funcționare autonomă

Integrează a doua cameră și verifică identificarea corectă față/spate. Testează comportamentul cu fiecare cameră deconectată. Adaugă pornirea automată printr-un serviciu Linux și oprirea controlată cu închiderea corectă a bazei de date.

Doar dacă studentul a ales și conectat accesoriile, adaugă display-ul și buzzerul. Preia aceleași valori ca în HTML. Semnalează clar zona, riscul și lipsa datelor. Evită alertele repetate pentru același eveniment. Păstrează funcționarea fără aceste accesorii.

**Test de acceptare.** Verifică pornirea fără laptop, salvarea locală, reconectarea browserului, două fluxuri distincte, pierderea unui senzor, funcționarea fără internet și generarea PDF. Măsoară autonomia pe baterie dacă este disponibilă. Rezumă rezultatele reale, limitările și pașii pentru reproducerea demonstrației.

**STOP 16.** Încheie implementarea planificată. Nu începe funcții suplimentare fără cererea studentului.

## 6. Ce trebuie să poată explica studentul la susținere

Pe parcursul etapelor, adaugă explicațiile relevante lângă funcțiile implementate. La final, studentul trebuie să poată urmări traseul unui cadru de la webcam la rezultat și al unei măsurători de viteză de la OBD la raport. Păstrează distincte performanța detectorului, corectitudinea textului citit și evaluarea stilului de condus.

Pentru fiecare experiment, notează configurația, datele folosite, criteriul de evaluare, rezultatul obținut și cazurile de eșec. Explică ce a realizat studentul, ce biblioteci și modele preexistente a utilizat și ce ajustări a testat. Prototipul este destinat evaluării experimentale. Nu emite comenzi asupra mașinii și nu îl prezenta ca sistem de siguranță certificat.

**Instrucțiune finală pentru agent** — dacă ai primit doar cererea de a citi acest document, oprește-te după rezumat. Dacă ai primit permisiunea de a implementa, respectă limita unei singure etape și așteaptă următoarea comandă a studentului.

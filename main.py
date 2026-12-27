"""Afișează imaginea webcam-ului fără să salveze cadrele."""

import argparse
import sys

import cv2


TITLU = "Webcam - Q pentru oprire"


def citeste_index_camera():
    """Citește din linia de comandă numărul camerei alese."""
    parser = argparse.ArgumentParser(description="Afișează imaginea de la webcam.")
    parser.add_argument("--camera", default="0", help="Indexul camerei (implicit 0).")
    argumente = parser.parse_args()

    # Numerotarea camerelor începe de la zero.
    if not argumente.camera.isdecimal():
        parser.error("Indexul camerei trebuie să fie un număr întreg, cel puțin 0.")
    return int(argumente.camera)


def afiseaza_webcam(index_camera):
    """Afișează fluxul video și întoarce 0 la oprire normală sau 1 la eroare."""
    camera = cv2.VideoCapture()
    try:
        if not camera.open(index_camera):
            print(f"Nu pot deschide camera cu indexul {index_camera}.")
            print("Verifică indexul, permisiunile și dacă altă aplicație folosește camera.")
            return 1

        print("Selectează fereastra video și apasă Q pentru oprire.")
        while True:
            # Un cadru este o singură imagine din fluxul video.
            succes, cadru = camera.read()
            if not succes or cadru is None:
                print("Nu am putut citi imaginea. Verifică dacă webcam-ul este conectat.")
                return 1

            cv2.imshow(TITLU, cadru)
            # Cerem o pauză de 1 ms pentru actualizarea ferestrei și citirea tastaturii.
            tasta = cv2.waitKey(1)
            # ord() ne dă codul numeric al literei, pentru comparația cu tasta apăsată.
            if tasta in (ord("q"), ord("Q")):
                return 0
            # Verificăm și dacă utilizatorul a închis fereastra din butonul X.
            if cv2.getWindowProperty(TITLU, cv2.WND_PROP_VISIBLE) < 1:
                return 0

    except cv2.error as eroare:
        print(f"OpenCV nu a putut folosi camera {index_camera}. Verifică indexul și conexiunea.")
        print(eroare)
        return 1
    finally:
        # Eliberăm camera și la eroare, pentru a putea porni din nou aplicația.
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Păstrăm diacriticele și când Windows redirecționează mesajele în afara consolei.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    index = citeste_index_camera()
    raise SystemExit(afiseaza_webcam(index))

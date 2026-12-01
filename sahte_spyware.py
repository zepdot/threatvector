"""SAHTE SPYWARE - ZARARSIZ SIMULASYON (ThreatVector test araci)

Gercek casus yazilim DEGILDIR. Veri toplamaz: tus kaydi, ekran goruntusu, dosya okuma
YOKTUR. Sadece bir spyware'in DAVRANIS izini taklit eder:
  - Dusuk CPU, uzun sure calisan, sessiz bir surec
  - Duzenli aralikla kucuk 'beacon' paketi (SADECE 127.0.0.1, port 443 ya da 4444)
  - Kendi sayacini kucuk bir log dosyasina yazar (sadece kendi zaman damgasi)
  - Komut satirinda 'hidden' ve 'enc' kelimeleri

Guvenlik: dis aga cikmaz, kullanici dosyalarina dokunmaz, --seconds sonra kapanir.

Kullanim:
  python sahte_spyware.py --hidden --enc
  python sahte_spyware.py --hidden --enc --port 4444   (443 doluysa)
"""
import argparse
import os
import socket
import tempfile
import threading
import time


def sahte_sunucu(port, dur):
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", port))
    srv.listen(5)
    srv.settimeout(0.5)
    acik = []
    while not dur.is_set():
        try:
            c, _ = srv.accept()
            acik.append(c)
        except socket.timeout:
            pass
        except OSError:
            break
    for c in acik:
        c.close()
    srv.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hidden", action="store_true", help="sadece komut satiri kelimesi")
    ap.add_argument("--enc", action="store_true", help="sadece komut satiri kelimesi")
    ap.add_argument("--port", type=int, default=443)
    ap.add_argument("--seconds", type=int, default=120)
    a = ap.parse_args()

    dur = threading.Event()
    try:
        threading.Thread(target=sahte_sunucu, args=(a.port, dur), daemon=True).start()
        time.sleep(0.5)
        c = socket.create_connection(("127.0.0.1", a.port), timeout=5)
    except OSError as e:
        raise SystemExit(f"Port {a.port} kullanilamadi ({e}). --port 4444 deneyin.")

    log = os.path.join(tempfile.gettempdir(), "sahte_spyware.log")
    print(f"SAHTE SPYWARE basladi (zararsiz simulasyon): port {a.port}, {a.seconds} sn. "
          f"Durdurmak icin Ctrl+C.")
    bitis = time.time() + a.seconds
    sayac = 0
    try:
        while time.time() < bitis:
            sayac += 1
            try:
                c.sendall(b"ping\n")
            except OSError:
                break
            with open(log, "a", encoding="utf-8") as f:   # sadece kendi sayaci
                f.write(f"{time.strftime('%H:%M:%S')} beacon {sayac}\n")
            time.sleep(5)
    except KeyboardInterrupt:
        pass
    dur.set()
    c.close()
    print("SAHTE SPYWARE durdu.")

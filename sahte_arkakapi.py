"""SAHTE ARKA KAPI (BACKDOOR / RAT) - ZARARSIZ SIMULASYON (ThreatVector test araci)

Gercek arka kapi DEGILDIR: komut calistirmaz, shell acmaz, dosya okumaz. Sadece davranis izini
taklit eder: gizli calisan, bir portu DINLEYEN (127.0.0.1:4444) ve "operatore" duzenli kucuk
paketler gonderen bir surec.

GUVENLIK: sadece 127.0.0.1, --seconds sonra kapanir.
Kullanim:  python sahte_arkakapi.py --hidden --listen 4444"""
import argparse
import socket
import threading
import time


def dinle(port, dur):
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
    ap.add_argument("--listen", type=int, default=4444)
    ap.add_argument("--seconds", type=int, default=120)
    a = ap.parse_args()

    dur = threading.Event()
    threading.Thread(target=dinle, args=(a.listen, dur), daemon=True).start()
    time.sleep(0.5)
    try:
        c = socket.create_connection(("127.0.0.1", a.listen), timeout=5)
    except OSError as e:
        raise SystemExit(f"Port {a.listen} kullanilamadi ({e}).")
    print(f"SAHTE ARKA KAPI basladi (zararsiz simulasyon): dinliyor 127.0.0.1:{a.listen}, "
          f"{a.seconds} sn sonra kapanir.")
    bitis = time.time() + a.seconds
    try:
        while time.time() < bitis:
            try:
                c.sendall(b"hb\n")
            except OSError:
                break
            time.sleep(3)
    except KeyboardInterrupt:
        pass
    dur.set()
    c.close()
    print("SAHTE ARKA KAPI durdu.")

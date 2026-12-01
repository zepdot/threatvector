"""SAHTE BOTNET ISTEMCISI - ZARARSIZ SIMULASYON (ThreatVector test araci)

Gercek botnet DEGILDIR: saldiri yapmaz, dis aga cikmaz. Sadece davranis izini taklit eder:
cok sayida eszamanli baglanti (30) acik tutan ve duzenli "yoklama" gonderen bir surec.
Baglantilarin hepsi 127.0.0.1 uzerindeki kendi sahte sunucusunadir.

GUVENLIK: sadece 127.0.0.1, --seconds sonra kapanir.
Kullanim:  python sahte_botnet.py --bots 30 --port 80   (80 doluysa --port 4444)"""
import argparse
import socket
import threading
import time


def sunucu(port, dur):
    srv = socket.socket()
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", port))
    srv.listen(100)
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
    ap.add_argument("--bots", type=int, default=30)
    ap.add_argument("--port", type=int, default=80)
    ap.add_argument("--seconds", type=int, default=120)
    a = ap.parse_args()

    dur = threading.Event()
    threading.Thread(target=sunucu, args=(a.port, dur), daemon=True).start()
    time.sleep(0.5)
    try:
        baglar = [socket.create_connection(("127.0.0.1", a.port), timeout=5) for _ in range(a.bots)]
    except OSError as e:
        raise SystemExit(f"Port {a.port} kullanilamadi ({e}). --port 4444 deneyin.")
    print(f"SAHTE BOTNET basladi (zararsiz simulasyon): {a.bots} baglanti, 127.0.0.1:{a.port}, "
          f"{a.seconds} sn sonra kapanir.")
    bitis = time.time() + a.seconds
    try:
        while time.time() < bitis:
            for c in baglar:
                try:
                    c.sendall(b"poll\n")
                except OSError:
                    pass
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    dur.set()
    for c in baglar:
        c.close()
    print("SAHTE BOTNET durdu.")

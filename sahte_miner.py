"""SAHTE CRYPTOMINER - ZARARSIZ SIMULASYON (ThreatVector test araci)

Gercek madencilik YAPMAZ. Sadece bir miner'in davranisini taklit eder:
  - Tum cekirdekleri yoran bir hash dongusu (tek surecte cok thread)
  - Sureklli acik, kucuk paketler gonderen bir "pool" baglantisi (SADECE 127.0.0.1)
  - Komut satirinda 'stratum' ve 'pool' kelimeleri

Guvenlik: sadece kendi bilgisayarina (127.0.0.1) baglanir, dis aga cikmaz,
dosyalara dokunmaz, --seconds sonra kendiliginden kapanir. Ctrl+C ile durdurulur.

Kullanim:
  python sahte_miner.py --algo stratum --pool 127.0.0.1:3333
  python sahte_miner.py --algo stratum --pool 127.0.0.1:3333 --duty 0.4   (hafif yuk)
"""
import argparse
import hashlib
import os
import socket
import threading
import time


def sahte_pool(port, dur):
    """Yerel sahte pool sunucusu: baglantilari kabul eder, hicbir sey yapmaz."""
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


def paket_gonder(port, dur):
    """Pool'a duzenli aralikla kucuk 'share' paketi gonderir (127.0.0.1)."""
    c = socket.create_connection(("127.0.0.1", port), timeout=5)
    while not dur.is_set():
        try:
            c.sendall(b"share\n")
        except OSError:
            break
        dur.wait(2)
    c.close()


def isci(dur, duty):
    """hashlib buyuk veride GIL'i birakir, bu yuzden thread'ler gercekten paralel calisir."""
    tampon = os.urandom(4 * 1024 * 1024)
    while not dur.is_set():
        bas = time.perf_counter()
        while time.perf_counter() - bas < 0.1 * duty and not dur.is_set():
            hashlib.sha256(tampon).digest()
        kalan = 0.1 - (time.perf_counter() - bas)
        if kalan > 0:
            time.sleep(kalan)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--algo", default="stratum")
    ap.add_argument("--pool", default="127.0.0.1:3333",
                    help="sadece PORT kullanilir, baglanti her zaman 127.0.0.1'e yapilir")
    ap.add_argument("--threads", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--duty", type=float, default=1.0, help="0-1, CPU doluluk orani")
    ap.add_argument("--seconds", type=int, default=120, help="bu sureden sonra kapanir")
    a = ap.parse_args()
    port = int(a.pool.rsplit(":", 1)[-1])
    duty = max(0.05, min(a.duty, 1.0))

    dur = threading.Event()
    threading.Thread(target=sahte_pool, args=(port, dur), daemon=True).start()
    time.sleep(0.5)
    threading.Thread(target=paket_gonder, args=(port, dur), daemon=True).start()
    for _ in range(max(1, a.threads)):
        threading.Thread(target=isci, args=(dur, duty), daemon=True).start()

    print(f"SAHTE MINER basladi (zararsiz simulasyon): {a.threads} thread, duty={duty}, "
          f"{a.seconds} sn sonra kapanir. Durdurmak icin Ctrl+C.")
    try:
        dur.wait(a.seconds)
    except KeyboardInterrupt:
        pass
    dur.set()
    print("SAHTE MINER durdu.")

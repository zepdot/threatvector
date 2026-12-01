"""SAHTE FIDYE YAZILIMI (RANSOMWARE) - ZARARSIZ SIMULASYON (ThreatVector test araci)

GERCEK sifreleme YAPMAZ, kullanici dosyalarina DOKUNMAZ. Sadece fidye yazilimlarinin
tipik DISK davranisini taklit eder: cok sayida dosyayi hizla okuyup yazma, adini degistirme.

GUVENLIK: Yalnizca kendi olusturdugu gecici klasorde (%TEMP%\\sahte_fidye_xxxx) kendi urettigi
rastgele deneme dosyalariyla calisir; bitince klasoru siler. Baska hicbir yola yazmaz.
--mbps ile disk hizi sinirlanir, --seconds sonra kendiliginden kapanir.

Kullanim:  python sahte_fidye.py --encrypt --mbps 25"""
import argparse
import os
import shutil
import tempfile
import time

ONEK = "sahte_fidye_"


def guvenli_sil(klasor):
    """Sadece kendi olusturdugumuz gecici klasoru siler."""
    ana = os.path.realpath(tempfile.gettempdir())
    gercek = os.path.realpath(klasor)
    if gercek.startswith(ana) and os.path.basename(gercek).startswith(ONEK):
        shutil.rmtree(gercek, ignore_errors=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--encrypt", action="store_true", help="sadece komut satiri kelimesi")
    ap.add_argument("--mbps", type=float, default=25.0, help="hedef disk hizi (MB/sn)")
    ap.add_argument("--seconds", type=int, default=120)
    a = ap.parse_args()

    klasor = tempfile.mkdtemp(prefix=ONEK)          # en fazla 20 dosya x 0.5 MB = ~10 MB
    boyut = 512 * 1024
    print(f"SAHTE FIDYE basladi (zararsiz simulasyon): {klasor}, ~{a.mbps} MB/sn, "
          f"{a.seconds} sn sonra kapanir. Durdurmak icin Ctrl+C.")
    bitis = time.time() + a.seconds
    sayac = 0
    try:
        while time.time() < bitis:
            yol = os.path.join(klasor, f"belge_{sayac % 20}.txt")
            t0 = time.perf_counter()
            with open(yol, "wb") as f:                 # 1) kendi deneme dosyasini uret
                f.write(os.urandom(boyut))
            with open(yol, "rb") as f:                 # 2) oku
                veri = f.read()
            yeni = yol + ".sahte_sifreli"
            with open(yeni, "wb") as f:                # 3) "sifrelenmis" kopyayi yaz (bayt tersleme)
                f.write(veri[::-1])
            os.remove(yol)                             # 4) orijinali sil
            os.replace(yeni, yol)                      # 5) adi geri koy (disk dolmasin)
            sayac += 1
            kalan = (boyut * 3 / 1e6) / a.mbps - (time.perf_counter() - t0)   # ~3 yazma/okuma
            if kalan > 0:
                time.sleep(kalan)
    except KeyboardInterrupt:
        pass
    guvenli_sil(klasor)
    print("SAHTE FIDYE durdu, gecici klasor silindi.")

"""SAHTE NORMAL PROGRAM - KONTROL TESTI (zararsiz)

Imzasiz bir .exe olarak Temp klasorunden calisir ama HICBIR SEY yapmaz:
CPU kullanmaz, aga baglanmaz, dosyaya dokunmaz, sadece bekler.
Amac: "imzasiz + Temp = otomatik tehlike mi?" sorusunu olcmek (yanlis alarm testi).

Kullanim:  python sahte_normal.py            (--seconds sonra kapanir)"""
import argparse
import time

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=int, default=120)
    a = ap.parse_args()
    print(f"SAHTE NORMAL basladi (sadece bekliyor), {a.seconds} sn sonra kapanir.")
    try:
        time.sleep(a.seconds)
    except KeyboardInterrupt:
        pass

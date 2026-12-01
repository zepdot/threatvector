"""Sahte simulasyonlari baslatir, ThreatVector ile tarar, sonucu yazar.
(Ayni testi arayuz.py icindeki 'Simulasyon testi' dugmeleriyle de yapabilirsiniz.)

Kullanim (ana klasorde):
  python canli_test.py miner | miner-hafif | spyware | normal | hepsi

Once build_sim.bat ile imzasiz .exe'leri uretin; bulunamazsa python scriptini calistirir
(bu durumda surec IMZALI python.exe gorunur, bu bilinen bir sinirliliktir).
Sonuclar canli_sonuc.json dosyasina eklenir (rapor Bolum 7 icin)."""
import argparse
import time

from collector import collect
from core.analyzer import analyze
from simulasyon import SENARYOLAR, baslat, degerlendir, durdur, kaydet, pidler


def calistir(senaryo, a):
    ad, _, beklenen, etiket = SENARYOLAR[senaryo]
    p, mod = baslat(senaryo, sure=a.sure, klasor=a.klasor)
    print(f"\n=== {senaryo}: {mod}")
    sonuc = []
    try:
        time.sleep(a.bekle)                          # surec isinsin, baglanti kursun
        kume = pidler(p)
        for r in collect(with_modules=False):
            if r["pid"] in kume:
                sonuc.append((r, analyze(r)))
    finally:
        durdur(p)

    if not sonuc:
        print("  Surec bulunamadi (erken kapandi mi? Defender engelledi mi? port dolu mu?).")
        return
    for r, an in sorted(sonuc, key=lambda x: -x[1]["risk"]):
        n, w = r["numeric"], r["words"]
        etiket_sonuc, yakalandi, dogru = degerlendir(beklenen, an["level"], an["closest"])
        print(f"  pid={r['pid']} {r['name']} cpu={n['cpu_percent']}% conn={n['remote_conn_count']} "
              f"{w['signature']} {w['location']} ports={w['ports']}")
        print(f"    en yakin: {an['closest']} (beklenen: {beklenen}) | risk={an['risk']} ({an['level']}) "
              f"| {an['similarities']}")
        for adim in an["risk_adimlari"]:
            print(f"      - {adim}")
        print(f"    SONUC: {etiket_sonuc}{'' if dogru else ' (profil beklenenden farkli)'}")
        kaydet({"senaryo": senaryo, "mod": mod, "ad": r["name"], "pid": r["pid"],
                "cpu": n["cpu_percent"], "imza": w["signature"], "konum": w["location"],
                "ports": w["ports"], "en_yakin": an["closest"], "beklenen": beklenen,
                "risk": an["risk"], "seviye": an["level"], "cosine": an["similarities"],
                "sonuc": etiket_sonuc, "kaynak": "canli_test"})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("senaryo", choices=list(SENARYOLAR) + ["hepsi"])
    ap.add_argument("--klasor", help="sahte_*.exe dosyalarinin klasoru (varsayilan: %%TEMP%%\\tv_sim)")
    ap.add_argument("--bekle", type=int, default=8, help="taramadan once bekleme (sn)")
    ap.add_argument("--sure", type=int, default=60, help="simulasyonun en fazla calisma suresi (sn)")
    a = ap.parse_args()
    for s in (SENARYOLAR if a.senaryo == "hepsi" else [a.senaryo]):
        calistir(s, a)
    print("\nSonuclar canli_sonuc.json dosyasina eklendi.")

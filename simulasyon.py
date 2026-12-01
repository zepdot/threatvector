"""Sahte simulasyonlari baslatma / durdurma / degerlendirme yardimcilari.
canli_test.py (komut satiri) ve arayuz.py (dugmeler) ayni kodu kullanir."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

import psutil

KLASOR = os.path.dirname(os.path.abspath(__file__))
SONUC_DOSYASI = os.path.join(KLASOR, "canli_sonuc.json")

# anahtar: (dosya, argumanlar, beklenen profil, ekranda gorunen ad)
SENARYOLAR = {
    "miner":       ("sahte_miner", ["--algo", "stratum", "--pool", "127.0.0.1:3333"],
                    "cryptominer", "Sahte miner"),
    "miner-hafif": ("sahte_miner", ["--algo", "stratum", "--pool", "127.0.0.1:3333", "--duty", "0.4"],
                    "cryptominer", "Hafif miner (%40)"),
    "spyware":     ("sahte_spyware", ["--hidden", "--enc"], "spyware", "Sahte spyware"),
    "fidye":       ("sahte_fidye", ["--encrypt", "--mbps", "25"], "ransomware", "Sahte fidye yazılımı"),
    "arkakapi":    ("sahte_arkakapi", ["--hidden", "--listen", "4444"], "spyware", "Sahte arka kapı"),
    "botnet":      ("sahte_botnet", ["--bots", "30", "--port", "80"], "spyware", "Sahte botnet"),
    "normal":      ("sahte_normal", [], "normal", "Sahte normal (kontrol)"),
}


def exe_bul(ad, klasor=None):
    """Imzasiz sahte .exe'yi arar: verilen klasor, %TEMP%/tv_sim, proje klasoru."""
    for k in (klasor, os.path.join(tempfile.gettempdir(), "tv_sim"), KLASOR):
        if k:
            yol = os.path.join(k, ad + ".exe")
            if os.path.isfile(yol):
                return yol
    return None


def baslat(senaryo, sure=120, klasor=None):
    """Sahte sureci baslatir. Donus: (Popen, mod aciklamasi)."""
    ad, arglar, _, _ = SENARYOLAR[senaryo]
    exe = exe_bul(ad, klasor)
    if exe:
        komut, mod = [exe] + arglar + ["--seconds", str(sure)], f"EXE ({exe})"
    else:
        komut = [sys.executable, os.path.join(KLASOR, ad + ".py")] + arglar + ["--seconds", str(sure)]
        mod = "PYTHON scripti (imzali python.exe gorunur, exe icin build_sim.bat)"
    bayrak = 0x08000000 if os.name == "nt" else 0          # CREATE_NO_WINDOW: konsol penceresi acilmasin
    p = subprocess.Popen(komut, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         cwd=KLASOR, creationflags=bayrak)
    return p, mod


def pidler(proc):
    """Surec ve cocuklari (PyInstaller --onefile iki surec acar)."""
    kume = {proc.pid}
    try:
        kume |= {c.pid for c in psutil.Process(proc.pid).children(recursive=True)}
    except psutil.Error:
        pass
    return kume


def durdur(proc):
    try:
        for c in psutil.Process(proc.pid).children(recursive=True):
            c.kill()
        proc.kill()
    except psutil.Error:
        pass
    temizle_fidye()


def temizle_fidye():
    """Zorla kapatilan sahte fidye surecinin geride biraktigi gecici klasorleri siler."""
    ana = tempfile.gettempdir()
    try:
        for ad in os.listdir(ana):
            if ad.startswith("sahte_fidye_"):
                shutil.rmtree(os.path.join(ana, ad), ignore_errors=True)
    except OSError:
        pass


def degerlendir(beklenen, seviye, en_yakin):
    """Donus: (etiket, yakalandi_mi, dogru_profil_mu)."""
    yuksek = seviye in ("orta", "yüksek")
    if beklenen == "normal":                      # kontrol: yuksek risk = YANLIS ALARM
        return ("YANLIŞ ALARM" if yuksek else "DOĞRU (düşük risk)"), yuksek, en_yakin in ("normal", "belirsiz")
    return ("YAKALANDI" if yuksek else "KAÇTI"), yuksek, en_yakin == beklenen


def kaydet(kayit):
    eski = []
    if os.path.isfile(SONUC_DOSYASI):
        with open(SONUC_DOSYASI, encoding="utf-8") as f:
            eski = json.load(f)
    with open(SONUC_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(eski + [kayit], f, ensure_ascii=False, indent=2)

# ThreatVector: test ve kullanım rehberi

Paket tüm projeyi içerir: `collector.py` (veri toplama), `core/` (vektör, cosine, risk, 4 profil), `arayuz.py` (masaüstü arayüz) ve zararsız simülasyonlar.

## 1. Kurulum (Windows, PowerShell, proje klasöründe)
```
pip install -r requirements.txt
python -m pytest -q          # 14 test geçmeli
.\build_sim.bat              # imzasız sahte .exe'leri üretir (ilk seferde birkaç dakika)
python arayuz.py
```

## 2. Arayüzden test (en kolay yol)
Üstteki **Simülasyon testi** satırında:
- Listeden bir senaryo seç, **Başlat**'a bas. 8 sn sonra arayüz kendi tarar, satırı seçer ve büyük bir kutuda `YAKALANDI / KAÇTI / YANLIŞ ALARM` yazar.
- **Tümünü test et** 7 senaryoyu sırayla çalıştırır ve sonda **Yakalama karnesi** tablosunu gösterir (yaklaşık 2-3 dakika). Sunum için ekran görüntüsü al.
- **Durdur** hepsini kapatır; pencere kapanınca da kapanırlar. Her sonuç `canli_sonuc.json` dosyasına eklenir.

Komut satırı alternatifi: `python canli_test.py hepsi` (veya miner, miner-hafif, spyware, fidye, arkakapi, botnet, normal).

## 3. Senaryolar (hepsi zararsız davranış simülasyonu)
| Senaryo | Taklit ettiği davranış | Beklenen profil |
|---|---|---|
| Miner / Hafif miner | tüm çekirdekleri yoran hash döngüsü, `stratum`/`pool`, port 3333 | cryptominer |
| Spyware | düşük CPU, `hidden`/`enc`, port 443'e düzenli paket | spyware |
| Fidye yazılımı | kendi geçici klasöründe yoğun disk okuma/yazma (en fazla ~10 MB), `encrypt` | ransomware |
| Arka kapı | port 4444 dinleme, gizli, düzenli paket | spyware |
| Botnet | 30 eşzamanlı bağlantı, port 80 | spyware (profili yok, zorlu test) |
| Normal (kontrol) | imzasız, Temp'te, hiçbir şey yapmayan program | düşük (yüksek çıkarsa YANLIŞ ALARM) |

**Güvenlik:** Hepsi yalnızca 127.0.0.1'e bağlanır, gerçek saldırı/şifreleme/veri toplama yoktur, `--seconds` (120 sn) sonra kendi kapanır. Fidye simülasyonu yalnızca kendi oluşturduğu `%TEMP%\sahte_fidye_...` klasöründe çalışır ve kapanınca siler. Gerçek bir adrese bağlanacak veya başka klasöre yazacak şekilde değiştirmeyin.

## 4. Önemli notlar
- **İmzasız .exe şart:** Script `python.exe` ile çalışırsa süreç imzalı görünür ve risk skoru ×0.4 indirim alır. Arayüz bunu durum çubuğunda yazar.
- Defender, PyInstaller `.exe`'lerini ya da fidye simülasyonunun yoğun dosya yazmasını engelleyebilir. Yalnızca `%TEMP%\tv_sim` klasörüne izin verin.
- `.exe` iki satır görünür (PyInstaller başlatıcı + asıl süreç). Sonuç satırı en yüksek riskli olanıdır.
- Port doluysa (443, 80): ilgili script'i `--port 4444` ile çalıştırın.

## 5. Raporlanacaklar
`canli_sonuc.json` ve karne ekran görüntüsü. Ayrıca aynı testleri python scripti olarak da çalıştırıp (imzalı `python.exe`) kaçışı belgeleyin: bu raporun sınırlılıklar bölümünü kanıtlar.

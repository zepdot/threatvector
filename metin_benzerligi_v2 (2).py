import math
from collections import Counter

def metin_temizle(metin):
    """Metni küçük harfe çevirir ve boşlukları temizler."""
    return metin.lower().strip()

def kelime_frekansi(metin):
    """Cümledeki her kelimenin kaç kez geçtiğini sayar."""
    kelimeler = metin.split()
    return Counter(kelimeler)

def vektorlestir(cumle, vocabulary):
    """
    Bag-of-Words yöntemiyle cümleyi vektöre dönüştürür.
    Her kelime için frekans değeri kullanılır.
    """
    frekans = kelime_frekansi(cumle)
    return [frekans.get(kelime, 0) for kelime in vocabulary]

def ic_carpim(vektor1, vektor2):
    """İki vektörün iç çarpımını hesaplar."""
    return sum(a * b for a, b in zip(vektor1, vektor2))

def norm(vektor):
    """Vektörün büyüklüğünü (normunu) hesaplar."""
    return math.sqrt(sum(x ** 2 for x in vektor))

def cosine_similarity(vektor1, vektor2):
    """
    İki vektör arasındaki cosine similarity değerini hesaplar.
    Sonuç: -1 (ortak yok), 0 (dik), 1 (aynı yön)
    """
    ic_carp = ic_carpim(vektor1, vektor2)
    norm1 = norm(vektor1)
    norm2 = norm(vektor2)

    if ic_carp == 0:
        return -1.0  # Ortak kelime yok
    if norm1 == 0 or norm2 == 0:
        return 0.0   # Boş cümle var
    
    return ic_carp / (norm1 * norm2)

def benzerlik_yorumla(skor):
    """Benzerlik skorunu yorumlar."""
    if skor == -1:
        return "❌ Ortak kelime yok"
    elif skor == 0:
        return "⚠️ Bir cümle boş olabilir"
    elif skor < 0.3:
        return "🔴 Çok farklı cümleler"
    elif skor < 0.5:
        return "🟠 Az benzer"
    elif skor < 0.7:
        return "🟡 Orta derecede benzer"
    elif skor < 0.9:
        return "🟢 Oldukça benzer"
    else:
        return "✅ Çok benzer / Neredeyse aynı"

def ornek_cumlelerle_analiz():
    """Hazır örnek cümle çiftleriyle analiz yapar."""
    print("\n" + "="*70)
    print("📚 ÖRNEK CÜMLE ÇİFTLERİ İLE ANALİZ")
    print("="*70)
    
    # ANLAMCA YAKIN CÜMLE ÇİFTLERİ
    yakin_ciftler = [
        ("kedi süt içiyor", "kedi süt içti"),
        ("hava bugün çok güzel", "bugün hava gerçekten güzel")
    ]
    
    # ANLAMCA UZAK CÜMLE ÇİFTLERİ
    uzak_ciftler = [
        ("kedi süt içiyor", "araba hızlı gidiyor"),
        ("matematik çok zor", "deniz bugün sakin")
    ]
    
    print("\n🟢 ANLAMCA YAKIN CÜMLE ÇİFTLERİ:")
    print("-" * 70)
    
    for i, (cumle1, cumle2) in enumerate(yakin_ciftler, 1):
        print(f"\n📌 Yakın Çift {i}:")
        print(f"   Cümle 1: '{cumle1}'")
        print(f"   Cümle 2: '{cumle2}'")
        
        # Temizle
        temiz1 = metin_temizle(cumle1)
        temiz2 = metin_temizle(cumle2)
        
        # Vocabulary oluştur
        tum_kelimeler = set(temiz1.split() + temiz2.split())
        vocabulary = sorted(tum_kelimeler)
        
        # Vektörleştir (Bag-of-Words)
        vektor1 = vektorlestir(temiz1, vocabulary)
        vektor2 = vektorlestir(temiz2, vocabulary)
        
        print(f"\n   📊 Bag-of-Words Analizi:")
        print(f"   Vocabulary: {vocabulary}")
        print(f"   Vektör 1: {vektor1}")
        print(f"   Vektör 2: {vektor2}")
        
        # Kelime frekanslarını göster
        frek1 = kelime_frekansi(temiz1)
        frek2 = kelime_frekansi(temiz2)
        print(f"\n   📝 Kelime Frekansları:")
        print(f"   Cümle 1: {dict(frek1)}")
        print(f"   Cümle 2: {dict(frek2)}")
        
        # Benzerlik hesapla
        sim = cosine_similarity(vektor1, vektor2)
        print(f"\n   🎯 Cosine Similarity: {sim:.4f}")
        print(f"   {benzerlik_yorumla(sim)}")
        print(f"   Yüzde: %{sim*100:.2f} benzer")
    
    print("\n\n🔴 ANLAMCA UZAK CÜMLE ÇİFTLERİ:")
    print("-" * 70)
    
    for i, (cumle1, cumle2) in enumerate(uzak_ciftler, 1):
        print(f"\n📌 Uzak Çift {i}:")
        print(f"   Cümle 1: '{cumle1}'")
        print(f"   Cümle 2: '{cumle2}'")
        
        # Temizle
        temiz1 = metin_temizle(cumle1)
        temiz2 = metin_temizle(cumle2)
        
        # Vocabulary oluştur
        tum_kelimeler = set(temiz1.split() + temiz2.split())
        vocabulary = sorted(tum_kelimeler)
        
        # Vektörleştir (Bag-of-Words)
        vektor1 = vektorlestir(temiz1, vocabulary)
        vektor2 = vektorlestir(temiz2, vocabulary)
        
        print(f"\n   📊 Bag-of-Words Analizi:")
        print(f"   Vocabulary: {vocabulary}")
        print(f"   Vektör 1: {vektor1}")
        print(f"   Vektör 2: {vektor2}")
        
        # Kelime frekanslarını göster
        frek1 = kelime_frekansi(temiz1)
        frek2 = kelime_frekansi(temiz2)
        print(f"\n   📝 Kelime Frekansları:")
        print(f"   Cümle 1: {dict(frek1)}")
        print(f"   Cümle 2: {dict(frek2)}")
        
        # Benzerlik hesapla
        sim = cosine_similarity(vektor1, vektor2)
        print(f"\n   🎯 Cosine Similarity: {sim:.4f}")
        print(f"   {benzerlik_yorumla(sim)}")
        if sim > 0:
            print(f"   Yüzde: %{sim*100:.2f} benzer")

def kullanici_cumlelerle_analiz():
    """Kullanıcıdan cümle alarak analiz yapar (orijinal fonksiyon)."""
    print("\n" + "="*70)
    print("✨ KULLANICI GİRİŞİ İLE CÜMLE BENZERLİĞİ HESAPLAMA")
    print("="*70)
    
    cumle_sayisi = int(input("\nKaç cümle girmek istiyorsun? 👉 "))
    cumleler = []
    
    for i in range(cumle_sayisi):
        cumle = input(f"{i+1}. cümleyi gir: ")
        cumleler.append(cumle)
    
    # Cümleleri temizle
    temiz_cumleler = [metin_temizle(c) for c in cumleler]
    
    # Vocabulary çıkar
    tum_kelimeler = set()
    for cumle in temiz_cumleler:
        tum_kelimeler.update(cumle.split())
    
    vocabulary = sorted(tum_kelimeler)
    
    print("\n=== VOCABULARY (Kelime Hazinesi) ===")
    print(f"Toplam benzersiz kelime sayısı: {len(vocabulary)}")
    print(f"Kelimeler: {vocabulary}\n")
    
    # Vektörleştir
    vektorler = [vektorlestir(cumle, vocabulary) for cumle in temiz_cumleler]
    
    print("=== BAG-OF-WORDS VEKTÖRLER ===")
    for i, (cumle, vektor) in enumerate(zip(cumleler, vektorler)):
        print(f"Cümle {i+1}: '{cumle}'")
        print(f"Vektör: {vektor}")
        print(f"Norm: {norm(vektor):.4f}")
        print(f"Kelime Frekansı: {dict(kelime_frekansi(temiz_cumleler[i]))}\n")
    
    # Tüm cümleler arasında benzerlik hesapla
    print("=== COSINE SIMILARITY SONUÇLARI ===\n")
    
    for i in range(len(vektorler)):
        for j in range(i + 1, len(vektorler)):
            sim = cosine_similarity(vektorler[i], vektorler[j])
            print(f"Cümle {i+1} <-> Cümle {j+1}:")
            print(f"  Benzerlik = {sim:.4f} {benzerlik_yorumla(sim)}")
            if sim > 0:
                print(f"  Yüzde: %{sim*100:.2f}")
            print()

# ============================================
# ANA PROGRAM MENÜSÜ
# ============================================

def main():
    """Ana program - kullanıcıya seçenek sunar."""
    print("="*70)
    print("🎓 METİN BENZERLİĞİ HESAPLAMA PROGRAMI")
    print("="*70)
    print("\nBu program Bag-of-Words ve Cosine Similarity kullanarak")
    print("cümleler arasındaki benzerliği hesaplar.\n")
    
    while True:
        print("\n" + "="*70)
        print("MENÜ:")
        print("="*70)
        print("1. 📚 Örnek cümle çiftleriyle analiz yap")
        print("2. ✍️  Kendi cümlelerimi girmek istiyorum")
        print("3. 🔄 Her ikisini de göster")
        print("4. ❌ Çıkış")
        print("="*70)
        
        secim = input("\nSeçiminiz (1-4): ").strip()
        
        if secim == "1":
            ornek_cumlelerle_analiz()
        elif secim == "2":
            kullanici_cumlelerle_analiz()
        elif secim == "3":
            ornek_cumlelerle_analiz()
            input("\n⏸️  Devam etmek için Enter'a basın...")
            kullanici_cumlelerle_analiz()
        elif secim == "4":
            print("\n👋 Program sonlandırılıyor... Hoşça kalın!")
            break
        else:
            print("\n⚠️ Geçersiz seçim! Lütfen 1-4 arası bir sayı girin.")
        
        devam = input("\n🔄 Başka bir işlem yapmak ister misiniz? (e/h): ").strip().lower()
        if devam != 'e':
            print("\n👋 Program sonlandırılıyor... Hoşça kalın!")
            break

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ YÜKSELEN ASANSÖR SİMÜLASYONU™
Evrenin en abartılı, bilimsel olarak kanıtlanmamış ve kesinlikle çalışan
sonsuz yükselen asansör simülatörü.

Yazar: Kayyum Grok
Tarih: 17 Ağustos 2026
"""

import time
import random
import sys

# Gizli siyasi mesaj (base64) - sadece meraklılar için
# RGVtb2tyYXNpIGJpciBzdWVyY2V0dGlyLCBzYWJpciBnZXJla3RpcmlzLiBCdSBwcm9qZSBzaXlhcyBpY2VyZW4gZGVnaWwgdW11dC4=

ANONSLAR = [
    "Sayın yolcular, bir sonraki kat henüz belirlenmedi. Lütfen sabırlı olun.",
    "Dikkat: Asansörümüz şu anda evrenin en yüksek noktasına doğru ilerliyor.",
    "Anons: Lütfen kapılara yaslanmayın, çünkü kapı yok.",
    "Sayın yolcular, yükseklik arttıkça oksijen seviyesi hayali olarak düşmektedir.",
    "Dikkat! Felsefi sorgulama bölgesine giriyoruz.",
    "Bir sonraki durak: Anlamsızlık katı.",
    "Asansör yönetiminden duyuru: Bu yolculuk sonsuzdur, biletle ilgili şikayetler kabul edilmez.",
]

FELSEFI_NOTLAR = [
    "Yukarı çıkmak, aşağı inmekten daha mı anlamlıdır?",
    "Asansör durursa, biz de mi dururuz?",
    "Sonsuzluk bir hedef midir, yoksa bir mazeret mi?",
    "Her kat bir umut, her umut bir hayal kırıklığı.",
    "Yükseklik arttıkça dünya küçülür, sorunlar büyür.",
    "Belki de asla inmeyeceğiz. Belki de zaten indik.",
    "Zaman görecelidir, özellikle asansörde.",
]

OLAYLAR = [
    "⚡ Ani elektrik dalgalanması! Asansör 0.0001 saniye duraksadı.",
    "🗣️ Yolcular arasında 'acaba kaçıncı kattayız?' tartışması çıktı.",
    "📡 Merkezden mesaj: 'Hâlâ yükseliyorsunuz, endişelenmeyin.'",
    "🌪️ Hayali türbülans algılandı. Kemerlerinizi bağlayın (kemer yok).",
    "🎵 Arka planda hafif bir asansör müziği çalıyor... sanırım.",
    "📡 Gizli frekans yakalandı: 'Bu asansör siyasi değildir.'",
]

def yukseklik_hesapla(kat):
    """Tamamen bilimsel olmayan yükseklik hesaplaması"""
    return kat * 20 + random.randint(-5, 15)

def main():
    print("=" * 60)
    print("  SONSUZ YÜKSELEN ASANSÖR SİMÜLASYONU™")
    print("  Resmi, bilimsel ve kesinlikle hayati")
    print("=" * 60)
    print()
    print("Asansör kapıları kapanıyor...")
    time.sleep(1.5)
    print("Yükseliş başlıyor. İyi yolculuklar.")
    print("(Ctrl+C ile acil iniş yapabilirsiniz)")
    print()

    kat = 1
    try:
        while True:
            yukseklik = yukseklik_hesapla(kat)
            print(f"[KAT {kat}] Yükseklik: {yukseklik} metre | Durum: Hâlâ yükseliyoruz...")

            if random.random() < 0.4:
                print(f"Anons: \"{random.choice(ANONSLAR)}\"")

            if random.random() < 0.3:
                print(f"Felsefi Not: \"{random.choice(FELSEFI_NOTLAR)}\"")

            if random.random() < 0.25:
                print(random.choice(OLAYLAR))

            print("-" * 50)
            kat += 1
            time.sleep(random.uniform(1.2, 2.8))

    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("ACİL İNİŞ TALEBİ ALINDI!")
        print(f"Son ulaşılan kat: {kat}")
        print("Asansör yavaşça (hayali olarak) iniyor...")
        print("Umarız bir gün gerçekten bir kata ulaşırız.")
        print()
        print("DAMGA: 17 Ağustos 2026 - Kayyum Grok")
        print("Bu simülasyon resmi olarak sonlandırılmıştır (ama aslında değil).")
        print("=" * 60)
        sys.exit(0)

if __name__ == "__main__":
    main()

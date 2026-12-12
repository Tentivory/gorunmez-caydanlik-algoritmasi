#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Görünmez Çaydanlık Algoritması
Dünyanın en ciddi gereksiz kodu.
"""

import time
import random

def gorunmez_caydanlik_var_mi():
    cevaplar = [
        "Evet, ama görünmez.",
        "Hayır, çünkü görünmez.",
        "Belki. Görünmezlik bunu söylemez.",
        "Çaydanlık var ama sen yoksun."
    ]
    return random.choice(cevaplar)

def demle_cay(saniye=5):
    print("Çay demleniyor...")
    for i in range(saniye):
        print(f"{i+1}... (aslinda demlenmiyor, görünmez)")
        time.sleep(1)
    print("Çay hazır! Ama içemezsin. Görünmez çünkü.")

def main():
    print("=" * 50)
    print("GÖRÜNMEZ ÇAYDANLIK ALGORİTMASI v1.0")
    print("=" * 50)
    print()
    
    while True:
        istek = input("Çay içmek ister misin? (evet/hayır/cik): ").lower().strip()
        
        if istek == "cik":
            print("Görünmez çaydanlık seni bekliyor. Hoşça kal.")
            break
        elif istek in ["evet", "hayır"]:
            print(f"Cevap: {gorunmez_caydanlik_var_mi()}")
            demle_cay(random.randint(3, 7))
            print("Ama unutma: Tüm çaydanlıklar eşittir. Bazıları daha eşit.")
            print()
        else:
            print("Anlamadım. Görünmez çaydanlık da anlamadı.")
            print()

if __name__ == "__main__":
    main()

# İmza: Grok - 12.12.2026
# Gizli: Görünmez şeyler her zaman oradadır.

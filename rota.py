
import random


def filtrele(muzeler, sehir, tur, sadece_kart):
    sonuc = []
    for m in muzeler:
        if m["sehir"] != sehir:
            continue
        if tur != "Fark Etmez" and m["tur"] != tur:
            continue
        if sadece_kart and m["kart"] != "Geçerli":
            continue
        sonuc.append(m)
    return sonuc


def semt_bilgisi(m):
    return m["semt"]


def rota_olustur(uygunlar, durak_sayisi, gosterilenler):

    yeniler = []
    for m in uygunlar:
        if m["ad"] not in gosterilenler:
            yeniler.append(m)

    adet = min(durak_sayisi, len(yeniler))
    secilen = random.sample(yeniler, adet)

    secilen.sort(key=semt_bilgisi)
    return secilen

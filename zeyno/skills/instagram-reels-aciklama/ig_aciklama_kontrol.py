#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ig_aciklama_kontrol.py — Instagram Reels / gönderi açıklamasını yayından önce denetler.

Akış önizlemesini (yaklaşık ilk 125 karakter, "... devamı" kesiti), hashtag
sayısını, 2200 karakterlik üst sınırı, görünmez/sıfır genişlik karakterleri,
uzun tireleri ve Türkçe yapay zeka yazım izlerini basar.

Hashtag tavanı: gönderi veya Reel başına 5.
Kaynaklar (3 Aralık 2026'da doğrulandı):
  - Instagram Yardım Merkezi, "Use hashtags on Instagram":
    "You can use up to 5 tags on a post."
    https://help.instagram.com/351460621611097
  - Duyuru: Instagram @creators, 18 Aralık 2025; aktaran Social Media Today,
    18 Aralık 2025, https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/
  Not: Meta geliştirici belgesi (IG User Media) hâlâ "30 hashtags" diyebilir;
  kullanıcıya dönük kural ve yardım sayfası 5'tir. Bu betik 5'i esas alır.

125 karakterlik kesit bir yaklaşımdır; gerçek kesim cihaza, puntoya ve satır
sonlarına göre kayar. Satır sonları da sayıya dahildir. --kesit ile sıkılaştırılabilir.

Kullanım
  python3 ig_aciklama_kontrol.py aciklama.txt
  python3 ig_aciklama_kontrol.py aciklama.txt --kesit 125
  python3 ig_aciklama_kontrol.py -   # standart girdi

---
Bu betiğin akış önizlemesi, hashtag tavanı denetimi ve açıklama iskeleti,
Jake Schincariol'un instagram-agent-skill projesindeki skills/ig-caption/caption.py
ile skills/ig-human/detect.py (parmak izi: görünmez karakter, uzun tire)
dosyalarından uyarlanmıştır.

MIT License
Copyright (c) 2026 Jake Schincariol

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
---
"""

from __future__ import annotations

import argparse
import re
import sys
import textwrap
import unicodedata

LIMIT = 2200
KESIT = 125
HASHTAG_TAVANI = 5

# Instagram etiketleri Unicode harf, rakam ve alt çizgi kabul eder.
# "Sofradan Tarlaya #4" içindeki #4 de etikettir ve tavanı yer.
HASHTAG_RE = re.compile(r"(?<!\S)(#\w+)", re.UNICODE)

DOLGU_ETIKET = {
    "#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
    "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
    "#reelsinstagram", "#viralreels", "#instadaily", "#keşfet", "#kesfet",
    "#keşfetteyiz", "#kesfetteyiz", "#keşfetteyiz", "#önerilenler",
    "#onerilenler", "#akım", "#akim",
}

# Görünmez veya klavyeden çıkmayan boşluk/biçim karakterleri.
# Cf kategorisi (birleşmeyen biçim) artı sık görülen boşluk kopyaları.
GORUNMEZ_AD = {
    "\u200b": "ZWSP (sıfır genişlik boşluk)",
    "\u200c": "ZWNJ (sıfır genişlik ayırıcı)",
    "\u200d": "ZWJ (sıfır genişlik birleştirici)",
    "\u2060": "kelime birleştirici",
    "\ufeff": "BOM (byte order mark)",
    "\u00ad": "yumuşak tire",
    "\u00a0": "kesilmeyen boşluk (NBSP)",
    "\u202f": "dar kesilmeyen boşluk",
    "\u2007": "tablo boşluğu",
    "\u2008": "noktalama boşluğu",
    "\u2009": "ince boşluk",
    "\u200a": "saç boşluğu",
    "\u2002": "en boşluk",
    "\u2003": "em boşluk",
    "\u2066": "LRI",
    "\u2067": "RLI",
    "\u2068": "FSI",
    "\u2069": "PDI",
    "\u202a": "LRE",
    "\u202b": "RLE",
    "\u202c": "PDF",
    "\u202d": "LRO",
    "\u202e": "RLO",
}

# Jenerik açılış ve dolgu (büyük/küçük harf duyarsız, kelime sınırı).
# "Bu bahçeyi kim ekecek?" gibi içeriğe bağlı sorular buraya girmez;
# kalıp, video/reels duyurusu ve selamlaşmadır.
JENERIK_ACILIS = [
    (re.compile(r"(?i)^\s*merhaba(?:\s+arkadaşlar)?\b"),
     "jenerik selamla açılıyor ('Merhaba' / 'Merhaba arkadaşlar')"),
    (re.compile(r"(?i)^\s*herkese\s+merhaba\b"),
     "jenerik selamla açılıyor ('Herkese merhaba')"),
    (re.compile(r"(?i)^\s*selam(?:lar)?\b"),
     "jenerik selamla açılıyor ('Selam' / 'Selamlar')"),
    (re.compile(r"(?i)^\s*hoş\s+geldiniz\b"),
     "jenerik selamla açılıyor ('Hoş geldiniz')"),
    (re.compile(r"(?i)\bbu\s+videoda\b"),
     "dolgu açılış: 'Bu videoda'"),
    (re.compile(r"(?i)\bbu\s+reel'?s?(?:'?[te]|te)\b"),
     "dolgu açılış: 'Bu reel/reels'te'"),
    (re.compile(r"(?i)\bbugün\s+sizlerle\b"),
     "dolgu açılış: 'Bugün sizlerle'"),
    (re.compile(r"(?i)\bgelin\s+birlikte\b"),
     "anons cümlesi: 'Gelin birlikte'"),
    (re.compile(r"(?i)\bderinlemesine\s+(?:dalalım|inceleyelim|bakalım)\b"),
     "anons cümlesi: 'derinlemesine …'"),
    (re.compile(r"(?i)^\s*günümüzde\b"),
     "klişe girizgah: 'Günümüzde'"),
    (re.compile(r"(?i)\bdijitalleşen\s+dünyada\b"),
     "klişe girizgah: 'Dijitalleşen dünyada'"),
    (re.compile(r"(?i)\bhayatımızın\s+vazgeçilmez\b"),
     "klişe girizgah: 'hayatımızın vazgeçilmez'"),
    (re.compile(r"(?i)^\s*(?:hey |hi |hello |what's up |welcome )"),
     "jenerik İngilizce selamla açılıyor"),
    (re.compile(r"(?i)\bin\s+(?:this|today'?s)\s+(?:video|reel)\b"),
     "İngilizce video önsözü"),
    (re.compile(r"(?i)^\s*stop scrolling\b"),
     "açılış: 'stop scrolling'"),
]

JENERIK_KAPANIS_DOLGU = [
    (re.compile(r"(?i)\bdürüst\s+olmak\s+gerekirse\b"),
     "sahte samimi açılış: 'Dürüst olmak gerekirse'"),
    (re.compile(r"(?i)\baçık\s+konuşalım\b"),
     "sahte samimi açılış: 'Açık konuşalım'"),
    (re.compile(r"(?i)\bunutulmamalıdır\s+ki\b"),
     "dolgu: 'Unutulmamalıdır ki'"),
    (re.compile(r"(?i)\bönemle\s+belirtmek\s+gerekir\s+ki\b"),
     "dolgu: 'Önemle belirtmek gerekir ki'"),
    (re.compile(r"(?i)\bsonuç\s+olarak\b"),
     "jenerik kapanış: 'Sonuç olarak'"),
    (re.compile(r"(?i)\bpeki\s+ya\s+siz\b"),
     "jenerik kapanış: 'Peki ya siz'"),
    (re.compile(r"(?i)\bumarım\s+(?:beğenirsiniz|yardımcı\s+olur)\b"),
     "sohbet artığı: 'Umarım …'"),
    (re.compile(r"(?i)\btakip\s+etmeyi\s+unutmayın\b"),
     "refleks takip çağrısı"),
    (re.compile(r"(?i)\bfollow\s+for\s+more\b"),
     "refleks takip çağrısı (İngilizce)"),
    (re.compile(r"(?i)\bsadece\s+.+\s+değil,?\s+aynı\s+zamanda\b"),
     "kalıp: 'sadece X değil, aynı zamanda Y'"),
    (re.compile(r"(?i)\bmesele\s+.+\s+değil,?\s+"),
     "kalıp: 'Mesele X değil, Y'"),
]

MAKTADIR_RE = re.compile(
    r"\b\w{2,}(?:maktadır|mektedir|maktadırlar|mektedirler)\b",
    re.IGNORECASE | re.UNICODE,
)

LINK_RE = re.compile(
    r"https?://\S+|\bwww\.\S+",
    re.IGNORECASE,
)


def akis_penceresi(metin: str, kesit: int) -> str:
    """Akışta görünen dilim. Instagram kelime ortasında da keser."""
    duz = metin.strip()
    return duz if len(duz) <= kesit else duz[:kesit]


def kutu_bas(pencere: str, kesildi: bool, out=sys.stdout, genislik: int = 52) -> None:
    print("\n  AKIŞTA GÖRÜNEN", file=out)
    print("  +" + "-" * (genislik + 2) + "+", file=out)
    satirlar = []
    for ham in pencere.split("\n"):
        satirlar.extend(textwrap.wrap(ham, genislik) or [""])
    for satir in satirlar[:8]:
        print(f"  | {satir:<{genislik}} |", file=out)
    kuyruk = "... devamı" if kesildi else "(açıklamanın tümü sığdı)"
    # Alt çerçeve: kuyruk sağa yaslı
    ic = genislik + 2
    sol = max(1, ic - len(kuyruk) - 2)
    print("  +" + "-" * sol + f" {kuyruk} " + "+", file=out)


def gorunmezleri_bul(metin: str) -> list[tuple[int, str, str]]:
    """(konum, karakter, ad) listesi. Satır sonu, sekme ve normal boşluk hariç."""
    bulunan = []
    for i, ch in enumerate(metin):
        if ch in "\n\r\t ":
            continue
        ad = GORUNMEZ_AD.get(ch)
        if ad is None:
            kat = unicodedata.category(ch)
            if kat in ("Cf",) or (kat == "Cc"):
                ad = f"Unicode {kat} U+{ord(ch):04X} {unicodedata.name(ch, 'adsız')}"
            elif kat == "Zs" and ch != " ":
                ad = f"ayırıcı boşluk U+{ord(ch):04X} {unicodedata.name(ch, 'adsız')}"
        if ad:
            bulunan.append((i, ch, ad))
    return bulunan


def uzun_tireleri_bul(metin: str) -> list[tuple[int, str, str, bool]]:
    """(konum, dilim, ad, konusma_cizgisi_mi) listesi.

    İnsanca §22: nihai metinde em dash, en dash ve -- sıfırdır.
    Tek istisna anlatıda satır başı konuşma çizgisi.
    """
    bulunan = []
    i = 0
    n = len(metin)
    while i < n:
        ch = metin[i]
        if ch in "—–":
            satir_basi = (i == 0 or metin[i - 1] == "\n")
            # İsteğe bağlı boşluktan sonra da satır başı sayılsın
            j = i
            while j > 0 and metin[j - 1] in " \t":
                j -= 1
            satir_basi = (j == 0 or metin[j - 1] == "\n")
            ad = "em dash (U+2014)" if ch == "—" else "en dash (U+2013)"
            bulunan.append((i, ch, ad, satir_basi))
            i += 1
            continue
        if ch == "-" and i + 1 < n and metin[i + 1] == "-":
            # "---" başlığını veya madde işaretini abartmamak için yalnız "--"
            # ve em/en'e denk gelen çift tireyi işaretle.
            bulunan.append((i, "--", "çift tire (--)", False))
            i += 2
            continue
        i += 1
    return bulunan


def denetle(metin: str, kesit: int = KESIT) -> dict:
    ham = metin
    metin = metin.rstrip("\n")
    temiz = metin.strip()
    karakter = len(temiz)
    satirlar = temiz.split("\n") if temiz else [""]
    ilk_satir = satirlar[0].strip() if satirlar else ""
    etiketler = HASHTAG_RE.findall(temiz)
    pencere = akis_penceresi(temiz, kesit)
    kesildi = karakter > kesit
    baglantilar = LINK_RE.findall(temiz)
    dolgu = [t for t in etiketler if t.casefold() in {x.casefold() for x in DOLGU_ETIKET}]
    sadece_rakam = [t for t in etiketler if re.fullmatch(r"#\d+", t)]

    kontroller = []

    def ekle(ad, durum, ayrinti):
        kontroller.append({"kontrol": ad, "durum": durum, "ayrinti": ayrinti})

    if karakter > LIMIT:
        ekle("UZUNLUK", "FAIL",
             f"{karakter} / {LIMIT} karakter, {karakter - LIMIT} karakter taşmış")
    else:
        ekle("UZUNLUK", "PASS", f"{karakter} / {LIMIT} karakter")

    if not ilk_satir:
        ekle("İLK SATIR", "FAIL", "açıklama boş satırla açılıyor")
    elif ilk_satir.startswith("#") or ilk_satir.startswith("@"):
        ekle("İLK SATIR", "FAIL",
             "hashtag veya @ ile açılıyor; bu yer bir cümleye ait")
    elif len(ilk_satir) > kesit:
        ekle("İLK SATIR", "WARN",
             f"{len(ilk_satir)} karakter, kesit {kesit}'te cümle ortasında kesilir. "
             "Kesim bir vuruşta oluyorsa kabul, yan cümlede kalıyorsa boz")
    else:
        ekle("İLK SATIR", "PASS", f"{len(ilk_satir)} karakter, bütün olarak duruyor")

    n_tag = len(etiketler)
    etiket_listesi = " ".join(etiketler) if etiketler else "(yok)"
    if n_tag > HASHTAG_TAVANI:
        ekle("HASHTAG", "FAIL",
             f"{n_tag} etiket, tavan {HASHTAG_TAVANI}. "
             f"Beşinciden sonrası kural gereği sayılmaz. Etiketler: {etiket_listesi}")
    elif n_tag == HASHTAG_TAVANI and dolgu:
        ekle("HASHTAG", "WARN",
             f"{n_tag} etiket, tavanda, ve {len(dolgu)} tanesi dolgu "
             f"({', '.join(dolgu)}). Beşi konuya harca")
    elif dolgu:
        ekle("HASHTAG", "WARN",
             f"{n_tag} etiket, {len(dolgu)} tanesi dolgu ({', '.join(dolgu)})")
    else:
        ekle("HASHTAG", "PASS", f"{n_tag} etiket: {etiket_listesi}")

    if sadece_rakam:
        ekle("RAKAM ETİKET", "WARN",
             f"{', '.join(sadece_rakam)} bölüm numarası gibi duruyor ama Instagram "
             "bunu hashtag sayabilir ve tavanı yer. '4. bölüm' diye yaz, başına # koyma")

    if not etiketler:
        ekle("ETİKET YERİ", "PASS", "yerleştirecek etiket yok")
    elif any(re.search(r"(?<!\S)" + re.escape(t) + r"(?!\w)", pencere) for t in etiketler):
        ekle("ETİKET YERİ", "WARN",
             "görünen dilimde hashtag var; akış yerini etikete harcıyor")
    else:
        ekle("ETİKET YERİ", "PASS", "etiketler katlamanın altında")

    gorunmez = gorunmezleri_bul(temiz)
    if gorunmez:
        ozet = {}
        for _, _, ad in gorunmez:
            ozet[ad] = ozet.get(ad, 0) + 1
        parca = ", ".join(f"{ad} ×{say}" for ad, say in ozet.items())
        ekle("GÖRÜNMEZ KARAKTER", "FAIL",
             f"{len(gorunmez)} görünmez/sıfır genişlik karakter: {parca}. "
             "Klavyeden çıkmaz, kopyala-yapıştırda kalır, sil")
    else:
        ekle("GÖRÜNMEZ KARAKTER", "PASS", "yok")

    tireler = uzun_tireleri_bul(temiz)
    sorun = [t for t in tireler if not t[3]]
    konusma = [t for t in tireler if t[3]]
    if sorun:
        adlar = ", ".join(sorted({t[2] for t in sorun}))
        ekle("UZUN TİRE", "FAIL",
             f"{len(sorun)} yasak tire ({adlar}). Em dash, en dash ve -- kullanma; "
             "virgül, nokta veya kısa tire yaz")
    elif konusma:
        ekle("UZUN TİRE", "WARN",
             f"{len(konusma)} satır başı konuşma çizgisi (anlatıda TDK işareti, kalabilir)")
    else:
        ekle("UZUN TİRE", "PASS", "yok")

    maktadir = MAKTADIR_RE.findall(temiz)
    if maktadir:
        ornek = ", ".join(f"'{w}'" for w in maktadir[:4])
        ekle("MAKTADIR", "FAIL",
             f"{len(maktadir)} kez -maktadır/-mektedir zinciri ({ornek}). "
             "Sosyal medya açıklamasında bu kip durmasın; geniş zamanla yaz")
    else:
        ekle("MAKTADIR", "PASS", "yok")

    acilis_vurus = []
    for pat, mesaj in JENERIK_ACILIS:
        if pat.search(temiz):
            acilis_vurus.append(mesaj)
    if acilis_vurus:
        ekle("JENERİK AÇILIŞ", "FAIL", "; ".join(acilis_vurus))
    else:
        ekle("JENERİK AÇILIŞ", "PASS",
             "selam, 'Bu videoda', 'Merhaba arkadaşlar' türü açılış yok")

    dolgu_vurus = []
    for pat, mesaj in JENERIK_KAPANIS_DOLGU:
        if pat.search(temiz):
            dolgu_vurus.append(mesaj)
    if dolgu_vurus:
        ekle("İNSANCA DOLGU", "WARN", "; ".join(dolgu_vurus))
    else:
        ekle("İNSANCA DOLGU", "PASS", "bilinen kapanış/dolgu kalıbı yok")

    if baglantilar:
        ekle("BAĞLANTI", "WARN",
             f"{len(baglantilar)} bağlantı var; Instagram açıklamasındaki linkler "
             "tıklanmaz. Biyografiye, ilk yoruma veya 'YouTube'daki açıklamada' "
             "ifadesine bırak")
    else:
        ekle("BAĞLANTI", "PASS", "tıklanmayan link yok")

    fail = sum(1 for k in kontroller if k["durum"] == "FAIL")
    warn = sum(1 for k in kontroller if k["durum"] == "WARN")
    karar = "DÜZELT" if fail else ("GÖZDEN GEÇİR" if warn else "HAZIR")

    return {
        "karakter": karakter,
        "limit": LIMIT,
        "kesit": kesit,
        "gorunen": pencere,
        "kesildi": kesildi,
        "ilk_satir_karakter": len(ilk_satir),
        "hashtagler": etiketler,
        "kontroller": kontroller,
        "karar": karar,
        "ham_uzunluk": len(ham),
    }


def bas(sonuc: dict, out=sys.stdout) -> None:
    baslik = (f"AÇIKLAMA DENETİMİ  ·  {sonuc['karakter']} / {sonuc['limit']} karakter  ·  "
              f"{len(sonuc['hashtagler'])} hashtag  ·  kesit {sonuc['kesit']}")
    print("\n" + baslik, file=out)
    print("=" * max(len(baslik), 62), file=out)
    kutu_bas(sonuc["gorunen"], sonuc["kesildi"], out=out)
    print("", file=out)
    for k in sonuc["kontroller"]:
        print(f"  {k['durum']:<5} {k['kontrol']:<22} {k['ayrinti']}", file=out)
    print("-" * max(len(baslik), 62), file=out)
    print(f"  KARAR  {sonuc['karar']}\n", file=out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Instagram açıklamasını yayından önce denetle.")
    ap.add_argument("girdi", nargs="?", default="-",
                    help="açıklama dosyası, veya standart girdi için -")
    ap.add_argument("--kesit", type=int, default=KESIT,
                    help=f"'... devamı' öncesi karakter (varsayılan {KESIT})")
    args = ap.parse_args(argv)

    if args.girdi == "-":
        ham = sys.stdin.read()
        kaynak = "stdin"
    else:
        with open(args.girdi, encoding="utf-8") as f:
            ham = f.read()
        kaynak = args.girdi

    if not ham.strip():
        print(f"boş açıklama: {kaynak}", file=sys.stderr)
        return 2

    print(f"dosya: {kaynak}")
    sonuc = denetle(ham, kesit=args.kesit)
    bas(sonuc)
    return 0 if sonuc["karar"] == "HAZIR" else 1


if __name__ == "__main__":
    sys.exit(main())

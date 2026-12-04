#!/usr/bin/env python3
"""awesome-gpt-image-2 örnek vakalarını bul ve promptlarını yazdır.

Kullanım:
  vaka.py 56                                   # numaraya göre tam prompt
  vaka.py --kategori "Photography & Realism"   # kategorideki vakaların listesi
  vaka.py --ara food                           # başlıkta ve promptta arar
  vaka.py --kategoriler                        # kategori sayıları
"""
import argparse
import collections
import json
from pathlib import Path

VERI = Path(__file__).resolve().parent.parent / "references" / "cases.json"


def yukle():
    return json.loads(VERI.read_text(encoding="utf-8"))["cases"]


def satir(v):
    return f"{v['id']:>4}  {v.get('category', '-'):<26}  {v['title']}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id", nargs="?", type=int, help="vaka numarası")
    ap.add_argument("--kategori", help="kategori adı (tam)")
    ap.add_argument("--ara", help="başlıkta ve promptta geçen kelime")
    ap.add_argument("--kategoriler", action="store_true", help="kategorileri say")
    a = ap.parse_args()
    vakalar = yukle()

    if a.kategoriler:
        for k, n in collections.Counter(v.get("category") for v in vakalar).most_common():
            print(f"{n:>4}  {k}")
        return
    if a.id is not None:
        for v in vakalar:
            if v["id"] == a.id:
                print(f"#{v['id']} {v['title']}")
                print(f"Kategori: {v.get('category')}  Stil: {', '.join(v.get('styles') or [])}")
                print(f"Kaynak: {v.get('sourceLabel')} {v.get('sourceUrl')}\n")
                print(v["prompt"])
                return
        raise SystemExit(f"{a.id} numaralı vaka yok")
    secilen = vakalar
    if a.kategori:
        secilen = [v for v in secilen if v.get("category") == a.kategori]
    if a.ara:
        k = a.ara.lower()
        secilen = [v for v in secilen if k in v["title"].lower() or k in v["prompt"].lower()]
    if not (a.kategori or a.ara):
        ap.print_help()
        return
    for v in secilen:
        print(satir(v))
    print(f"\n{len(secilen)} vaka")


if __name__ == "__main__":
    main()

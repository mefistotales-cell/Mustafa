"""Supermemory ortak hafızası: Claude, ChatGPT ve Grok'un paylaştığı kanal bilgisi.

Kullanım:
  python3 -m tools.hafiza kaydet dosya.md [--tur kimlik|rapor|not] [--kaynak ben]
  echo "Yeni seri: ..." | python3 -m tools.hafiza kaydet - --tur not
  python3 -m tools.hafiza ara "hangi başlıklar iyi gitti?" [--mod hybrid|memories|chunks] [--adet 10]
  python3 -m tools.hafiza profil

Ortam değişkenleri:
  SUPERMEMORY_API_KEY     API anahtarı (bulut ortamında ağ gizli anahtarı olarak kaydedilebilir)
  SUPERMEMORY_NAMESPACE   ortak hafıza alanının adı (varsayılan: youtube-kanal)
  SUPERMEMORY_BASE_URL    kendi sunucunuz için, ör. http://localhost:6767
"""
import argparse
import os
import sys
import urllib.parse
from datetime import datetime, timezone

from . import ag, yt

DEFAULT_BASE = "https://api.supermemory.ai"
DEFAULT_NAMESPACE = "youtube-kanal"


def _url(action):
    base = (os.environ.get("SUPERMEMORY_BASE_URL") or DEFAULT_BASE).rstrip("/")
    ns = os.environ.get("SUPERMEMORY_NAMESPACE") or DEFAULT_NAMESPACE
    return f"{base}/ns/{urllib.parse.quote(ns, safe='')}/{action}"


def _post(action, body):
    headers = {"Authorization": "Bearer " + ag.env_key("SUPERMEMORY_API_KEY")}
    return ag.post_json(_url(action), body, headers, "Supermemory", timeout=60)


def save(content, tur="not", kaynak="arac", **extra):
    """Metni ortak hafızaya ekler. `tur` ve `kaynak` sonradan filtrelemek için metaveri olarak saklanır."""
    content = content.strip()
    if not content:
        raise yt.ApiError("Kaydedilecek metin boş.")
    metadata = {"tur": tur, "kaynak": kaynak, **{k: str(v) for k, v in extra.items()}}
    body = {"content": content, "metadata": metadata,
            "date": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    return _post("document", body)


def search(query, mode="hybrid", limit=8):
    """Sorguyla eşleşen hafıza ve belge parçalarını döndürür: [{'text', 'similarity', 'metadata'}]."""
    data = _post("search", {"query": query, "searchMode": mode, "limit": limit})
    out = []
    for r in data.get("results", []):
        text = r.get("memory") or r.get("chunk")
        if text:
            out.append({"text": text, "similarity": r.get("similarity", 0), "metadata": r.get("metadata") or {}})
    return out


def profile():
    """Hafıza alanının profilini döndürür: {'static': [...], 'dynamic': [...], 'buckets': {...}}."""
    p = _post("profile", {}).get("profile") or {}
    facts = lambda items: [f["memory"] for f in items or [] if isinstance(f, dict) and f.get("memory")]
    return {"static": facts(p.get("static")), "dynamic": facts(p.get("dynamic")),
            "buckets": {k: facts(v) for k, v in (p.get("buckets") or {}).items()}}


def context(query, limit=8):
    """Bir yapay zekâya verilecek, hafızadan derlenmiş Markdown bağlam metni."""
    hits = search(query, limit=limit)
    parts = [context_from_profile(profile()), ""]
    if hits:
        parts.append("## Bu soruyla ilgili kayıtlar")
        for h in hits:
            src = h["metadata"].get("kaynak")
            parts.append(f"- {h['text'].strip()}" + (f" _(kaynak: {src})_" if src else ""))
    return "\n".join(parts).strip()


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0],
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = p.add_subparsers(dest="komut", required=True)
    k = sub.add_parser("kaydet", help="dosyayı veya standart girdiyi hafızaya ekle")
    k.add_argument("dosya", help="metin dosyası; '-' standart girdi")
    k.add_argument("--tur", default="not", help="kimlik, rapor, not, sohbet ...")
    k.add_argument("--kaynak", default="ben")
    a = sub.add_parser("ara", help="hafızada ara")
    a.add_argument("sorgu")
    a.add_argument("--mod", default="hybrid", choices=["hybrid", "memories", "chunks"])
    a.add_argument("--adet", type=int, default=10)
    sub.add_parser("profil", help="kanal profilini göster")
    args = p.parse_args()

    if args.komut == "kaydet":
        if args.dosya == "-":
            text = sys.stdin.read()
        else:
            with open(args.dosya, encoding="utf-8") as f:
                text = f.read()
        save(text, tur=args.tur, kaynak=args.kaynak)
        print("Hafızaya eklendi. İşlenip aranabilir hale gelmesi biraz sürebilir.", file=sys.stderr)
    elif args.komut == "ara":
        hits = search(args.sorgu, args.mod, args.adet)
        if not hits:
            print("Eşleşen kayıt yok.")
        for h in hits:
            src = h["metadata"].get("kaynak", "?")
            print(f"- ({h['similarity']:.2f}, {src}) {h['text'].strip()}")
    else:
        print(context_from_profile(profile()) or "Profil henüz boş.")


def context_from_profile(prof):
    lines = []
    for title, key in (("Kalıcı bilgiler", "static"), ("Son gelişmeler", "dynamic")):
        if prof[key]:
            lines += [f"## {title}", *(f"- {f}" for f in prof[key]), ""]
    for name, items in prof["buckets"].items():
        if items:
            lines += [f"## {name}", *(f"- {f}" for f in items), ""]
    return "\n".join(lines).strip()


if __name__ == "__main__":
    yt.run(main)

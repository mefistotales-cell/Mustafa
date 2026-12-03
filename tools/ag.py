"""JSON POST istekleri için küçük yardımcı (yalnızca standart kütüphane)."""
import json
import os
import urllib.error
import urllib.request

from .yt import ApiError

# Claude bulut ortamında anahtarlar ağ vekili tarafından eklenir; değişken boşsa
# başlığa bu yer tutucu yazılır ve vekil onu gerçek anahtarla değiştirir.
YER_TUTUCU = "ortam-tarafindan-eklenir"


def env_key(name):
    return os.environ.get(name) or YER_TUTUCU


def post_json(url, body, headers, servis, timeout=300):
    """`body` sözlüğünü JSON olarak gönderir ve JSON yanıtı döndürür."""
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace")
        try:
            err = json.loads(text)
            err = err.get("error", err)
            message = err.get("message", err) if isinstance(err, dict) else err
        except Exception:
            message = text[:300]
        raise ApiError(f"{servis} hatası {e.code}: {message}") from None
    except urllib.error.URLError as e:
        raise ApiError(f"{servis} ağ hatası: {e.reason}") from None

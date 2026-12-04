# YouTube Kanal Geliştirme Promptları

YouTube kanalının izlenmesini artırmak için hazır promptlar. Her prompt bir yapay zekâ asistanına (Claude vb.) kopyalanıp yapıştırılacak şekilde yazıldı.

## Nasıl kullanılır

1. Aşağıdaki **Kanal Kimliği** bloğunu bir kez doldurun. Çukurova Defteri için doldurulmuş hali [00 Kanal kimliği](prompts/00-kanal-kimligi.md) dosyasında.
2. Kullanacağınız promptun başına bu bloğu yapıştırın.
3. Prompt içindeki `[KÖŞELİ PARANTEZ]` alanlarını kendi bilginizle değiştirin.

```text
KANAL KİMLİĞİ
- Kanal adı: [KANAL ADI]
- Niş / konu: [NİŞ]
- Hedef izleyici: [YAŞ, İLGİ ALANI, SORUNLARI]
- Video dili ve üslup: [ÖR. TÜRKÇE, SAMİMİ, HIZLI]
- Video türü: [UZUN VİDEO / SHORTS / İKİSİ]
- Abone sayısı ve ortalama izlenme: [SAYILAR]
- En iyi 3 videom: [BAŞLIKLAR VE İZLENMELERİ]
- Rakip / örnek kanallar: [KANALLAR]
```

## İçindekiler

| Dosya | Ne işe yarar |
|---|---|
| [00 Kanal kimliği](prompts/00-kanal-kimligi.md) | Çukurova Defteri için doldurulmuş kimlik bloğu, seriler, kanal kuralları |
| [01 Kanal stratejisi](prompts/01-kanal-stratejisi.md) | Niş, konumlandırma, içerik sütunları, 90 günlük plan |
| [02 Video fikirleri](prompts/02-video-fikirleri.md) | Talep gören konu bulma, seri ve trend fikirleri |
| [03 Başlıklar](prompts/03-basliklar.md) | Tıklanma oranını artıran başlık üretimi ve testi |
| [04 Küçük resimler](prompts/04-kucuk-resimler.md) | Thumbnail konsepti, metni ve görsel üretim promptu |
| [05 Senaryo ve kanca](prompts/05-senaryo-ve-kanca.md) | İlk 30 saniye, senaryo yapısı, izleyici tutma |
| [06 SEO](prompts/06-seo-aciklama-etiket.md) | Anahtar kelime, açıklama, etiket, bölümler |
| [07 Shorts](prompts/07-shorts.md) | Kısa video fikirleri, kancaları, uzun videodan kesme |
| [08 Analiz](prompts/08-analiz-ve-iyilestirme.md) | YouTube Studio verisini yorumlama, video otopsisi |
| [09 Topluluk](prompts/09-topluluk-ve-etkilesim.md) | Yorum, topluluk gönderisi, abone çağrısı |
| [10 Tanıtım](prompts/10-yeniden-kullanim-ve-tanitim.md) | Diğer platformlarda dağıtım, iş birliği |
| [11 Gerçekçi görsel](prompts/11-gercekci-gorsel.md) | Fotoğraf gibi görünen haber ve küçük resim görselleri, kanala uyarlanmış 5 hazır prompt |
| [12 saygitarim.com görselleri](prompts/12-saygitarim-gorselleri.md) | MZA Kuru Buket Atölyesi için 6 gerçekçi görsel promptu |

## Analiz araçları

`tools/` klasöründe YouTube Data API ile çalışan üç komut satırı aracı var. Yalnızca Python 3.9+ gerekir; ek paket kurulmaz. Çıktılar Markdown rapordur ve promptlara doğrudan yapıştırılabilir.

| Komut | Ne yapar |
|---|---|
| `python3 -m tools.baslik_analizi "arama ifadesi"` | Bir aramada en çok izlenen videoların başlık, etiket ve süre kalıplarını çıkarır (çalıştırma başına 100 kota birimi) |
| `python3 -m tools.rakip_takibi @kanal1 @kanal2` | Rakip kanalların, kendi ortancasının en az 2 katı izlenen videolarını bulur |
| `python3 -m tools.yayin_zamani @kanalim` | Videolarınızı yayın günü ve saatine göre karşılaştırır |

Ortak seçenekler: `--cikti rapor.md` (dosyaya yaz), `--shorts-haric` (60 saniye ve altını sayma), `--adet N`. Tümü için `--help`.

**API anahtarı:** Google Cloud Console'da "YouTube Data API v3" için bir API anahtarı oluşturun.

- Kendi bilgisayarınızda: `export YOUTUBE_API_KEY=...`
- Claude bulut ortamında: ortam ayarlarında ağ gizli anahtarı olarak `youtube.googleapis.com` adresi ve `X-Goog-Api-Key` başlığıyla kaydedin; değişken gerekmez.

Testler: `python3 -m unittest discover -s tests`

## Zeyno arşivi ve beceriler

`zeyno/` klasörü Zeynep'in bellek arşividir: kanal ve site kayıtları, onay kuralları, kişiler ve üç beceri. Beceriler `.claude/skills/` altına bağlı olduğu için Claude Code oturumunda adlarıyla çağrılır; `CLAUDE.md` hangisinin ne zaman kullanılacağını söyler.

| Beceri | Ne zaman |
|---|---|
| `insanca` | Her Türkçe başlık, açıklama, senaryo ve yanıtta |
| `instagram-reels-aciklama` | Reels veya Instagram açıklaması yayından önce |
| `sayfa-yayin-kontrolu` | cukurovadefteri.com'a yeni sayfa veya yazı girmeden önce |
| `seo-audit` | Sitelerde teknik ve sayfa içi SEO taraması (yalnızca rapor) |
| `copywriting` | Başlık, sayfa ve kanal açıklaması metni |
| `social` | Sosyal medya planı ve gönderi metni |
| `remotion-best-practices` | Remotion ile video ve animasyon |
| `gercekci-gorsel` | Fotoğraf gibi görünen haber ve küçük resim görseli için prompt |
| `gpt-image-2-style-library` | Afiş, infografik, logo gibi görseller için şablon ve 546 örnek |

Son dördü dış kaynaklıdır (`coreyhaines31/marketingskills`, MIT; `remotion-dev/skills`). Kanal bağlamını `.claude/product-marketing.md` dosyasından okurlar.

```bash
python3 zeyno/skills/insanca/scripts/olcum.py metin.txt
python3 zeyno/skills/instagram-reels-aciklama/ig_aciklama_kontrol.py aciklama.txt
```

## Önerilen iş akışı (her video için)

1. **Fikir:** 02'den konu seçin.
2. **Paket:** 03 ve 04 ile başlık + küçük resmi senaryodan *önce* belirleyin.
3. **Senaryo:** 05 ile kancayı ve akışı yazın. Metni `insanca` ile geçirin.
4. **Yayın:** 06 ile açıklama, etiket ve bölümleri hazırlayın.
5. **Dağıtım:** 07 ve 10 ile Shorts ve diğer platform içeriklerini çıkarın. Instagram açıklamasını `instagram-reels-aciklama` ile denetleyin; paylaşım onayla yapılır.
6. **Öğrenme:** 48 saat ve 7 gün sonra 08 ile veriyi yorumlayın.

## Not

Bu promptlar gerçek izleyici kazanmaya yöneliktir. Sahte izlenme, bot, abone satın alma veya yanıltıcı başlık (clickbait olup sözünü tutmayan) YouTube kurallarına aykırıdır ve kanalı riske atar.

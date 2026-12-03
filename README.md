# YouTube Kanal Geliştirme Promptları

YouTube kanalının izlenmesini artırmak için hazır promptlar. Her prompt bir yapay zekâ asistanına (Claude vb.) kopyalanıp yapıştırılacak şekilde yazıldı.

## Nasıl kullanılır

1. Aşağıdaki **Kanal Kimliği** bloğunu bir kez doldurun.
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

## Analiz araçları

`tools/` klasöründe YouTube Data API ile çalışan üç komut satırı aracı var (raporu ortak hafızaya da yazmak için `--hafiza`; bkz. [Ortak hafıza](#ortak-hafıza-claude-chatgpt-ve-grok-aynı-yerde-buluşur)). Yalnızca Python 3.9+ gerekir; ek paket kurulmaz. Çıktılar Markdown rapordur ve promptlara doğrudan yapıştırılabilir.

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

## Ortak hafıza: Claude, ChatGPT ve Grok aynı yerde buluşur

[Supermemory](https://github.com/supermemoryai/supermemory) tek bir ortak hafıza alanı tutar. Kanal kimliği, analiz raporları ve asistanların yanıtları buraya yazılır. Hangi asistana sorarsanız sorun, diğerlerinin öğrendiklerini de görür.

```text
 YouTube araçları ──┐                 ┌── Claude  (API)
 kanal kimliği  ────┼──► Supermemory ◄┼── ChatGPT (API)
 notlarınız     ────┘   "youtube-kanal" └── Grok    (API)
```

### Kurulum

| Değişken | Nereden |
|---|---|
| `SUPERMEMORY_API_KEY` | console.supermemory.ai veya kendi sunucunuz (`npx supermemory local`) |
| `ANTHROPIC_API_KEY` | platform.claude.com (Claude) |
| `OPENAI_API_KEY` | platform.openai.com (ChatGPT) |
| `XAI_API_KEY` | console.x.ai (Grok) |

İsteğe bağlı: `SUPERMEMORY_NAMESPACE` (varsayılan `youtube-kanal`), `SUPERMEMORY_BASE_URL` (kendi sunucunuz için `http://localhost:6767`), `CLAUDE_MODEL`, `OPENAI_MODEL`, `GROK_MODEL`. Kullanmadığınız asistanın anahtarı gerekmez.

Claude bulut ortamında anahtarları değişken yerine ağ gizli anahtarı olarak kaydedin. Kaydedilecek adresler: `api.supermemory.ai`, `api.anthropic.com` (`x-api-key` başlığı), `api.openai.com` ve `api.x.ai`.

### Kullanım

```bash
# 1. Kanal kimliğini bir kez kaydet (README başındaki blok, doldurulmuş hâliyle)
python3 -m tools.hafiza kaydet kimlik.md --tur kimlik

# 2. Analiz raporlarını hafızaya da yaz
python3 -m tools.rakip_takibi @kanal1 @kanal2 --hafiza

# 3. Üç asistana birden sor; yanıtlar hafızaya geri yazılır
python3 -m tools.sor "Rakip raporuna göre bu hafta hangi videoyu çekmeliyim?"
python3 -m tools.sor "Bu başlıkları puanla" --ai grok chatgpt --dosya basliklar.md

# Hafızaya bak
python3 -m tools.hafiza profil
python3 -m tools.hafiza ara "hangi başlıklar iyi gitti?"
```

### Sohbet uygulamalarından bağlanmak (isteğe bağlı)

Supermemory'nin MCP sunucusu `https://mcp.supermemory.ai/mcp` adresinde. Claude Code için: `claude mcp add --transport http supermemory https://mcp.supermemory.ai/mcp`. Claude Desktop, ChatGPT ve diğer uygulamalarda "bağlayıcı / MCP sunucusu ekle" menüsünden aynı adres girilir. Bu menülerin yeri ve hangi planlarda olduğu uygulamaya göre değişir. MCP üzerinden kaydedilenlerin, bu araçların kullandığı `youtube-kanal` alanına düşüp düşmediğini Supermemory panelinden kontrol edin.

## Önerilen iş akışı (her video için)

1. **Fikir:** 02'den konu seçin.
2. **Paket:** 03 ve 04 ile başlık + küçük resmi senaryodan *önce* belirleyin.
3. **Senaryo:** 05 ile kancayı ve akışı yazın.
4. **Yayın:** 06 ile açıklama, etiket ve bölümleri hazırlayın.
5. **Dağıtım:** 07 ve 10 ile Shorts ve diğer platform içeriklerini çıkarın.
6. **Öğrenme:** 48 saat ve 7 gün sonra 08 ile veriyi yorumlayın.

## Not

Bu promptlar gerçek izleyici kazanmaya yöneliktir. Sahte izlenme, bot, abone satın alma veya yanıltıcı başlık (clickbait olup sözünü tutmayan) YouTube kurallarına aykırıdır ve kanalı riske atar.

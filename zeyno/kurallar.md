# Sohbetten derlenen kurallar ve kararlar

Bu dosya hafıza kayıtlarından değil, Zeynep ile Mustafa arasındaki sohbetten derlendi. 4 Aralık 2026 tarihli aktarımda duran kurallar ve hâlâ geçerli kararlar olarak toplandı. Buradaki madde, bir hafıza kaydının birebir kopyası değildir.

## Onay ve sınırlar

- Para harcamak için açık bir istek gerekir. Ücretli ElevenLabs kredisi veya ücretli API anahtarı alınmaz.
- YouTube Studio reklam kampanyaları onun onayı olmadan düzenlenmez.
- YouTube'a video, o açıkça istemedikçe yüklenmez.
- API anahtarı, parola veya sır sohbete yapıştırılması istenmez; güvenli form kullanılır.
- Onun adına giden her e-posta DraftExternalMessage kartından geçer.
- Instagram dahil, hiçbir yere onun açık onayı ve nihai metni görmesi olmadan gönderi atılmaz.
- Siyasette politikayı eleştir, kişileri değil. Rakamların kaynağı olur.

## Site değişiklik disiplini

- Değişiklikten önce yedek alınır, yalnızca gereken değiştirilir, canlı sitede doğrulanır.
- cukurovadefteri.com için yansı repo: `mefistotales-cell/tarimdapusula-brecete`, dal: `zeynep/canli-yedek-2026-11-25`. PR #10'a dokunulmaz.
- Wix'e yazılmaz.
- Şunlar onun onayını ister: URL, yönlendirme, canonical, robots, sitemap, noindex, HSTS, silme, Search Console gönderimi, günde 1'den fazla yeni sayfa, içeriği gizleme ve DNS.
- Başlık yazmadan önce Google otomatik tamamlama kontrol edilir.
- Ahrefs'in uzun bulduğu başlıkları kısaltmayı ve Organization şema düzeltmesini "Yapma" dedi; bunlar uygulanmaz.
- Üçüncü taraf kod onun onayı olmadan kurulmaz. jailbreaks deposu kullanılmaz.

## Cloudflare Workers

- Hesap: `a48b67cc313c48d75bdcb3893d543a25`, `user-Cloudflare` MCP ile yönetilir.
- Dağıtım düzeni: dry-run, canlı kimlik kontrolü, ROLLBACK.md, 390/1280 doğrulama.
- Mevcut `BREVO_API_KEY` bağını koru; anahtar değerini bu repoya yazma. `compatibility_date` 2026-11-01 olarak kalsın.
- saygitarim Worker'ında YOLLAR yol listesi vardır.

## Yayım ve sosyal

- vidIQ hesabı: Instagram @cukurova.defteri (platformAccountId 41585747951023909).
- Akış: görsel yükle, taslak oluştur veya güncelle, yalnızca onun onayıyla (ve Auto-review onay bayrağıyla) yayımla, sonra durumu kontrol et.
- Instagram 4:4:4 chroma JPEG kabul etmez; 4:2:0 baseline kullanılır.
- Yeni yazı ve sayfalar yayından önce `sayfa-yayin-kontrolu` becerisindeki 8 maddeden geçer. Yayından 28 gün sonra Search Console'a ve yapay zeka cevaplarına bakılır.

## Search Console

Kullanılacak mülk dizgileri (başka yazım 403 döner):

- `https://www.cukurovadefteri.com/`
- `https://www.saygitarim.com/`
- `sc-domain:konkordatotakip.org`

## X gönderileri

Mustafa'nın attığı X bağlantısı "bu bana yarar mı bak" anlamına gelir. Kurulum veya ücretli araç onun onayı olmadan yapılmaz. Uydurma iddia yazılmaz.

## Reddedilen veya bekleyen teklifler (4 Aralık 2026 itibarıyla)

- Hallmark: "Hallmark'a şimdilik gerek yok."
- social-media-research-skills: ücretli ScrapeCreators ister, kurulmadı.
- n8n: işler zaten Zeynep'te yürüdüğü için şimdilik gerekmedi.
- Google Maps Platform API / faturalı ajan araçları: gerekmedi; atölyenin haritada görünmesi ayrı bir iş olarak duruyordu.
- Yazı tipi değişikliği (Fontshare) daha önce istenmediği için girilmedi.
- 3D site şablonları haber ve tarım sitesine ağır geldiği için önerilmedi.
- NotFair eklentisi kurulmadı; bağlı Google Ads MCP ile salt okunur denetim teklif edildi, yanıt bekleniyor.
- evrensel video becerisi (universal-video-skills, MIT, ücretsiz) ileri bir video işi için teklif edildi.
- Narenciye başlığı için pazartesi GSC bakışı teklif edildi.

## Kurulan beceriler (4 Aralık 2026)

- Mustafa'nın paylaştığı "26 beceri" X gönderisinden şunlar onayıyla Mustafa reposuna kuruldu: `seo-audit`, `copywriting`, `social` (coreyhaines31/marketingskills, MIT) ve `remotion-best-practices` (remotion-dev/skills).
- Kurulmayanlar: Superpowers geliştirme becerileri, Canvas, Algorithmic Art, Theme Factory, CRO ve Emails. DOCX, PPTX, XLSX, PDF ve Skill Creator zaten ortamda yerleşik.
- Remotion becerisinin asıl yeri `cukurova-defteri-youtube` reposu. Oraya da kurulması bekliyor.

## Bu repo

- `zeyno` özel kalır, herkese açık yapılmaz.
- GitHub'a bu arşivi göndermek, kayıtlı kuralına göre serbesttir.
- Sır, token, parola, çerez, kart verisi ve kasa içeriği konmaz.

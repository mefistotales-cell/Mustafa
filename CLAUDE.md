# Bu repoda çalışırken

Bu repo, Mustafa Saygı'nın Çukurova Defteri YouTube kanalı (@cukurovadefteri) için prompt kütüphanesi ve analiz araçlarıdır. Asistanın adı Zeynep; Mustafa ona böyle hitap eder.

`zeyno/` klasörü Zeynep'in bellek arşividir (kaynak: `mefistotales-cell/zeyno`, 4 Aralık 2026). Bilgi ve kural gerektiğinde önce oraya bak. Arşivdeki kayıtlar tarihlidir: sayılar (izlenme, abone, bütçe) o günün durumudur, güncel diye sunma.

## Her zaman geçerli

- Türkçe her yanıt ve içerik `insanca` becerisinin kurallarıyla yazılır: -maktadır yığını yok, üçleme yok, uzun tire yok, dolgu giriş ve kapanış yok, uydurma bilgi yok.
- Onay olmadan yapılmayanlar (`zeyno/kurallar.md`, "Onay ve sınırlar"): para harcamak, ücretli API veya kredi almak, YouTube'a video yüklemek, YouTube Studio reklamlarını değiştirmek, Instagram dahil herhangi bir yere gönderi atmak, üçüncü taraf kod kurmak.
- API anahtarı, parola veya token sohbete yapıştırılması istenmez, repoya da yazılmaz. YouTube anahtarı ortamın ağ gizli anahtarı olarak kaydedilir (README).
- Siyasi içerikte politika eleştirilir, kişiler eleştirilmez. Her rakamın kaynağı olur.

## Hangi durumda neye bakılır

| Durum | Kullan |
| --- | --- |
| Kanal hakkında bağlam, seri, bölüm, ses kimliği | `zeyno/workstreams/cukurova-defteri-youtube.md`, `prompts/00-kanal-kimligi.md` |
| Promptların başına kanal kimliği | `prompts/00-kanal-kimligi.md` |
| Türkçe metin yazma veya düzeltme (başlık, açıklama, senaryo, yorum yanıtı) | `insanca` becerisi; sayısal denetim için `zeyno/skills/insanca/scripts/olcum.py` |
| Başlık ve SEO (prompt 03, 06) | Önce Google otomatik tamamlamaya bak, insanların en çok yazdığı biçimi seç (`zeyno/workstreams/cukurovadefteri-com-seo.md`) |
| Shorts ve dağıtım (prompt 07, 10), Instagram Reels açıklaması | `instagram-reels-aciklama` becerisi: ilk 125 karakter, en fazla 5 hashtag. Yayın yalnızca Mustafa'nın onayıyla |
| cukurovadefteri.com için yeni sayfa veya yazı | `sayfa-yayin-kontrolu` becerisi (8 madde) ve `zeyno/kurallar.md` "Site değişiklik disiplini" |
| Site, Cloudflare, Search Console işleri | `zeyno/kurallar.md`; siteye Mustafa'nın sözü olmadan bir şey yüklenmez, yalnızca tarama ve kontrol |
| Kişi ve kurum (Ayşegül, MZA Kuru Buket Atölyesi vb.) | `zeyno/kisiler-kurumlar/` |
| Site SEO denetimi (cukurovadefteri.com, saygitarim.com, konkordatotakip.org) | `seo-audit`; yalnızca tarama ve rapor, düzeltme önerileri onaya gider |
| Başlık, sayfa metni, kanal açıklaması | `copywriting`, ardından `insanca` |
| Sosyal medya planı, Reels ve Shorts metni | `social`, ardından `insanca` ve `instagram-reels-aciklama` |
| Gerçekçi görsel (haber görseli, küçük resim arka planı) | `gercekci-gorsel` becerisi ve `prompts/11-gercekci-gorsel.md`; haberde "Temsili görsel" etiketi, gerçek kişi ve marka yok, ücretli üretim onayla |
| Afiş, küçük resim yazısı, infografik, logo görseli | `gpt-image-2-style-library` (546 örnek vaka, `scripts/vaka.py` ile aranır) |
| Remotion ile video, haftalık fiyat Shorts'u | `remotion-best-practices` |
| Daha önce reddedilen araç veya teklif | `zeyno/kurallar.md` "Reddedilen veya bekleyen teklifler"; aynı şeyi yeniden önerme |

Beceriler `.claude/skills/` altındadır ve Skill aracıyla adlarıyla çağrılır. `insanca`, `instagram-reels-aciklama` ve `sayfa-yayin-kontrolu` `zeyno/skills/` klasörüne bağlantıdır. Dış kaynaklı olanlar (4 Aralık 2026, Mustafa'nın onayıyla kuruldu):

- `seo-audit`, `copywriting`, `social`: `coreyhaines31/marketingskills` (commit 68882ca, MIT). Bağlam için `.claude/product-marketing.md` dosyasını okurlar.
- `remotion-best-practices`: `remotion-dev/skills` (commit 10b5cd0). Bu beceri diğer Remotion becerilerini de kapsar.
- `gpt-image-2-style-library`: `freestylefly/awesome-gpt-image-2` (commit 0999cbf, MIT). Örnek görsel ve kurulum betikleri alınmadı.
- `gercekci-gorsel`: Kendi becerimiz. Yöntemi ve `references/` dosyaları `olegspiridonovdev-spec/photoreal-image-skill` (commit 69b61b7, MIT) kaynağından. Görsel üreten `generate.sh` betiği ücretli API kullandığı için alınmadı.

Dış beceriler İngilizce pazarlama dili için yazıldı. Türkçe çıktı her zaman `insanca` ve otomatik tamamlama kontrolünden geçer. Bu beceriler bir aracı ücretli kullanmayı önerirse (Firecrawl gibi) önce Mustafa'ya sorulur.

## Arşivi güncellemek

`zeyno/` asıl arşivin kopyasıdır. Yeni bir kalıcı karar çıkarsa onu `zeyno/kurallar.md` dosyasına tarihiyle ekle. Asıl repo `mefistotales-cell/zeyno` ile arada fark oluşursa bunu Mustafa'ya söyle. Arşivdeki tek bilinçli değişiklik: `instagram-reels-aciklama/SKILL.md` içindeki betik yolu bu repoya göre düzeltildi.

---
name: gercekci-gorsel
description: >-
  Fotoğraf gibi görünen, yapay zeka çizimi gibi durmayan görsel için prompt
  yaz. "gerçekçi resim", "gerçekçi görsel", "fotoğraf gibi", "haber görseli",
  "temsili görsel", "küçük resim arka planı", "photorealistic", "realistic
  photo" istendiğinde ya da Çukurova Defteri için tarla, bahçe, hal, çiftçi,
  hayvan görseli gerektiğinde KULLAN. Afiş, logo, infografik ve çizim için
  gpt-image-2-style-library becerisini kullan.
---

# Gerçekçi görsel

Bu beceri, fotoğraf gibi görünen görsel için prompt yazar. Hazır promptlar ve kanal örnekleri `prompts/11-gercekci-gorsel.md` dosyasında. Yöntem, MIT lisanslı photoreal-image becerisinden alındı (olegspiridonovdev-spec/photoreal-image-skill, commit 69b61b7). Asıl metni `references/photoreal-skill.md` dosyasında.

## Kurallar (Çukurova Defteri)

- Haberde kullanılan görsel "Temsili görsel" diye etiketlenir, gerçek fotoğraf gibi sunulmaz.
- Gerçek kişi, siyasetçi, kurum logosu ya da ürün markası üretilmez. Türü yazılır: "unbranded tractor", "unlabeled crate".
- Görsel üretmek ücretli API ister. Mustafa açıkça onay vermeden ücretli anahtar ya da kredi alınmaz, üretim yapılmaz. Varsayılan teslim, kopyalanmaya hazır prompttur. Görseli Mustafa kendi hesabından üretir.
- Haberin geçtiği yer neresiyse (Mersin, Adana, Tarsus) o yerin gerçekte orada bulunacak eşyaları yazılır. Uydurma tabela ve okunabilir yazı konmaz.

## İş akışı

1. **Konuyu belirle.** Konu belirsizse tek bir soru sor. Geri kalanını makul seçimlerle doldur, varsayımları sonda tek satırda söyle.
2. **Hazır prompt var mı bak.** `prompts/11-gercekci-gorsel.md` dosyasındaki 11.1-11.5 promptlarından biri uyuyorsa onu uyarla.
3. **Görünümü seç.** `references/looks.md` dosyasından bir ön ayar ya da gelenek seç (kırsal belgesel, gece röportajı). Bu seçim ışığı, kamerayı ve rengi birlikte belirler.
4. **Promptu 10 blokla yaz.** Bloklar `references/photoreal-skill.md` dosyasındaki "The Prompt Contract" bölümünde: çerçeve, an, ışık, kamera, kompozisyon, ortam, malzeme ya da kişi, kusurlar, tek ayrıntı, renk ve yasak listesi. Prompt İngilizce, 250-400 kelime olur. An, kusurlar (en az beş) ve tek ayrıntı blokları hiçbir zaman atlanmaz. Kelime dağarcığı ve tam bir örnek için `references/craft.md` dosyasına bak.
5. **Teslim et.** Kopyalanmaya hazır promptu tek kod bloğunda ver. Altına şunları ekle: önerilen oran (haber 16:9, Shorts 9:16, Instagram 4:5), önerilen model ve tek satır varsayım.
6. **Sonuç gelirse değerlendir.** Mustafa üretilen görseli gösterirse `references/critique.md` ölçütleriyle puanla. En kötü tek sorunu düzelt, promptu baştan yazma.

## Model önerisi

- Ten, kumaş, toprak ve eskimiş yüzey için Nano Banana Pro (Gemini 3 Pro Image), en az 2K.
- Görselde okunması gereken yazı varsa GPT Image 2.
- Ucuz "flash" ya da eski modellerde (gpt-image-1, DALL-E 3) yüzler mumdan gibi çıkar. Çizgi film gibi bir sonuç gelirse önce modeli kontrol et.

Bu karşılaştırma kaynağın 23 Temmuz 2026 tarihli denemesine dayanıyor. Modeller değişebilir.

## Kaçınılacaklar

- "photorealistic, 8k, ultra detailed, masterpiece" gibi sıfat yığını. Yerine ışık, an ve kusur yaz.
- Çelişen ışık, örneğin "golden hour" ile "overcast" bir arada.
- Her şeyi ıslak zemin, her ışık huzmesinde toz, turuncu-turkuaz renk ayarı gibi yapay zeka klişeleri.
- Eylem yazmak. "Limon topluyor" yerine o eylemin yarım saniyesini yaz.

Afiş, küçük resim yazısı, infografik ya da logo gibi fotoğraf olmayan işler için `gpt-image-2-style-library` becerisini kullan. Orada 546 örnek vaka ve şablon var.

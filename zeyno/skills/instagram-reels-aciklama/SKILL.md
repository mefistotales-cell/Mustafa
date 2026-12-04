---
name: instagram-reels-aciklama
description: >-
  Instagram Reels veya gönderi açıklamasını yayından önce denetle: akış
  önizlemesi (ilk 125 karakter), 5 hashtag tavanı, 2200 sınırı, görünmez
  karakter, uzun tire ve Türkçe yapay zeka izleri. Açıklama yazarken veya bir
  şeyi Instagram'a koymadan önce kullan.
---
# instagram-reels-aciklama

Her Instagram gönderisinden veya Reel'den önce, yapıştırılacak açıklama
metnini skill klasöründeki `ig_aciklama_kontrol.py` denetleyicisine ver. Canlı bir gönderiyi bu skill
kendiliğinden düzenlemez.

```bash
python3 /home/box/agent-data/workflows/instagram-reels-aciklama/ig_aciklama_kontrol.py aciklama.txt
python3 /home/box/agent-data/workflows/instagram-reels-aciklama/ig_aciklama_kontrol.py aciklama.txt --kesit 125
python3 /home/box/agent-data/workflows/instagram-reels-aciklama/ig_aciklama_kontrol.py -    # standart girdi
```

Betik, açıklamayı akışın kestiği yerden basar: yaklaşık ilk 125 karakter
bir kutuda, gerisi "... devamı" ardında. Başka bir şeye bakmadan önce o
kutuyu oku. 125 sayısı yaklaşımdır; gerçek kesim cihaza, puntoya ve satır
sonlarına göre kayar. Satır sonları da sayıya dahildir.

Betik ve akış önizlemesi, Jake Schincariol'un MIT lisanslı
instagram-agent-skill paketindeki `ig-caption` denetleyicisinden
uyarlanmıştır. Türkçe etiketler, uzun tire ve insanca kalıpları bu
uyarlamaya aittir.

## Bu açıklamanın işi ne?

Bunu atlamak metni bozar.

**İş A: video zaten yakalamıştır.** Reel'in ilk iki saniyesinde söz ve
ekran yazısı bir kanca taşır. Açıklama ikinci bir kanca değildir ve
videoyla yarışırsa ikisini de zayıflatır. İşi, tek bir çağrı, o çağrıyı
anlamlı kılan bağlam ve insanların arayacağı kelimelerdir.

**İş B: açıklamanın kendisi içeriktir.** Tek fotoğraf, kapak görseli,
karusel. Burada ilk satır kancadır: somut, kısa, yan cümlede değil bir
vuruşta kesilmiş.

Hangisini yazdığını söyle. Reel'in kancası sağlamsa A yaz ve nedenini belirt.

## Biçim

```
İlk satır   Akışta görünen ~125 karakter. İş A: bağlam veya düz cümle.
            İş B: kanca.
            Selamla, hashtag ile veya emoji ile açma.
Gövde       Kısa paragraflar, aralarında bir boş satır. Arama kelimeleri
            burada, normal bir cümlenin içinde durur.
Çağrı       Varsa bir tane. İki çağrı, hiç çağrı yok demektir.
Hashtag     En fazla beş, en altta kendi satırında; ya da hiç.
```

Üst sınır 2.200 karakterdir ve neredeyse hiçbir metin 2.200 istemez.

## Hashtag tavanı: beş

Instagram, gönderi veya Reel başına en fazla 5 hashtag kabul eder.
18 Aralık 2025'te tavan 30'dan 5'e indi. Kullanıcıya dönük kural, Yardım
Merkezi'ndedir:

- https://help.instagram.com/351460621611097
  ("You can use up to 5 tags on a post. If you include more than 5 tags
  on a single photo/video, your comment won't post.")
- Duyuru: Instagram @creators, 18 Aralık 2025; aktaran Social Media Today,
  aynı gün.

Meta'nın geliştirici belgesi (IG User Media) bir süre daha "30 hashtags"
diyebilir. API bir gönderiyi yine de kabul etse bile bu skill 5'i esas
alır: beşinciden sonrası kural gereği sayılmaz ve blok eski usul görünür.

`#viral`, `#fyp`, `#keşfet`, `#explorepage`, `#foryou` hiçbir şeyi
tanımlamaz; kes. Beşi konuya ve dizi/kanal adına harca.

`#4` veya `#3` gibi yalnız rakamdan oluşan yazımlar da etiket sayılabilir.
"Sofradan Tarlaya #4" demek bir slot yer. Bölüm numarasını "4. bölüm"
diye yaz, başına `#` koyma.

Hashtag artık bir erişim kolu değildir; konu etiketidir. Aramada asıl
işe yarayan, açıklama gövdesindeki düz kelimelerdir.

## Denetleyicinin baktığı şeyler

| Kontrol | FAIL | WARN |
| --- | --- | --- |
| Uzunluk | 2.200 karakteri aşmak | — |
| İlk satır | Boş satır, `#` veya `@` ile açılış | İlk satır 125'ten uzun, kesim cümle ortasında |
| Hashtag | 5'ten fazla (Unicode etiketler ve `#4` dahil) | Dolgu etiket, veya tavanda dolgu |
| Etiket yeri | — | Görünen dilimde hashtag |
| Görünmez karakter | Sıfır genişlik boşluk, birleştirici, BOM, kesilmeyen boşluk, yumuşak tire | — |
| Uzun tire | Em dash, en dash, `--` | Satır başı konuşma çizgisi (anlatıda kalabilir) |
| -maktadır | Sosyal medya açıklamasında bu kip | — |
| Jenerik açılış | "Merhaba arkadaşlar", "Bu videoda", "Bu reels'te", "Günümüzde", "Hoş geldiniz", "stop scrolling" | — |
| İnsanca dolgu | — | "Sonuç olarak", "Peki ya siz", "Dürüst olmak gerekirse", "sadece X değil, aynı zamanda Y" |
| Bağlantı | — | Açıklamadaki URL (Instagram'da tıklanmaz) |

FAIL olan her şeyi düzelt. WARN'ı sessizce geçme; tek tek karar ver.
Karar `DÜZELT`, `GÖZDEN GEÇİR` veya `HAZIR` olur. `HAZIR` değilse betik
çıkış kodu 1 döner.

İlk cümle kutuda bütün duruyorsa, ilk satırın 125'ten uzun olması tek
başına gövdeyi yeniden yazmayı gerektirmez. "Bu bahçeyi kim ekecek?" gibi
içeriğe bağlı bir soru, "Bu videoda" kalıbı değildir; karıştırma.

## Türkçe ve olgu

Açıklama Türkçeyse doğal, kısa ve somut yaz. Kaynakta olmayan sayı, tarih,
ad, kurum veya neden-sonuç ekleme. Yapay zeka bildirimi, kurgu uyarısı ve
kaynak cümlesi varsa onları koru; süsleme diye silme.

Uzun tire (—, –) ve `--` kullanma. Virgül, nokta veya kısa tire yeter.

İngilizce `caption.py` yalnızca ASCII etiket sayar ve `#çiftçi` gibi
Türkçe etiketleri kaçırır. Bu denetleyici Unicode `\w` ile sayar; Türkçe
karakterli etiketleri de tavanın içinde tutar.

## Döngü

1. İş A mı B mi, söyle.
2. Taslağı yaz. Olgu ekleme.
3. `python3 /home/box/agent-data/workflows/instagram-reels-aciklama/ig_aciklama_kontrol.py taslak.txt` çalıştır.
4. Her FAIL'i düzelt. Her WARN için açık karar ver.
5. Yapıştırılmaya hazır bloğu ve kısa fişi ver. Hiçbir şeyi yayımlama;
   kullanıcı (veya ayrı bir yayımlama adımı) yapıştırır.

```
AÇIKLAMA HAZIR
iş:         A, kanca videoda
görünen:    ilk cümle kutuda bütün
hashtag:    5, katlamanın altında
linter:     HAZIR  (veya GÖZDEN GEÇİR + alınan karar)
```

Yayımlanmış bir gönderinin açıklamasını bu skill değiştirmez. Kullanıcı
açıkça "canlı metni düzelt" demedikçe eski gönderiye dokunma; yalnız
raporla.

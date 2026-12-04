# 11 Gerçekçi Görsel

Fotoğraf gibi görünen görsel üretmek için promptlar. Haber görseli, küçük resim arka planı ve Shorts karesi için kullanılır. Görsel modellerine İngilizce prompt daha iyi sonuç verdiği için promptlar İngilizce yazıldı. Köşeli parantezli yerleri doldur.

Kurallar ve şablon, GitHub'da 4 Aralık 2026'da yapılan taramadan derlendi (kaynaklar en altta).

## Önce bunlar

- **Haberde etiket:** Üretilen görsel haberde "Temsili görsel" diye etiketlenir. Gerçek bir olayın fotoğrafı gibi sunulmaz.
- **Gerçek kişi ve marka yok:** Gerçek bir kişinin yüzü, bakan veya kurum logosu, ürün markası üretilmez. "Markasız traktör", "etiketsiz kasa" gibi tür yazılır.
- **Ücret:** Görsel modelleri API üzerinden ücretli. Ücretli anahtar ya da kredi Mustafa'nın onayı olmadan alınmaz. Onay yoksa prompt hazırlanır, üretimi Mustafa kendi hesabından yapar.
- **Model seçimi:** Kaynaklardaki karşılaştırmaya göre ten, kumaş ve eskimiş yüzeyde en gerçekçi sonucu Nano Banana Pro (Gemini 3 Pro Image) veriyor. Görselde okunması gereken yazı varsa GPT Image 2 daha iyi. Ucuz "flash" modellerde yüzler mumdan gibi çıkıyor.

## Gerçekçiliği ne sağlıyor

Taranan repoların hepsinde aynı ders tekrar ediyor: "photorealistic, 8k, ultra detailed" gibi sıfatlar işe yaramıyor. Gerçekçiliği somut ayrıntı getiriyor:

1. **An:** "Limon topluyor" değil, "dalı bırakmış, eli hâlâ kasanın kenarında". Eylemin kendisi değil, bir saniyesi.
2. **Işık:** Saat, mevsim ve hava tek bir fiziksel durum olarak yazılır. Işığın nereden geldiği ve ne yaptığı söylenir. Birbiriyle çelişen ışık yazılmaz ("altın saat" ile "kapalı hava" bir arada olmaz).
3. **Kamera:** Yükseklik, uzaklık, açı, objektif ve diyafram. Belgesel için 35mm, portre için 50-85mm, ürün ve doku için 100mm makro.
4. **Ortam:** O yerde gerçekten bulunacak eşyalar, ön, orta ve arka planda. Fotoğrafa hiçbir şey katmayan en az bir nesne de konur, çünkü gerçek fotoğrafta hep böyle bir şey vardır.
5. **Kusurlar:** En az beş somut kusur yazılır: toz, çatlak tırnak, solmuş kumaş, objektifte hafif parlama, film greni. Bu yazılmazsa görsel bilgisayar çizimi gibi parlak çıkar.
6. **Tek bir ayrıntı:** Kareyi başka karelerden ayıran küçük ve biraz tuhaf bir şey. Örneğin kasanın üstüne bırakılmış bir çay bardağı.
7. **Renk ve kayıt:** Birkaç gerçek ton ve bir film tipi ya da belgesel geleneği. Sonda yasak listesi yazılır.

## Şablon

```text
Documentary photograph of [subject] [doing one specific thing] in [exact place],
camera at [height], [distance] away, [angle].

Moment: [what just happened and what is about to happen; the half-second, not the activity].

Light: [hour], [season], [weather]. Key light from [source and direction],
[soft/hard], fill [ratio, e.g. 2:1]. The light [what it does in this frame].

Camera: [35mm / 50mm / 85mm / 100mm macro] lens at f/[2.8-8], focus on [plane],
falling off toward [background]. [shutter speed if something moves].

Composition: foreground [object], midground [subject], background [object].
Subject fills about [a third] of the frame. Nothing tangent to the frame edge.

Environment: [3-5 real objects that belong there], plus one irrelevant object: [object].

Subject truth: [clothes: fabric, fit, wear], [hands], [gaze and at what],
[weight on which leg]. (No person: [materials, age, how light falls on them].)

Imperfections: [5+ flaws: dust, scratches, faded fabric, mud, uneven skin,
slight lens flare, sensor noise in shadows].

One detail: [one small, specific, slightly odd fact].

Palette: [relationship, e.g. near-monochrome olive with one saturated yellow],
[film stock, e.g. Kodak Portra 400 / Fuji Superia], [tradition: rural documentary].

Avoid: CGI look, plastic or waxy skin, beauty retouching, over-sharpening,
HDR halos, artificial symmetry, malformed hands, logos, watermark, text.
```

## Çukurova Defteri için hazır promptlar

### 11.1 Dalda kalan limon (haber görseli, 16:9)

```text
Documentary photograph of a lemon orchard in Mersin in late November where the
harvest was never picked. Camera at chest height, 3 meters from the nearest tree,
looking slightly down the row.

Moment: a few overripe lemons have just dropped; one is still rolling to a stop
in the dry grass between rows.

Light: late afternoon, autumn, thin high clouds. Low sun from camera-left,
soft, key-to-fill about 2:1. The light picks out the yellow fruit and leaves
the shaded interior of the trees dark.

Camera: 35mm lens at f/5.6, focus on the lowest heavy branch, rows behind
softening gradually. 1/250s.

Composition: foreground fallen lemons, some split and molding; midground a tree
with branches bent under fruit; background the next rows fading out.
Tree fills about half the frame height.

Environment: stacked empty plastic harvest crates without labels at the end of
the row, a coiled black drip irrigation hose, weeds, a rusted water tap, and one
irrelevant object: a faded plastic chair lying on its side.

Materials: waxy lemon skin with pitting and brown scale spots, dusty dark-green
leaves with leaf-miner trails, cracked dry soil, sun-bleached crates.

Imperfections: grey mold on split fruit, dust on leaves, a broken branch,
uneven crate stack, slight veiling flare from the low sun, fine grain in shadows.

One detail: a single crate half full of picked lemons, abandoned mid-row.

Palette: olive greens and dusty ochre with one saturated lemon yellow,
Kodak Portra 400, rural documentary photography.

Avoid: CGI look, oversaturation, perfect fruit, symmetrical rows, HDR halos,
logos, watermark, text.
```

### 11.2 Hal sabahı (haber görseli, 16:9)

```text
Documentary photograph of a wholesale produce market (hal) in Adana before dawn.
Camera at eye level, 5 meters from a loading bay, three-quarter angle.

Moment: a pallet of vegetable crates has just been set down by a forklift; the
forks are still lowering.

Light: 5:30 in the morning, winter, dry. Mixed light: cold white LED tubes
overhead and warm sodium lamps outside the bay, key-to-fill about 4:1.
The warm and cold light meet on the crates.

Camera: 35mm lens at f/2.8, focus on the front crate, people in the background
soft. 1/60s, slight motion blur on a passing hand truck.

Composition: foreground stacked crates of tomatoes and peppers; midground two
traders in work jackets talking over a clipboard; background a parked truck
with its rear doors open.

Environment: handwritten cardboard price signs (unreadable), a hand truck,
crushed leaves on wet concrete, a scale, and one irrelevant object:
a thermos with a dented lid on a crate.

Subject truth: worn padded jackets, knit caps, fingerless gloves, faces not
toward camera, breath slightly visible in cold air.

Imperfections: squashed tomatoes on the floor, water puddles with dirt,
scuffed crates, flicker banding from LEDs, sensor noise in shadows.

One detail: a string of prayer beads hanging from the forklift mirror.

Palette: cool cyan-white against warm amber, with tomato red as the only
saturated color, Fuji Superia 800, night reportage.

Avoid: CGI look, clean staged market, smiling at camera, readable brand names,
logos, watermark, text.
```

### 11.3 Çiftçinin elleri (küçük resim veya Shorts arka planı, 9:16)

```text
Close documentary photograph of a farmer's hands holding a handful of soil
over a ploughed field in Çukurova. Camera at waist height, 60 cm away, slightly
from above.

Moment: soil is just starting to fall between the fingers.

Light: early morning, early spring, clear. Low sun from behind camera-right,
warm, key-to-fill 3:1. Backlight catches the falling grains.

Camera: 100mm macro lens at f/8, focus on the knuckles and soil, field behind
blurred to soft brown and green. 1/500s to freeze the falling soil.

Composition: hands fill the lower two-thirds of the frame, empty sky-and-field
space above for a title. Hands slightly off-center.

Materials: deep creases with soil in them, a cracked thumbnail, sun-darkened
skin with age spots, a worn shirt cuff with frayed threads, dark moist loam
with small stones and a root fragment.

Imperfections: dirt under the nails, a healed scar on one finger, uneven tan
line at the wrist, dust in the air, slight chromatic aberration at the edges.

One detail: a thin gold wedding ring, scratched, half covered with soil.

Palette: earthy browns and warm skin tones with a pale green field,
Kodak Portra 160, agricultural documentary.

Avoid: CGI look, clean manicured hands, plastic skin, oversaturation,
logos, watermark, text.
```

### 11.4 Boş tarla ve traktör (makale görseli, 16:9)

```text
Wide documentary photograph of an unplanted field at the edge of a village in
Adana, with an old tractor parked and unused. Camera at eye level, 30 meters
away, from the dirt road.

Moment: a gust has just lifted dust off the dry field; it is drifting past
the tractor.

Light: midday, late summer, hazy. Hard overhead sun softened by haze,
key-to-fill 2:1. Flat, honest light that shows the dryness.

Camera: 50mm lens at f/8, near-to-far sharp. 1/500s.

Composition: foreground ruts of the dirt road; midground an old unbranded red
tractor with a faded seat; background a line of poplars and low village houses.
Tractor fills about a fifth of the frame, lots of empty field to the left.

Environment: a rusted plough attachment in the weeds, a concrete irrigation
channel with no water, power lines, and one irrelevant object: a blue plastic
bag caught on a fence post.

Materials: oxidized paint, cracked rubber tires, dry cracked clay, yellowed
stubble.

Imperfections: dust haze, rust streaks, a flat tire, uneven horizon heat
shimmer, slight lens vignetting.

One detail: a child's sandal lying on the tractor step.

Palette: near-monochrome dusty beige with one faded red, Kodak Ektar 100,
rural social documentary.

Avoid: CGI look, dramatic sky, HDR, oversaturation, cinematic teal-orange,
logos, watermark, text.
```

### 11.5 Ahırda küçükbaş (hayvancılık haberi, 4:5)

```text
Documentary photograph inside a small village sheep barn in Mersin in winter.
Camera at knee height, 2 meters from the feeding trough.

Moment: one ewe has just lifted her head from the trough and is looking toward
the open door; the others are still eating.

Light: late morning, overcast. Soft daylight through an open wooden door on
camera-right, no artificial light, key-to-fill 4:1. The doorway light falls off
quickly into the dark barn.

Camera: 35mm lens at f/2.8, focus on the ewe's eye, the rest of the flock
falling into shadow. 1/125s.

Composition: foreground straw and a metal trough; midground the ewe in the door
light; background dark barn with other sheep as shapes.

Environment: a hanging bag of feed with no label, a water bucket, rough
whitewashed stone walls, and one irrelevant object: an old radio on a shelf.

Materials: dirty matted wool with straw caught in it, wet nose, scratched
galvanized metal, damp straw.

Imperfections: mud on the legs, a torn ear tag without readable numbers, dust
in the doorway light, uneven whitewash, grain in the shadows.

One detail: a single red thread tied around one sheep's neck.

Palette: warm straw browns and grey stone, Kodak Tri-X look with slight warm
tone, rural documentary.

Avoid: CGI look, cute cartoon animals, clean fluffy wool, HDR, logos,
watermark, text.
```

## Sonuç kötü çıkarsa

Taranan beceriden gelen yöntem:

1. Aynı promptla iki görsel üret ve ikisine de bak.
2. En kötü tek sorunu bul ve yalnızca onu düzelt. Promptu baştan yazma.
3. Görsel çizgi film gibiyse sorun genelde modeldedir. Ucuz modelde çalışıyorsan önce modeli değiştir.
4. Ten ve kumaş için en az 2K çözünürlük kullan.

## Kaynaklar

Yalnızca açık lisanslı repolar alındı. Lisansı belirsiz olanlar ("NOASSERTION") yıldızı yüksek olsa da kullanılmadı: YouMind-OpenLab/awesome-nano-banana-pro-prompts (13.900 yıldız), YouMind-OpenLab/awesome-gpt-image-2 (10.300) ve jamez-bondos/awesome-gpt4o-images (8.200).

| Repo | Yıldız | Lisans | Ne alındı |
| --- | --- | --- | --- |
| [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | 36.400 | MIT | 530'dan fazla örnek, 78'i "Photography & Realism" kategorisinde. Sıradan anı yakalama, film greni ve yasak listesi kalıbı |
| [Evolink-AI/awesome-gpt-image-2-API-Prompts](https://github.com/Evolink-AI/awesome-gpt-image-2-API-Prompts) | 17.400 | CC0 | Portre, yemek ve ürün fotoğrafı örnekleri. Türkçe README'si de var |
| [ZeroLu/awesome-nanobanana-pro](https://github.com/ZeroLu/awesome-nanobanana-pro) | 10.400 | MIT | "Photorealism & Aesthetics" bölümünde 17 örnek |
| [wuyoscar/GPT-Image2-Skill](https://github.com/wuyoscar/GPT-Image2-Skill) | 6.300 | MIT | Prompt galerisi ve beceri (incelenmedi, listeye eklendi) |
| [olegspiridonovdev-spec/photoreal-image-skill](https://github.com/olegspiridonovdev-spec/photoreal-image-skill) | 8 | MIT | 10 bloklu prompt yapısı, objektif tablosu, model karşılaştırması. Yıldızı az ama kuralların en derli toplu hali burada |
| [keng1304/awesome-ai-visual-realism-prompts](https://github.com/keng1304/awesome-ai-visual-realism-prompts) | 5 | MIT | Portre, ürün ve günlük hayat şablonları |

Örnek promptlar repolarda X kullanıcılarına atıfla duruyor. Uzun örnekleri buraya kopyalamadım. Bağlantıdan açılıp kategori adıyla bulunabilirler.

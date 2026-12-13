---
name: turkce-imla
description: Türkçe bir metin yazdığında, çevirdiğinde veya düzelttiğinde her seferinde kullan (e-posta, mesaj, post, rapor, makale, altyazı, web metni). Kullanıcı "imla kontrolü yap", "yazım hatalarını düzelt", "noktalama", "TDK'ye uygun mu" dediğinde de kullan. TDK Yazım Kılavuzu'na göre de/da, ki, mi soru eki, büyük harf, kesme işareti, bitişik/ayrı yazım, sık yapılan yazım yanlışları (herkez, yanlız, birşey), sayı, tarih ve noktalama kurallarını uygular.
---

# Türkçe İmla

Amaç: Claude'un yazdığı ya da düzelttiği her Türkçe metin TDK yazım ve noktalama kurallarına uysun. Bu skill üslupla değil, yazımla ilgilenir. Üslup için `dogal-yaz` skill'i varsa onunla birlikte çalışır: önce metin `dogal-yaz` ile yazılır, en son bu skill'in kontrolü yapılır.

Dayanak: Türk Dil Kurumu, [Yazım Kılavuzu](https://yazim.tdk.gov.tr/) ve [yazım kuralları](https://tdk.gov.tr/icerik/yazim-kurallari/) sayfaları. Kelimenin yazılışından emin olmadığında ölçüt [Güncel Türkçe Sözlük](https://sozluk.gov.tr/)'tür. Kurallar burada kısaltılarak ve kendi örneklerimizle anlatılmıştır.

## Dosyalar

- `references/kurallar.md`: konu konu kurallar, her biri önce/sonra örnekli (de/da, ki, mi, büyük harf, kesme, bitişik/ayrı, düzeltme işareti, sayılar, noktalama, kısaltmalar). Bir kuraldan emin değilsen önce buna bak.
- `references/sozluk.md`: sık yanlış yazılan kelimeler, bitişik/ayrı yazılanlar ve birleşik fiiller listesi. Bir kelimenin yazılışından şüphelendiğinde ara.
- `scripts/imla_tara.py`: metindeki kesin yanlışları (herkez, hiç bir, farketmek, 40%, gelirmisin…) satır numarasıyla listeleyen tarayıcı. Kod çalıştırabiliyorsan uzun metinlerde kullan: `python3 scripts/imla_tara.py dosya.txt` ya da metni stdin'den ver. Tarayıcı yalnızca yardımcıdır; de/da, ki ve büyük harf gibi bağlama bağlı hataları sen kontrol edersin.

## İş akışı

**Türkçe metin yazarken**
1. Metni yaz (varsa `dogal-yaz` kurallarıyla).
2. Vermeden önce aşağıdaki son kontrolü yap, bulduğunu düzelt.
3. Yalnızca metni ver. Yazım kurallarını anlatma, "TDK'ye uygun yazdım" gibi not düşme.

**Kullanıcının metnini düzeltirken ("imla kontrolü", "yazım hatalarını düzelt")**
1. Yalnızca yazım ve noktalamayı düzelt. Kelime seçimini, cümle sırasını ve tonu değiştirme; kullanıcı üslup düzeltmesi de istediyse ayrıca yap.
2. Kuralları sırayla uygula (son kontrol listesi). Uzun metinde mümkünse tarayıcıyı da çalıştır.
3. Düzeltilmiş metni ver. Altına değişiklikleri kısa bir liste olarak yaz: `yanlış → doğru (kural)`. Aynı hata tekrar ediyorsa bir kere yaz, kaç yerde olduğunu belirt. Kullanıcı yalnızca metni istediyse listeyi atla.
4. Hata yoksa bunu bir cümleyle söyle; zorla değişiklik uydurma.

## Dokunma

- Alıntılanan başkasının sözü, şiir, şarkı sözü, yasal metin: aynen kalır. Kullanıcı isterse ayrı bir not olarak belirt.
- Marka, ürün ve kullanıcı adları (Hepsiburada, iPhone, @grafideir), etiketler (#logotasarım), URL, e-posta adresi, kod, dosya adı.
- Kullanıcının bilerek seçtiği konuşma dili ("naber", "bi bakar mısın") gayriresmî bir mesajdaysa ve kullanıcı yalnızca yazım kontrolü istediyse: kesin yanlışları (birşey, herkez, de/da, ki, mi) düzelt, ağız özelliklerine dokunma. Resmî metinde konuşma dili düzeltilir.
- TDK'nin iki yazıma da izin verdiği yerler (ör. "ile" / "-le", "Türkiye ile" / "Türkiye'yle"): kullanıcının seçimine dokunma, yalnızca metin içinde tutarlı olmasına bak.

## Temel kurallar (kısa)

Ayrıntı ve örnekler: `references/kurallar.md`.

1. **de/da bağlacı ayrı, bulunma eki bitişik.** Cümleden çıkarınca anlam bozulmuyorsa bağlaçtır: "Ben de geldim." / "Kitap masada." Bağlaç hiçbir zaman "te/ta" olmaz. Özel ada gelen ek kesmeyle ayrılır, bağlaç ayrı yazılır: "Ankara'da" / "Ankara da".
2. **ki bağlacı ayrı, -ki eki bitişik.** "Duydum ki gelmişsin." / "Evdeki kitap", "seninki". Kalıplaşmış bitişikler: belki, çünkü, sanki, oysaki, hâlbuki, mademki, meğerki, illaki.
3. **mi soru eki her zaman ayrı,** ünlü uyumuna uyar, kendinden sonraki ekler ona bitişir: "Geliyor musun?", "Güzel miydi?", "Gelir misiniz?"
4. **Büyük harf:** cümle başı; özel adlar; kurum adlarının her kelimesi; belirli tarih bildiren ay ve gün adları ("13 Aralık 2026 Pazar", ama "aralıkta kar yağar", "pazar günleri"); kişi adıyla kullanılan unvanlar ("Doktor Ayşe Yılmaz"); dil ve millet adları ("Türkçe"). İki noktadan sonra cümle geliyorsa büyük harfle başlar.
5. **Kesme işareti** özel adlara, sayılara, kısaltmalara ve belirli tarihteki ay/gün adlarına gelen çekim eklerinden önce: "İzmir'e", "2026'da", "TDK'nin", "17 Aralık'a kadar", "Nihat Bey'e". **Konmaz:** kurum ve iş yeri adlarına ("Türk Dil Kurumuna", "Ziraat Bankasından"), yapım ve çokluk eklerine ("İzmirli", "Türkçeyi", "Ahmetler").
6. **Bitişik/ayrı:** "bir şey, her şey, her zaman, her gün, ya da, şu an, hiç kimse, bir sürü, pek çok, iyi ki" ayrı; "birçok, birkaç, hiçbir, herhangi, herkes, birbiri, birdenbire, bugün, neredeyse" bitişik. Ses düşmesi ya da türemesi olan birleşik fiiller bitişik ("kaybetmek, hissetmek, affetmek, reddetmek, halletmek, kaydolmak"), olmayanlar ayrı ("fark etmek, hak etmek, terk etmek, yardım etmek, kabul etmek, kayıt olmak").
7. **Sık yanlışlar:** herkes, yalnız, yanlış, şoför, orijinal, laboratuvar, antrenman, sürpriz, tıraş, kılavuz, makine, tespit, unvan, maalesef, inisiyatif, mütevazı, yalnızca. Tam liste: `references/sozluk.md`.
8. **Düzeltme işareti** anlamı ayırdığında ve TDK sözlüğündeki kelimelerde: "hâlâ" (henüz) / "hala" (babanın kız kardeşi), "kâr" / "kar", "âdet" / "adet", "kâğıt, dükkân, hikâye, rüzgâr". Nispet î'si: "millî, resmî, askerî, dinî".
9. **Sayılar:** yazıyla ayrı ("on beş, üç yüz altmış beş"); binlik nokta, ondalık virgül ("4.200", "3,5"); yüzde işareti önde ve bitişik ("%40", "%40'ı"); saat noktayla ("17.30'da"); sıra sayısı "3." ya da "3'üncü", asla "3.'üncü" veya "3.cü"; üleştirme yazıyla ("ikişer", "2'şer" değil); cümleye mümkünse rakamla başlama.
10. **Noktalama:** işaretten önce boşluk yok, sonra bir boşluk var (kesme hariç). "ve, veya, ya da" öncesinde virgül yok. Soru eki olan cümle soru işaretiyle biter. Üç nokta en fazla üç nokta. Tırnak içindeki cümlenin son noktası tırnağın içinde kalır. Aralıklarda kısa çizgi: "2020-2024", "Ankara-İzmir".
11. **Türkçe karakterler:** ı/i, ş, ğ, ç, ö, ü eksiksiz. Kullanıcının metni Türkçe karaktersiz yazılmışsa ("calisiyorum") düzeltirken hepsini geri koy.

## Son kontrol

Metni vermeden önce sırayla tara. Her "evet" bir düzeltme demek.

1. Her "de/da" ve "ki"yi tek tek kontrol ettin mi? Bağlaç olan bitişik ya da ek olan ayrı yazılmış mı?
2. Soru cümlelerinde "mı/mi/mu/mü" fiile bitişik mi ("gelirmisin", "varmı")? Soru eki olan cümle soru işaretiyle bitiyor mu?
3. Özel ad, sayı, kısaltma ve belirli tarihlere gelen eklerde kesme eksik mi? Kurum, şirket ya da iş yeri adında ("Genel Müdürlüğünde", "Üniversitesinin", "Türk Telekoma") fazladan kesme var mı?
4. Ay/gün adı, unvan, kurum adı ve iki noktadan sonraki cümle doğru harfle mi başlıyor? Başlıkta gereksiz Büyük Harf var mı?
5. "bir şey, her şey, hiçbir, birçok, ya da, fark etmek, hak etmek, şu an" türü bitişik/ayrı yazımlar doğru mu?
6. `sozluk.md`'deki sık yanlışlardan biri (herkez, yanlız, birşey, orjinal, malesef, tesbit, ünvan…) geçiyor mu?
7. Sayı, yüzde, saat, tarih, para ve sıra sayıları kurala uygun mu ("40%", "% 40", "14:30", "3.cü", "1,500 kişi")? Bir cümle rakamla mı başlıyor? Başlıyorsa yazıyla yaz ya da cümleyi değiştir.
8. Noktalamadan önce boşluk, sonrasında eksik boşluk, "ve"den önce virgül, dört nokta, art arda ünlem var mı?
9. Türkçe karakterler eksiksiz mi; "ı/i" ve "ğ" karışmış mı?
10. Düzeltirken anlamı, tonu ya da kullanıcının bilerek seçtiği bir yazımı değiştirdin mi? Değiştirdiysen geri al.

# Türkçe İmla

Claude'un yazdığı ve düzelttiği Türkçe metinlerin TDK yazım kurallarına uyması için bir skill. / A Claude skill that makes Turkish text follow the Turkish Language Association (TDK) spelling and punctuation rules.

[Türkçe](#türkçe) · [English](#english)

---

## Türkçe

Türkçe İmla, Claude Türkçe bir metin yazdığında ya da düzelttiğinde devreye girer. "de/da" ve "ki"nin ayrı mı bitişik mi yazılacağını, "mi" soru ekini, büyük harfleri, kesme işaretini (kurum adlarına gelen ekler dahil), bitişik/ayrı yazılan kelimeleri, düzeltme işaretini, sayı, saat, tarih ve yüzde yazımını ve noktalamayı TDK Yazım Kılavuzu'na göre kontrol eder. "herkez, yanlız, birşey, farketmek, 40%, 14:30" gibi sık yanlışları yakalar. "İmla kontrolü yap" dediğinde metnin üslubuna dokunmadan yalnızca yazımı düzeltir ve neyi neden değiştirdiğini listeler.

[Doğal Yaz](https://github.com/grafideir/dogal-yaz) ile birlikte kullanmak için tasarlandı: Doğal Yaz metnin nasıl söylendiğine, Türkçe İmla nasıl yazıldığına bakar.

### İçerik

```
turkce-imla/
├── SKILL.md                 iş akışı, temel kurallar, son kontrol
├── references/
│   ├── kurallar.md          11 konu, her biri önce/sonra örnekli
│   └── sozluk.md            sık yanlışlar, bitişik/ayrı yazılanlar, birleşik fiiller
└── scripts/
    └── imla_tara.py         kesin yanlışları satır numarasıyla bulan tarayıcı
tests/                       skill'li ve skill'siz karşılaştırma (bkz. tests/SONUC.md)
```

### claude.ai'ye kurulum
1. [Son sürüm sayfasından](https://github.com/grafideir/turkce-imla/releases/latest) `turkce-imla.zip` dosyasını indir. Açmana gerek yok.
2. claude.ai'de **Ayarlar → Yetenekler (Capabilities) → Skills** bölümünü aç.
3. **Skill yükle** ile zip dosyasını seç.

Sürüm sayfasında zip yoksa: repoyu indir, içindeki `turkce-imla` klasörünü zip'le ve onu yükle.

### Claude Code'a kurulum
Tüm projelerde kullanmak için:
```bash
git clone https://github.com/grafideir/turkce-imla.git
mkdir -p ~/.claude/skills
cp -r turkce-imla/turkce-imla ~/.claude/skills/
```
Sadece bir projede kullanmak için `turkce-imla` klasörünü o projedeki `.claude/skills/` içine kopyala.

### Tarayıcıyı tek başına kullanmak
```bash
python3 turkce-imla/scripts/imla_tara.py metin.txt
```
Yalnızca bağlamdan bağımsız, kesin yanlışları bulur. de/da, ki ve büyük harf gibi bağlama bağlı kontrolleri skill'in kendisi yapar.

### Test
Bilerek 28 hata konmuş iki metin ve üç yazma isteği skill'li ve skill'siz denendi. Skill'siz model 28 hatanın 26'sını düzeltti ve kurum adlarına gelen eklerde kesmeyi yanlış kullandı ("Genel Müdürlüğü'nde", "Üniversitesi'nin"). Skill'li model 27'sini düzeltti, kalanı (gayriresmî mesajdaki "katılıcam") bilerek korudu ve bunu söyledi. Ayrıntı: [tests/SONUC.md](tests/SONUC.md).

### Kaynak ve lisans
Kurallar Türk Dil Kurumunun [Yazım Kılavuzu](https://yazim.tdk.gov.tr/) ve [yazım kuralları](https://tdk.gov.tr/icerik/yazim-kurallari/) sayfalarına dayanır. Kurallar kısaltılarak anlatılmış, örnekler bu repo için yazılmıştır; TDK metni kopyalanmamıştır. Bir kelimenin yazılışında son söz [Güncel Türkçe Sözlük](https://sozluk.gov.tr/)'tedir. Lisans: MIT, bkz. [LICENSE](LICENSE).

---

## English

Türkçe İmla ("Turkish spelling") loads whenever Claude writes or edits Turkish text. It applies the TDK (Turkish Language Association) spelling guide: the "de/da" and "ki" particles, the "mi" question particle, capitalization, apostrophes (including the rule that institution names take suffixes without one), compound words, circumflex use, numbers, times, dates and percentages, and punctuation. It catches common misspellings such as "herkez", "yanlız", "birşey", "40%" and "14:30". When you ask for a spelling check, it fixes spelling only, leaves your style alone and lists what it changed. The skill's instructions are in Turkish.

It's designed to work alongside [Doğal Yaz](https://github.com/grafideir/dogal-yaz): Doğal Yaz handles how the text sounds, Türkçe İmla how it's spelled.

### Install on claude.ai
1. Download `turkce-imla.zip` from the [latest release](https://github.com/grafideir/turkce-imla/releases/latest). No need to unzip it.
2. On claude.ai, open **Settings → Capabilities → Skills**.
3. Choose **Upload skill** and pick the zip.

If the release has no zip, download the repo, zip the inner `turkce-imla` folder and upload that.

### Install in Claude Code
```bash
git clone https://github.com/grafideir/turkce-imla.git
mkdir -p ~/.claude/skills
cp -r turkce-imla/turkce-imla ~/.claude/skills/
```

### Standalone checker
`python3 turkce-imla/scripts/imla_tara.py text.txt` lists context-free errors with line numbers. Standard library only.

### Test
Two texts seeded with 28 errors plus three writing tasks were run with and without the skill. Without it, the model fixed 26 of 28 and wrongly used apostrophes on institution names. With it, the model fixed 27 and deliberately kept one informal spelling in a casual message, saying so. Details: [tests/SONUC.md](tests/SONUC.md).

### Sources and license
Rules are based on the TDK [spelling guide](https://yazim.tdk.gov.tr/) and [spelling rules](https://tdk.gov.tr/icerik/yazim-kurallari/) pages, summarized in our own words with original examples; no TDK text is copied. MIT licensed, see [LICENSE](LICENSE).

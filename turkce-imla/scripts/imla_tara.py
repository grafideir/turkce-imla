#!/usr/bin/env python3
"""Türkçe metinde kesin yazım ve noktalama yanlışlarını bulur.

Kullanım:
    python3 imla_tara.py dosya.txt [dosya2.md ...]
    cat metin.txt | python3 imla_tara.py

Yalnızca bağlamdan bağımsız, kesin yanlışları işaretler. de/da, ki ve büyük
harf gibi bağlama bağlı kuralları Claude'un kendisi kontrol eder.
Çıkış kodu: hata yoksa 0, varsa 1.
"""
import re
import sys

W = r"[A-Za-zÇĞİIÖŞÜçğıiöşüâîûÂÎÛ]"

# (desen, öneri, kural) — desenler küçük/büyük harf duyarsız aranır.
KELIMELER = [
    (r"herkez\w*", "herkes", "sık yanlış"),
    (r"yanlız(ca)?", "yalnız / yalnızca", "sık yanlış"),
    (r"yalnış\w*", "yanlış", "sık yanlış"),
    (r"birşey\w*", "bir şey", "ayrı yazılır"),
    (r"herşey\w*", "her şey", "ayrı yazılır"),
    (r"hiç bir\w*", "hiçbir", "bitişik yazılır"),
    (r"bir çok\w*", "birçok", "bitişik yazılır"),
    (r"bir kaç\w*", "birkaç", "bitişik yazılır"),
    (r"her hangi\w*", "herhangi", "bitişik yazılır"),
    (r"herhangibir\w*", "herhangi bir", "bir ayrı yazılır"),
    (r"yada", "ya da", "ayrı yazılır"),
    (r"ve ya", "veya", "bitişik yazılır"),
    (r"şuan(da)?", "şu an / şu anda", "ayrı yazılır"),
    (r"yinede", "yine de", "de bağlacı ayrı"),
    (r"birsürü", "bir sürü", "ayrı yazılır"),
    (r"birden bire", "birdenbire", "bitişik yazılır"),
    (r"herzaman|hergün|heryer\w*", "her zaman / her gün / her yer", "ayrı yazılır"),
    (r"nerdeyse", "neredeyse", "sık yanlış"),
    (r"malesef", "maalesef", "sık yanlış"),
    (r"orjinal\w*", "orijinal", "sık yanlış"),
    (r"labaratuvar\w*|laboratuar\w*", "laboratuvar", "sık yanlış"),
    (r"antreman\w*", "antrenman", "sık yanlış"),
    (r"eşortman\w*", "eşofman", "sık yanlış"),
    (r"süpriz\w*", "sürpriz", "sık yanlış"),
    (r"traş\w*", "tıraş", "sık yanlış"),
    (r"klavuz\w*", "kılavuz", "sık yanlış"),
    (r"makina(lar|y|n|d|s)?\w*", "makine", "sık yanlış"),
    (r"tesbit\w*", "tespit", "sık yanlış"),
    (r"ünvan\w*", "unvan", "sık yanlış"),
    (r"insiyatif\w*", "inisiyatif", "sık yanlış"),
    (r"mütevazi", "mütevazı", "sık yanlış"),
    (r"entellektüel\w*", "entelektüel", "sık yanlış"),
    (r"profesyönel\w*", "profesyonel", "sık yanlış"),
    (r"döküman\w*", "doküman", "sık yanlış"),
    (r"şöför\w*", "şoför", "sık yanlış"),
    (r"şarz\w*", "şarj", "sık yanlış"),
    (r"ahçı\w*", "aşçı", "sık yanlış"),
    (r"rasgele", "rastgele", "sık yanlış"),
    (r"zerafet\w*", "zarafet", "sık yanlış"),
    (r"mahçup\w*", "mahcup", "sık yanlış"),
    (r"dinazor\w*", "dinozor", "sık yanlış"),
    (r"ampül\w*", "ampul", "sık yanlış"),
    (r"ambülans\w*", "ambulans", "sık yanlış"),
    (r"tamamiyle", "tamamıyla", "sık yanlış"),
    (r"egsoz\w*", "egzoz", "sık yanlış"),
    (r"proğram\w*", "program", "sık yanlış"),
    (r"sağol(un)?", "sağ ol / sağ olun", "ayrı yazılır"),
    (r"hoşgeldi\w*", "hoş geldin", "ayrı yazılır"),
    (r"hoşçakal\w*", "hoşça kal", "ayrı yazılır"),
    (r"(fark|hak|terk|kabul|yardım|merak|rica|devam|dikkat)(et|ed)\w*", "ayrı: fark etmek, hak etmek…", "birleşik fiil ayrı"),
    (r"(dedim|dedi|bil|öyle|şöyle|böyle|iyi|ne var|biliyorum|sanırım|görüyorum)ki", "ki ayrı: dedim ki, iyi ki…", "ki bağlacı ayrı"),
]

# Fiil kökü + bitişik soru eki: gelirmisin, varmı, olurmu, yaptınmı, geliyormusun
SORU = re.compile(
    r"\b(\w+(?:ır|ir|ur|ür|ar|er|yor|acak|ecek|dı|di|du|dü|tı|ti|tu|tü|mış|miş|muş|müş|abilir|ebilir)|var|yok|doğru|tamam|hazır|evet|olur)"
    r"(mı|mi|mu|mü)(sın|sin|sun|sün|yım|yim|yum|yüm|yız|yiz|yuz|yüz|sınız|siniz|sunuz|sünüz|ydı|ydi|ydu|ydü|ymış|ymiş|ymuş|ymüş)?\b",
    re.IGNORECASE,
)

DESENLER = [
    (re.compile(r"\b\d+(?:[.,]\d+)?\s?%"), lambda g: "%" + g.rstrip("% ") + " (yüzde işareti önde)", "sayılar"),
    (re.compile(r"%\s+\d"), "%40 (boşluksuz)", "sayılar"),
    (re.compile(r"\b\d+\.'?(?:inci|ıncı|uncu|üncü|nci|ncı|ncu|ncü|ci|cı|cu|cü)\b"), "3. ya da 3'üncü (noktadan sonra ek gelmez)", "sıra sayısı"),
    (re.compile(r"\b\d+'?(?:şer|şar|er|ar)\b"), "ikişer, beşer (yazıyla)", "üleştirme sayısı"),
    (re.compile(r"\b\d{1,3}(?:,\d{3})+\b(?![,.]\d)"), "4.200 (binlik ayırıcı nokta)", "sayılar"),
    (re.compile(r"\b(?:[01]?\d|2[0-3]):[0-5]\d\b"), lambda g: g.replace(":", ".") + " (TDK saat ile dakikayı noktayla ayırır)", "saat"),
    (re.compile(r"[ \t]+[,.;:!?](?!\d)"), "işaretten önce boşluk olmaz", "noktalama"),
    (re.compile(r"[,;](?=[A-Za-zÇĞİIÖŞÜçğıiöşü])"), "işaretten sonra boşluk", "noktalama"),
    (re.compile(r"\.{4,}|…\.+"), "en fazla üç nokta", "noktalama"),
    (re.compile(r"!{2,}|\?{2,}"), "tek işaret yeter", "noktalama"),
    (re.compile(r",\s+(?:ve|veya|ya da)\s", re.IGNORECASE), "ve/veya/ya da öncesinde virgül olmaz", "noktalama"),
    (re.compile(r"—"), "uzun çizgi yalnızca konuşma çizgisidir; virgül ya da kısa çizgi", "noktalama"),
]


def tara(metin):
    bulgular = []
    satirlar = metin.splitlines()
    for no, satir in enumerate(satirlar, 1):
        if satir.strip().startswith(("http", "```")):
            continue
        for desen, oneri, kural in KELIMELER:
            for m in re.finditer(rf"(?<!{W})(?:{desen})(?!{W})", satir, re.IGNORECASE):
                bulgular.append((no, m.start() + 1, m.group(0), oneri, kural))
        for m in SORU.finditer(satir):
            kelime = m.group(0)
            # Yalnızca aynı cümlede soru işareti varsa işaretle (yardımı, adımı gibi
            # isimlerle karışmasın diye).
            sonrasi = re.split(r"[.!]", satir[m.end():], maxsplit=1)[0]
            if "?" not in sonrasi:
                continue
            bulgular.append((no, m.start() + 1, kelime, f"{m.group(1)} {kelime[len(m.group(1)):]}", "mi soru eki ayrı"))
        for desen, oneri, kural in DESENLER:
            for m in desen.finditer(satir):
                bulunan = m.group(0).strip() or m.group(0)
                bulgular.append((no, m.start() + 1, bulunan, oneri(bulunan) if callable(oneri) else oneri, kural))
    return sorted(bulgular, key=lambda b: (b[0], b[1]))


def main():
    kaynaklar = sys.argv[1:]
    toplam = 0
    if not kaynaklar:
        kaynaklar = ["-"]
    for k in kaynaklar:
        metin = sys.stdin.read() if k == "-" else open(k, encoding="utf-8").read()
        for no, sut, bulunan, oneri, kural in tara(metin):
            ad = "" if k == "-" else f"{k}:"
            print(f"{ad}{no}:{sut}\t{bulunan!r} → {oneri}\t({kural})")
            toplam += 1
    print(f"Toplam: {toplam} olası yanlış", file=sys.stderr)
    sys.exit(1 if toplam else 0)


if __name__ == "__main__":
    main()

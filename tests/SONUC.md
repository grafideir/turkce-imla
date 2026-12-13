# Test: skill'li ve skill'siz karşılaştırma

Tarih: 2026-12-13. Model: Claude Sonnet. Aynı 5 istek (`istekler.md`) bir kez skill olmadan (`skillsiz.md`), bir kez skill talimatlarıyla (`skilli.md`) yazdırıldı. 1-3 yazma, 4-5 düzeltme isteğidir.

## Düzeltme istekleri (4 ve 5)

Metinlere 28 hata bilerek konuldu.

| Hata | Skill'siz | Skill'li |
|---|---|---|
| 4. mesaj: hanım, bende, birşey, herkez, görebilecekmi, Yanlız, 14:30, hala, bekliyormuyuz, hafta ki, rapor da, bir kaç, farkettim, " ," | düzeltti | düzeltti |
| 4. mesaj: "Türk Telekom'a" (şirket adına kesme) | kaçırdı | düzeltti: "Türk Telekoma" |
| 4. mesaj: "katılıcam" (konuşma dili) | "katılacağım" yaptı | bilerek dokunmadı ve bunu söyledi (gayriresmî mesajda ağız özelliği korunur) |
| 5. duyuru: 5.inci, mart, 14:00, "de" eki, 65%, hiç bir, ";", 2'şer, Herhangibir, Mehmet beye, ", ve" | düzeltti | düzeltti |
| 5. duyuru: "Üniversitesi'nin" (kurum adına kesme) | kaçırdı ve aynı cümlede "Maçka Kampüsü'nde" diye bir kesme daha ekledi | düzeltti: "Üniversitesinin" |
| 5. duyuru: "mali" (nispet î'si, listede yoktu) | dokunmadı | "malî" yaptı |
| **Toplam** | **26/28 düzeltildi** | **27/28 düzeltildi, kalan 1'i bilerek korundu** |

## Yazma istekleri (1-3)

| Ölçüt | Skill'siz | Skill'li |
|---|---|---|
| Kurum adına kesme ("Genel Müdürlüğü'nde") | 1 hata | yok ("Genel Müdürlüğünde") |
| Cümleye rakamla başlama ("3 yıl önce…", "3 yılda…") | 1 | 1 |
| Saat, yüzde, binlik ve ondalık yazımı | doğru | doğru |
| Belirli tarihte ay ve gün adı büyük harf | doğru | doğru |

## Tarayıcı

`scripts/imla_tara.py`, düzeltme metinlerindeki 28 hatanın 16'sını kendi başına buluyor (herkez, birşey, gelirmisin, 40%, 14:30, ", ve" gibi kesin olanlar). Kurum adına kesme, de/da, ki ve büyük harf gibi bağlama bağlı hatalar tarayıcının değil, modelin işi; skill'in son kontrol listesi bunlar için.

## Gözlemler

- Fark en çok kurum adlarında çıktı. Skill'siz model "Genel Müdürlüğü'nde", "Türk Telekom'a", "Üniversitesi'nin" gibi kesmeleri doğru sanıyor; TDK kurum, kuruluş ve iş yeri adlarına gelen eklerde kesme kullanmıyor. Skill'li model üçünü de düzeltti.
- Skill'siz model yaygın hataları (herkez, birşey, soru eki) zaten iyi düzeltiyor. Skill'in katkısı daha ince kurallarda: kurum adı, nispet î'si, düzeltme sınırları.
- Skill'li model düzeltmede kapsamı aştı mı diye bakıldı: anlamı ve tonu korudu, gayriresmî mesajdaki "katılıcam"a dokunmadığını açıkça yazdı.
- Kalan zayıflık: iki versiyon da bir cümleye rakamla başladı. Son kontrolün 7. maddesine "cümle rakamla mı başlıyor?" sorusu eklendi.

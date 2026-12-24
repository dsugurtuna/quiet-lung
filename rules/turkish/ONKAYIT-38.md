# ONKAYIT-38: Hollanda'da tutan iz Amerika'da da tutuyor mu?

23 Aralık 2026. Bu 389 kişinin hiçbirinde sınav ölçüsü (`c_sdk`) hesaplanmadan önce yazıldı. Kod önce, alacalık yerine rastgele sayı ve karıştırılmış ölümler konarak denendi. O deneme için 60 kişide yardımcı ölçüler (leke miktarı, yoğunluk dağılımı) hesaplandı, hiçbirinin ölümle ilişkisine bakılmadı. Ölüm sayılarına baktım (kaç kişi, ne zaman).

## Soru

Hollanda'da 418 akciğer kanseri hastasında, sağlam görünen akciğer dokusu alacalı olan daha erken öldü (z = 3,5, eşik 2,0). Bu yalnız o hastaneye mi özgü? Aynı şeyi, hiç dokunulmamış iki Amerikan grubunda soruyorum.

## Veri

- **Ameliyatlı grup:** NSCLC-Radiogenomics, Stanford ve gaziler hastanesi, 189 kişi, izlemde 57 ölüm. Erken evre. Sigara geçmişi biliniyor.
- **Işınlı grup:** ACRIN 6668, çok merkezli çalışma, ameliyat edilemeyen evre IIB-III, 200 kişi (izlem bilgisi olan 196), izlemde 149 ölüm.

Her kişiden tedaviden önceki tek BT alındı (kural: `kanser2_sec.py`). Açık arşiv (IDC), CC BY 3.0.

## Ölçü

`c_sdk`, ONKAYIT-33'te mühürlenen haliyle, hiçbir ayarı değişmedi. Her grubun içinde sıraya çevrilir, çünkü makineler ve kesitler farklı.

## Asıl sınav (bir kere açılır)

Cox modeli, sonuç BT'den ölüme kadar geçen gün. İki grup ayrı ayrı hesaplanır, sonra birleştirilir (kesinliği yüksek olan daha çok sayılır).

- **Eşitlenenler:** yaş, cinsiyet, evre (ameliyatlıda T ve N, ışınlıda evre), yoğun doku miktarı, akciğer hacmi, gürültü (iki ölçü), kesit kalınlığı, hastane (ameliyatlı) ya da genel durum puanı (ışınlı). Hollanda'dakinden kısa bir liste, çünkü ölüm sayısı az. Hollanda'da bu kısa listeyle de z = 3,0 çıkmıştı.
- **Tuttu:** birlikte z en az 1,64 **ve** iki grupta da yön aynı (alacalı olan daha erken ölüyor).
- **Yarım:** z en az 1,64 ama gruplardan biri ters yönde.
- **Tutmadı:** z 1,64'ün altında.

Etki Hollanda'daki kadar büyükse beklenen z yaklaşık 2,3. Yani iz gerçek olsa bile dörtte bir ihtimalle tutmaz. Bunu şimdiden yazıyorum.

## İkinci sınav

Aynı ölçü yalnız **tümörün olmadığı akciğerde**. Yalnız asıl sınav tutarsa sayılır. Birlikte z en az 1,64 ise "iz tümörden değil, hastanın akciğerinden geliyor" derim. Hollanda'da z = 3,3 çıktı, ama ona sınav açıldıktan sonra bakmıştım.

## Denetimler (karar vermez, hepsi yazılacak)

Bütün yoğunluk dağılımı ve bütün leke ölçüleri eşitken, amfizem eşitken, sigara geçmişi eşitken (yalnız ameliyatlı grup), gürültüsüz hali, yalnız ince kesitli çekimler, hiçbir şey eşitlenmeden, çeyrekler, sıralama başarısı.

## Dışarıda kalanlar

Ölçüsü alınamayan, akciğer hacmi 1.500 mL'nin altında çıkan (akciğerin bir kısmı çekilmiş) ve kesiti 5 mm'den kalın olan çekimler.

## Bilinen zayıflıklar

- Işınlı grupta çekimlerin çoğu 3 ile 5 mm kesitli. Bu ölçüyü zayıflatır.
- Ameliyatlı grupta çekimlerin çoğu keskin süzgeçli, gürültüsü fazla. Gürültü eşitleniyor ama tam silinmez.
- Fibrozla ilgili bir şey söylemez.

Kod: `kod/sinav38.py`, `kod/kanser2_sec.py`, `kod/kanser2_indir.py`, `kod/alaca3.py`, `kod/miktar.py`, `kod/alaca.py`, `kod/yogunluk.py`.

sinav38.py sha256: cf0ba4bac941dad8a9e168cef4860f3ec23bb8aab0c4e525a873452de85cdf29
alaca3.py sha256 (ONKAYIT-33 ile aynı): c4e9166193c3b1cb721049573934b20cc603c76803b051bf34d3ef97a09a7e2a
kanser2-liste.csv sha256 (seçilen çekimler): 27bc9e26384f5dd8906eec9cae0db1ddca85f25702251b2a5ba5c7f4da030082

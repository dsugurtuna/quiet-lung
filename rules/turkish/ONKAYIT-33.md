# ONKAYIT-33: Sağlam görünen dokunun alacalılığı

23 Aralık 2026, 16:11 (UTC). Kilitli yarıların sonuçlarına bakılmadan önce yazıldı ve mühürlendi. Mühürden sonra tek harfi değişmez.

## Soru

Aynı miktarda hasarla gelen iki hastadan hangisi kötüye gidecek? İpucu lekenin kendisinde değil, lekeden uzakta, sağlam sanılan dokuda mı?

## Tek ölçü: `c_sdk`

Sözle: lekelerden en az 16 mm uzakta, koyu ve sağlam görünen akciğer dokusunun yoğunluğu yerden yere ne kadar oynuyor. Yukarı-aşağı, ön-arka, duvara yakınlık ve damar yüzünden olan farklar önce çıkarılır. Hastayı başkasıyla değil, kendi akciğerinin geri kalanıyla kıyaslar.

Tam tarif: ilk BT 4 mm ızgaraya oturtulur, yoğunluk = (HU+1000)/1000, 10 mm ortanca süzgeç. Göğüs ortasına (hilus) 28 mm'den yakın yerler ve sabit anatomi maskesi atılır. Leke: yoğunluğu 0,30'dan büyük, 0,3 ml'den büyük parçalar. Sağlam doku: lekeden 16 mm'den uzak ve yoğunluğu 0,27'den küçük noktalar, en az 700 nokta. Yoğunluk; yükseklik, ön-arka, duvara uzaklık, taraf, hilusa uzaklık ve damar terimleriyle açıklanır (en küçük kareler). `c_sdk` = açıklanamayan kısmın standart sapması. Kod: `alaca3.py`.

**Yön: büyük = kötü.** Ters yönde ne kadar güçlü çıkarsa çıksın "tutmadı" sayılır.

## Rakip (her sınavda modelin içinde)

En basit rakip hasar miktarı: üç eşikte leke hacmi (0,30 / 0,40 / 0,55), lekenin ortalama yoğunluğu, akciğer hacmi, akciğerin ortalama yoğunluğu, yaş, yaşın karesi, cinsiyet. İstanbul'da ek olarak iki BT arasındaki gün. Ölçü bunların üstüne ne eklediğiyle yargılanır.

## Sınavlar (her birine bir kez bakılır)

| | Kim | Sonuç | Eşik |
|---|---|---|---|
| 1 | Fransa, kilitli yarı: 602 Covid hastası, ilk BT | bir ay içinde entübasyon ya da ölüm | z ≥ 2,0 |
| 2 | İstanbul, kilitli yarı: 272 kişi, ilk raporda leke var, yara yok | son raporda "yara" (fibroz) | z ≥ 2,0 |
| 3 | New York (Stony Brook): yatışın 7 gün öncesi ile 3 gün sonrası arasındaki ilk göğüs BT'si, 216 kişi. Bu veriye bu ölçüyle hiç bakılmadı | entübasyon ya da ölüm | z ≥ 1,64 |
| 4 | OSIC: fibroz hastaları, 172 kişi. Bu veriye bu ölçüyle hiç bakılmadı | nefes hacminin (FVC) yıllık değişimi | t ≤ −1,96 |

- z ve t: rakip modelin içindeyken ölçünün katsayısı. 1, 2, 3 lojistik model. 4 doğrusal model (HC3 hata), sonuç sıra puanına çevrilir, rakibe sigara ve kesit aralığı eklenir.
- Çıkarılanlar: ilk BT'de nefes borusunda tüp görülen (Fransa, New York), ölçüsü alınamayan (sağlam dokusu çok az kalan), New York'ta kesit aralığı 3 mm'den kalın, OSIC'te 4'ten az nefes ölçümü ya da 20 haftadan kısa izlem.

## Denetimler

Rakibin üstüne eklenir: görüntü gürültüsü (yumuşak dokuda ve akciğerde), kesit aralığı, sağlam doku hacmi, amfizem (Fransa'da −950 altı pay, İstanbul'da ilk raporun amfizem ve mozaik etiketi), gövde genişliği ve yağ, ilaçlı çekim, İstanbul'da son çekimin kesit aralığı ve doz. New York'ta KOAH, sigara, beden kitle indeksi, ilaçlı çekim.

## Ne derim

- **Tuttu:** 1 ve 2'nin ikisi de eşiği geçer, ve denetimler eklenince iki z'nin birleşimi (toplam / √2) en az 2,5 olur.
- **Yarım:** ikisinden yalnız biri geçer, ya da ikisi geçer ama denetimler birleşimi 2,5'in altına düşürür.
- **Tutmadı:** ikisi de geçmez.
- 3 geçerse "üçüncü ülkede de tuttu", geçmezse "New York'ta tekrarlanmadı" derim ve bunu ana cümlenin yanında söylerim.
- 4 geçerse "fibrozda da tuttu", geçmezse "fibrozda göremedim" derim. 4 geçmeden "akciğeri sertleşip küçülecek olanı gösteriyor" demem.
- "Model iyileşti" sözünü yalnız AUC farkının %95 aralığı sıfırı içermiyorsa kullanırım. Ayrıca Fransa'nın açık yarısında öğrenilip dondurulmuş model, hiçbir şeyi değiştirilmeden Fransa'nın kilitli yarısına ve New York'a uygulanır.
- Gruplar her yerde Fransa açık yarısının çeyrek sınırlarıyla kurulur: 11,2 / 13,7 / 16,5 HU.

## Bilerek yazdığım zayıf yanlar

- Bu ölçü açık yarılarda 108 çeşidin içinden seçildi. Açık yarı sonuçları (Fransa z 4,3, 529 kişi; İstanbul z 3,6, 245 kişi) bu yüzden kanıt değil, ipucu.
- İstanbul'un açık yarısında alacalık, görüntüde ölçülen sonraki hasar miktarıyla ilişkili değildi (t −0,17). Yalnız rapordaki "yara" sözüyle ilişkiliydi. O yara küçük olabilir.
- Leke dışına bakma fikri yeni değil: 2020'de Çin'de tek hastanede 219 kişilik bir çalışma var ([DOI](https://doi.org/10.1038/s41598-020-76141-y)). O çalışma hasar miktarıyla kıyaslamamış, başka yerde sınamamış ve farkın ne olduğunu söylememişti.
- Fransa'da yaş 10 yıllık dilimlerle veriliyor. OSIC'te çekimlerin yarısına yakınında kesit aralığı 3 mm'den kalın.
- Denetimler amfizemi kabaca ölçüyor. Alacalık, gözle görülmeyen erken sigara akciğeri ya da küçük damar hastalığı olabilir. Bu sınav "neden"i göstermez.

## Bakmadığım şeyler

Fransa'nın kilitli yarısının ağırlaşma etiketi, İstanbul'un kilitli yarısının son raporu, OSIC'in nefes ölçümleri ve New York'un sonuç sütunları bu ölçüyle hiçbir biçimde yan yana konmadı. New York'ta yalnız kaç olay olduğu sayıldı (216 kişide 48).

## İmzalar (sha256)

Kod:
- sinav33.py b80251efc620cc9bee147493b52da5e0d081a5b4ffe1686d9d3df21b2df0a08e
- alaca3.py c4e9166193c3b1cb721049573934b20cc603c76803b051bf34d3ef97a09a7e2a
- alaca.py 8064cfaf7ac73ef79af4c5879ccd8acce2fd6d9f2e7eb86f4af9410aeb6e4c6b
- izgara_sakla.py bb5f82c7d68f370d38c1e9170e0ee829c28553fc30d8b5cb27c40ed706f65272
- kader.py 1e66317643391fe891efee385dba9fe8fae0d074b99130be0f950570c7f8dfd1
- miktar.py 435fcebdca246e5fec9dc3f188e2dc0532f23c4f09f6df261e836048a822d9c1
- ozellik_hafif.py 9292d470501c7c6ec0fe909a546223f7426708937927f2eebbca0d60dd5c06ce
- tup_mac.py 3669c200309d58b446174c5553b1ffe44dbc9d567272bcd928028f30521d0cf7
- ny_sec.py 5a1e404f58ac4aa73158dc7908b69b9da9d87e723bfacb3d2366944e752b7607
- ny_indir.py dd1d60ef19392e292d8b31a50c7a4b171599ce83528d4e5b42f3d03d626dbc33
- ist_birlestir.py 653b3a489e1fc3958a9ff2e226ec4a3f5e1f7790d12b0cb6d6820cc038204fed
- anat.npz dcb49819503d09c45fc7e1ad4c5e586317a580aceef9887ef142d3be077f210d

Kilitli dosyalar:
- Fransa kilitli kişi listesi 0b874df363c7a232a59aa7bc5c070b92ed6a357fcedc8283ed9836cb33c63c8a
- İstanbul kilitli kişi listesi 03afaf586b2d3be8cb94d596ce105ef15639c8d80494adc94d7d283b3bd2610a
- İstanbul kilitli ölçü (alaca3-kilitli.csv) 580949b53052134a19bf65e0ad5462e780b3e6c6576a980465479ffdcc5764b4
- İstanbul hasar miktarı (tek-ilk.csv) 5e9890d78214f2c5113d3ab805eb0db8116186acceffa18c66ae5d6494da7803
- İstanbul gürültü (alaca-tek-kilitli.csv) 32286343c62aa957af7a7935f0de618ceff946ea3a0ec6611203aa2266046306
- New York ilk BT listesi (ny_ilk.csv) 5a23e0b6a6f7bb0a79b6cf4c29009d75ddbb5c8f1d9196d963121e0af4bc43dc
- OSIC ölçü (alaca3.csv) 6eff5a652eb76efc3aaee6094993d4f8a4069f6a7ec1530344580670204006db
- OSIC hasar miktarı (tek.csv) 21c835ec849df7105f4755c7be2b957f7de67003a8a946df47ce77f32b6d3bc1
- OSIC nefes ölçümleri (train.csv) 45aa8d255d4c26476d6ba1bd4ba38823752420a716b75cf3ec24f2fab93f7270

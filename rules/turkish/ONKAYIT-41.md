# ONKAYIT-41: JEPA'ya son bakış. Akciğerin şaşkınlığı ölümü söylüyor mu?

23 Aralık 2026. Aşağıdaki Amerikan hastalarının hiçbirinde bu yeni sayı ölümle yan yana getirilmeden önce yazıldı. Kod önce rastgele puan ve karıştırılmış ölümle denendi.

## Fikir

JEPA'nın işi şu: bir parçayı kapat, kalanından tahmin et. Eski yedi denemenin hepsi JEPA'nın **tuttuğu** şeye baktı ve hepsinde en basit ölçü kazandı. Bu sefer JEPA'nın **tahmin edemediği** şeye bakıyorum. Adı "şaşkınlık".

Bakılan yer leke değil, **sağlam görünen** akciğer. Soru: akciğerinin bir bölümü, kalanından beklenene uymayan insan daha erken mi ölüyor? Ve bu, alacalığın söylediğinden **fazla** mı?

## Sayı (donmuş, `puan41.py`)

`jepa` = yer şaşkınlığı + zaman şaşkınlığı. İkisi de grup içi sıra puanı, ağırlıkları eşit.

- **Yer şaşkınlığı:** Akciğer 36 kutuya bölünür, 29'u kullanılır. Her kutuda sağlam görünen dokunun ortalaması ve oynaması ölçülür. Bir kutunun ötekilerden nasıl tahmin edileceği 398 Amerikalıdan (NLST) öğrenildi. Puan, kişinin haritasının bu tahmine ne kadar uymadığı.
- **Zaman şaşkınlığı:** Sağlam dokudan alınan 24 mm'lik küplerin ince örgüsü. 396 kişinin bir yıl arayla iki çekiminden, örgünün hangi yönlerinin aynı insanda kaldığı öğrenildi (LeJEPA'nın doğrusal, kapalı çözümü). Puan, **kalıcı olmayan** yönlerdeki sapma. Örgü iki gözle ölçülür: 20 rastgele ağ ve elle yazılmış 28 sayı.
- Her grupta makinenin payı çıkarılır (kesit, gürültü, süzgeç, ilaç, marka): önce sayılardan, en sonda puanın kendisinden.

Tahminci burada doğrusal, derin ağ değil. Derin JEPA'yı da eğittim (NLST, 1.500 adım). Tuttuğu iz Hollanda'da ölümü söylemedi (z = -0,4). Yine de bu gruplarda da yazılacak.

## Kimde (bir kere açılır)

| Grup | Kim | Kişi, ölüm | Durum |
|---|---|---|---|
| Ameliyatlı | NSCLC-Radiogenomics | 187, 56 | alacalık burada sınandı, şaşkınlık hiç |
| Işınlı | ACRIN 6668 | 181, 138 | alacalık burada sınandı, şaşkınlık hiç |
| Karma | TCGA ve CPTAC: böbrek, yumurtalık, akciğer, rahim, karaciğer, mesane ve başkaları | 313, 117 | hiç açılmadı, alacalık da sınanmadı |

Dışarıda kalanlar: ölçüsü alınamayan, akciğer hacmi 1.500 mL'nin altında olan, kesiti 5 mm'den kalın olan, tanıdan 90 günden geç çekildiği bilinen çekimler.

## Asıl sınav

Cox modeli, sonuç ölüme kadar geçen gün. Üç grup ayrı hesaplanır, kesinliğine göre birleştirilir. Karma grupta yalnız aynı kanser türündeki insanlar kıyaslanır.

Bilinenler hep eşitlenir: yaş, cinsiyet, evre, yoğun doku miktarı, akciğer hacmi, gürültü (iki ölçü), kesit, hastane (ameliyatlı), genel durum (ışınlı).

- **TUTTU:** bilinenler **ve alacalık** eşitken birlikte z en az **1,96** ve üç grubun en az ikisinde yön aynı (şaşırtıcı olan daha erken ölüyor). Yani yeni bilgi var.
- **YARIM:** yukarıdaki olmadı ama alacalık eşitlenmeden z en az 1,96 ve en az iki grupta yön aynı. Yani JEPA'nın şaşkınlığı ölümü söylüyor, ama alacalıktan fazlasını söylediği gösterilemedi.
- **TUTMADI:** ikisi de değil.

## En basit rakipler

1. **Tahminsiz ikiz:** aynı sayılar, aynı temizlik, ama tahmin adımı yok. Her kutu ve her örgü sayısı tek başına ne kadar olağan dışı.
2. **Alacalık** (`c_sdk`, ONKAYIT-33'teki haliyle).
3. Amfizem oranı ve sağlam dokunun ortalama yoğunluğu.

"JEPA adımı işe yarıyor" demem için: sınav tutacak ya da yarım kalacak, tahminsiz ikiz aynı sınavda 1,96'yı geçemeyecek ve ikiz de eşitken şaşkınlığın z'si en az 1,64 kalacak. İkiz de geçerse "JEPA'ya gerek yok" yazarım.

## Yan soru (asıl sınavdan ayrı)

Alacalığın kendisi hiç açılmamış karma grupta da ölümü söylüyor mu? Eşik ONKAYIT-38 ile aynı: z en az 1,64.

## Bozma denemeleri (tutarsa ya da yarım kalırsa)

Yalnız tümörün olmadığı akciğer, amfizem eşit, ortalama yoğunluk eşit, bütün leke ölçüleri eşit, yalnız aynı marka makine, yalnız 3 mm ve ince kesit, ilk 90 gün çıkarılınca. Birinde yön ters dönerse ya da z 1'in altına inerse "sağlam değil" yazarım.

## Bilinen zayıflıklar

- Hollanda'da (418 kişi, 370 ölüm) bu sayıyı seçerken en az 150 sonuca baktım. Oradaki z'ler bu yüzden şişkin, kanıt sayılmaz.
- Hollanda'daki ipucunun bir kısmı makineden geliyormuş. Makinenin payını puandan da çıkarınca z 3,5'ten **2,5**'e, alacalık eşitken 2,2'den **1,3**'e indi. Tahminsiz ikiz 0,8. Sınava bu temiz haliyle giriyorum.
- Bu yüzden "TUTTU" ihtimali düşük: etki gerçek olsa bile alacalık eşitken beklenen z yaklaşık 1,2, eşik 1,96. Kabaca beşte bir. "YARIM" için beklenen z yaklaşık 2,3. Tutmazsa bu, "böyle bir şey yok" demek değil, "büyük bir şey yok" demek.
- Karma grubun çoğunda BT'nin tanıya göre günü bilinmiyor. Süre tanıdan sayılıyor.
- Hazır eğitilmiş büyük bir BT JEPA'sı denenmedi.
- Fibrozla ilgili bir şey söylemez.

## Parmak izleri (sha256)

Puanlar ölümle birleştirilmeden önce hesaplanıp donduruldu: `puan-41.csv`.

```
a964469fd111c5e88972692acf61075d279d8db43b29e1b414d304066e81d686  puan-41.csv
257f74db21bb961aaa99bffb3e11a7033d0fa9fe9ce5c93507b507ef993112a1  puan41.py
8fdf5a5c22152cc60f99d29d6b134c88cda7cf57730c25b87b5df1804938b81c  sinav41.py
74e43833b2094e66fc055796b73d3efd9e456731204d02ee278831ae81398966  olcu41.py
7c85d3307ba2cca32f18ee123f24022f766744f3237e8198827703b13f445006  harkur.py
17c5f0b281a79ba2db14032c0f8048f227473d83ba485a352636e13a7a89b109  gel41.py
79cb7506fd09af20ab5c56f7a0aad7c996e3af43fd8a195d617951c79e2df18a  harita41.py
4ffe0d24e71acccec453f4b84d7b5b2291b8703da7fbff27c1809f1fbae33a34  basit.py
ab13695cfd95d17b5efda71cbc94574de421dde45c3006442992f65a3a329820  rast.py
59ed4db1eda959d0effd1bfe972437ca2e994b2d33ba21508acde2b6bd324340  jepa41.py
2fc029f76d8470dac3364b3833717db32ce6f43aceccc55d24a43ee38dbd7205  izgara_parca.py
5a8d5d5bfaae3727a64de2dd322642d9f132d0810d89b773b9c8df239370c8f9  hizli.py
8ec52c7bc1adaed2ece71ac0573c59a6dfc91b5b05878fae1905b42c6b407e26  karma_sec41.py
a5470b4df0df8e7953050f7033820f5c76ca73eb4aafee9850570833381e566b  nlst_sec41.py
c4e9166193c3b1cb721049573934b20cc603c76803b051bf34d3ef97a09a7e2a  alaca3.py
8064cfaf7ac73ef79af4c5879ccd8acce2fd6d9f2e7eb86f4af9410aeb6e4c6b  alaca.py
435fcebdca246e5fec9dc3f188e2dc0532f23c4f09f6df261e836048a822d9c1  miktar.py
1e081a45b21e100653cfb12068709aa4580682b792560bec58cc30a185c673b5  yogunluk.py
b80251efc620cc9bee147493b52da5e0d081a5b4ffe1686d9d3df21b2df0a08e  sinav33.py
8d9204ed6aa4d4800fe809716e12c585ec63fcc0de460f1a4bfac9c741fe241c  sinav36.py
cf0ba4bac941dad8a9e168cef4860f3ec23bb8aab0c4e525a873452de85cdf29  sinav38.py
151bdfd7a46645650e7a5a0fdcb07f830964a352f9b8a8bc1451c09e19874159  k16.pt
768ca0b5c800b30659c8fe41cc1c263bf6b1ca1659dcd74a0d7e2c7a3802a4f0  harita-nlst.npz
2f8c5e7d14f8dc7f6c6eb1a6232bb577be4fa8840e7d5ff996b8ae60e33eb4e3  rast-nlst.npz
6dbc1888690648a3e9ee7f684c81487c2ab02d099a85607af21b2c2f510dbdb8  basit-nlst.npz
ea73e4030fffdb001b99d82ae5ff70fd4e9c7c562396b685079873f295d54350  k16-nlst.npz
27bc9e26384f5dd8906eec9cae0db1ddca85f25702251b2a5ba5c7f4da030082  kanser2-liste.csv
3ab91259e4b94f5e35766ec2b93561494ae2f440fd39cd1a131767061c5f1b19  karma-liste.csv
a455fcc6fb326c935e05a3049ad7af5d8a502c5020cd83578eb4946365c61121  nlst-liste.csv
```

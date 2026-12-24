# ONKAYIT-36: İz B akciğer kanserinde ölümü söylüyor mu?

23 Aralık 2026, 18.00'de, bu hastaların hiçbirinde alacalık ölçülmeden önce yazıldı. Mühürlenmeden önce kod 48 kişide denendi, ama alacalık yerine rastgele sayı ve karıştırılmış ölümler konarak. Alacalık ile ölümün ilişkisine kimse bakmadı.

## Soru

İz B'yi (sağlam görünen akciğer dokusunun alacalı olması) hep Covid'de sınadım. Bu yalnız Covid'e özgü bir şey mi, yoksa akciğerin genel bir kırılganlık izi mi? Sert bir sonuçla soruyorum: ölüm.

## Veri

NSCLC-Radiomics (Lung1), Hollanda, 422 akciğer kanseri hastası, ışın tedavisinden önceki BT. Açık arşiv (IDC), CC BY-NC. 373 kişi izlemde ölmüş. Projede hiç kullanılmadı.

## Ölçü

`c_sdk`, ONKAYIT-33'te mühürlenen haliyle. **Hiçbir ayarı değiştirilmedi.** Lekeye (burada tümör dahil yoğun doku) 16 mm'den yakın yerler zaten dışarıda.

## Sınav (bir kere açılır)

Cox modeli, sonuç ölüme kadar geçen gün.

- **Eşitlenenler (rakip):** yaş, cinsiyet, evre, T, N, tümör tipi, elle çizilmiş tümör hacmi, üç yoğunlukta yoğun doku miktarı, yoğunluğu, akciğer hacmi.
- **Asıl eşik:** alacalı olan daha erken ölüyor, z en az 2,0. Geçmezse "kanserde tutmadı" derim.
- **Yeni bilgi mi:** iki sert rakibin ikisi de eşitken z en az 1,64 olmalı: (1) akciğerin bütün yoğunluk dağılımı (8 bileşen), (2) amfizem (çok koyu dokunun payı). Biri bile düşerse "tuttu ama bilinen bir şeyin başka adı" derim.

## Denetimler (karar vermez)

Gürültü ve kesit kalınlığı, evre I-II ve evre III ayrı ayrı, basamak tablosu (kesim noktaları ONKAYIT-33 ile aynı), çapraz doğrulamayla sıralama başarısı.

## Bilinen zayıflıklar

- Tarama 3 mm kesitli ve hasta nefes alırken çekilmiş olabilir.
- Ölüm sebebi verilmiyor. Çoğu kanserden ölmüştür, bu izin payını küçültür.
- Fibrozla ilgili bir şey söylemez.

Kod: `kod/sinav36.py`, `kod/kanser_indir.py`, `kod/alaca3.py`, `kod/miktar.py`, `kod/alaca.py`, `kod/yogunluk.py`.

sinav36.py sha256: 8d9204ed6aa4d4800fe809716e12c585ec63fcc0de460f1a4bfac9c741fe241c
alaca3.py sha256 (ONKAYIT-33 ile aynı): c4e9166193c3b1cb721049573934b20cc603c76803b051bf34d3ef97a09a7e2a

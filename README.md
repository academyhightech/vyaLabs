# Veri Yapıları ve Algoritmalar

Prof. Dr. Ismail KIRBAS · [academy/hightech](http://www.academyhightech.com) · info@academyhightech.com

Bu depo, 14 haftalık ders kitabının Python 3.14 ve Java (JDK 25) uygulamalarını içerir. Her örneği tercih ettiğiniz dilde çalıştırabilirsiniz.

## 1. hafta · Katalogda doğrusal arama

[Python](hafta-01/catalog.py) · [Java](hafta-01/Catalog.java)

Bir kitap numarası katalogda birden fazla kez geçiyorsa ilk eşleşmenin sıfırdan başlayan indeksini bulun. Eşleşme yoksa sonuç `-1` olmalı.

Depo kökünden Python ile çalıştırmak için

```sh
python hafta-01/catalog.py
```

JDK 25 ile çalıştırmak için

```sh
java hafta-01/Catalog.java
```

İki program da `[41, 12, 41, 73]` dizisinde `41` arar ve `0` yazdırır. Arama değerini değiştirerek şu sonuçları kontrol edin.

| Aranan numara | Beklenen indeks |
| --- | --- |
| 41 | 0 |
| 12 | 1 |
| 73 | 3 |
| 9 | -1 |

**Alıştırma** — Son eşleşmenin indeksini döndürecek biçimde algoritmayı değiştirin. 41 için sonuç ne olur? Aramayı hangi koşulda erken bitirebilirsiniz?

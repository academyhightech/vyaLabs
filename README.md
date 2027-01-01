# Veri Yapıları ve Algoritmalar

Prof. Dr. Ismail KIRBAS · [academy/hightech](http://www.academyhightech.com) · info@academyhightech.com

Kitabın 14 haftalık uygulamaları ve kod içeren iki eki burada yer alır. Örnekler C# 12 (.NET 8 SDK), Java (JDK 25) ve Python 3.14 ile çalışır. Ek A yalnızca Python içerir.

| Klasör | Konu |
| --- | --- |
| [hafta-01](hafta-01/) | Soyut veri tipi, algoritma, doğruluk |
| [hafta-02](hafta-02/) | Zaman ve alan maliyeti, O, Ω ve Θ |
| [hafta-03](hafta-03/) | Dinamik diziler ve ikili arama |
| [hafta-04](hafta-04/) | Tek ve çift bağlı listeler |
| [hafta-05](hafta-05/) | Yığın, kuyruk ve dairesel tampon |
| [hafta-06](hafta-06/) | Özyineleme, çağrı yığını ve böl ve yönet |
| [hafta-07](hafta-07/) | Ekleme sıralaması, hızlı sıralama ve kararlılık |
| [hafta-08](hafta-08/) | Karma tabloları ve çakışmalar |
| [hafta-09](hafta-09/) | İkili arama ağaçları ve dolaşma |
| [hafta-10](hafta-10/) | Dengeli ağaçlar ve AVL dönüşleri |
| [hafta-11](hafta-11/) | İkili öbek ve öncelik kuyruğu |
| [hafta-12](hafta-12/) | Çizge gösterimleri, BFS ve DFS |
| [hafta-13](hafta-13/) | Ağırlıklı çizgeler ve Dijkstra algoritması |
| [hafta-14](hafta-14/) | Tasarım ve deney sonuçlarının savunulması |
| [ek-a](ek-a/) | Ek A: 0/1 çanta problemi ve dinamik programlama |
| [ek-f](ek-f/) | Ek F: Sıralama algoritmaları başvuru kataloğu |

## Örnekleri çalıştırma

Her haftanın klasöründe Python dosyasını `python`, Java kaynak dosyasını `java` ile çalıştırın. C# için aynı klasörde `dotnet run` komutunu kullanın. `optional` klasörleri ek alıştırmalar içerir.

Ek F'deki sıralama örneklerinde Java ve C# için ortak kayıt türü `Entry` dosyasındadır. Örneğin hızlı sıralama için depo kökünden şu komutları kullanabilirsiniz.

```sh
cd ek-f
python quick_sort.py
javac --release 25 Entry.java QuickSort.java
java QuickSort
dotnet run
```

Başka bir C# örneğini seçmek için `dotnet run --property:StartupObject=MergeSort` komutunda ilgili sınıf adını kullanın.

Deney betikleri uzun sürebilir. Hafta 7 ve Ek F ölçüm betikleri aynı klasördeki kayıtlı JSON sonuçlarını günceller. Hafta 8 deneyi sonuçları depo kökündeki `data` klasörüne yazar.

## 1. hafta · Katalogda doğrusal arama

[Python](hafta-01/catalog.py) · [Java](hafta-01/Catalog.java) · [C#](hafta-01/Catalog.cs)

Bir kitap numarası katalogda birden fazla kez geçiyorsa ilk eşleşmenin sıfırdan başlayan indeksini bulun. Eşleşme yoksa sonuç `-1` olmalı.

Depo kökünden Python ile çalıştırmak için

```sh
python hafta-01/catalog.py
```

JDK 25 ile çalıştırmak için

```sh
java hafta-01/Catalog.java
```

C# için `dotnet run --project hafta-01` komutunu kullanın.

Üç program da `[41, 12, 41, 73]` dizisinde `41` arar ve `0` yazdırır. Arama değerini değiştirerek şu sonuçları kontrol edin.

| Aranan numara | Beklenen indeks |
| --- | --- |
| 41 | 0 |
| 12 | 1 |
| 73 | 3 |
| 9 | -1 |

**Alıştırma** — Son eşleşmenin indeksini döndürecek biçimde algoritmayı değiştirin. 41 için sonuç ne olur? Aramayı hangi koşulda erken bitirebilirsiniz?

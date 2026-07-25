# Niric

> Niri Configuration Compiler

Niric, [Niri Wayland compositor](https://github.com/YaLTeR/niri) için
modüler yapılandırma yönetimi ve derleme sistemidir.

Tek ve büyük bir yapılandırma dosyasını yönetmek yerine Niric, Niri
ayarlarını bağımsız modüllere ayırmanıza, bağımlılıkları otomatik çözmenize,
değişiklikleri doğrulamanıza, yapı geçmişi oluşturmanıza ve yapılandırmayı
güvenli şekilde dağıtmanıza olanak sağlar.

---

# Genel Bakış

Modern masaüstü yapılandırmaları zamanla büyüyebilir.

Bir Niri yapılandırması şunları içerebilir:

- Monitör ayarları
- Girdi ayarları
- Pencere kuralları
- Layout ayarları
- Animasyonlar
- Klavye kısayolları
- Başlangıç komutları
- Ortam değişkenleri
- Özel scriptler

Her şeyi tek dosyada yönetmek zamanla zorlaşır.

Niric, yapılandırma yönetimini kontrollü bir derleme sürecine dönüştürür.

```
Kaynak Dosyalar

↓

Tarama

↓

Doğrulama

↓

Bağımlılık Çözümleme

↓

Derleme

↓

Geçmiş Kaydı

↓

Dağıtım

↓

Niri Yeniden Yükleme
```

---

# Neden Niric?

Geleneksel yapılandırma yönetiminde birçok sorun vardır:

- Büyük yapılandırma dosyaları yönetilemez hale gelir
- Bölümler arasındaki bağımlılıklar belirsiz olur
- Değişiklikler masaüstü ortamını bozabilir
- Geri alma sistemi yoktur
- Önceki çalışan yapılandırmalar kaybolur
- Yeni değişiklikleri denemek risklidir

Niric bu sorunları yapılandırmayı bir derleme süreci olarak ele alarak çözer.

---

# Özellikler

## Modüler Yapılandırma

Yapılandırmanızı mantıksal modüllere ayırabilirsiniz.

Örnek:

```
modules/

├── environment.kdl
├── outputs.kdl
├── input.kdl
├── layout.kdl
├── animations.kdl
├── window-rules.kdl
└── startup.kdl
```

Her dosya tek bir sorumluluğu temsil eder.

---

# Bağımlılık Yönetimi

Modüller birbirlerine bağımlılık tanımlayabilir.

Örnek:

`animations.kdl`

```kdl
// @name animations
// @require layout

animations {
    enable
}
```

Niric doğru yükleme sırasını otomatik olarak belirler.

Örnek:

```
variables

↓

layout

↓

animations
```

Manuel sıralama gerekmez.

---

# Doğrulama Sistemi

Niric dağıtımdan önce yapılandırmayı kontrol eder.

Kontroller:

- Eksik modüller
- Geçersiz metadata
- Aynı isimli modüller
- Döngüsel bağımlılıklar
- Bozuk gereksinimler
- Geçersiz yapılandırma yapısı

Hatalı bir yapılandırma aktif hale getirilemez.

---

# Yapı Geçmişi

Her başarılı derleme saklanır.

Örnek:

```
output/

├── build-000001.kdl
├── build-000002.kdl
├── build-000003.kdl
└── active.kdl
```

Her yapı daha sonra geri yüklenebilir.

---

# Geri Alma Sistemi

Herhangi bir eski yapılandırma geri yüklenebilir.

Örnek:

```bash
niric rollback 15
```

İşlem:

```
build-000015.kdl

↓

active.kdl

↓

Dağıtım

↓

Niri yeniden yükleme
```

Rollback tekrar derleme yapmaz.

---

# İzleme Modu (Watch Mode)

Niric yapılandırma değişikliklerini takip edebilir.

Örnek:

```
layout.kdl düzenlenir

↓

Niric değişikliği algılar

↓

Derleme başlar

↓

Doğrulama yapılır

↓

Dağıtım yapılır

↓

Niri yeniden yüklenir
```

---

# Güvenli Dağıtım

Niric aktif yapılandırmayı doğrudan değiştirmez.

Dağıtım süreci:

```
Geçici yapı oluştur

↓

Doğrula

↓

Yapıyı kaydet

↓

Aktif yapıyı güncelle

↓

Dağıt

↓

Yeniden yükle
```

Bir hata oluşursa:

```
Önceki çalışan yapılandırma korunur.
```

---

# Checksum Sistemi

Niric gereksiz işlemleri önlemek için checksum kullanır.

Örnek:

```
Oluşturulan yapılandırma

↓

SHA256

↓

Karşılaştır

↓

Aynı mı?

↓

Yeniden yükleme yapma
```

Bu gereksiz Niri yeniden yüklemelerini azaltır.

---

# Proje Yapısı

Örnek:

```
niric/

├── niric.py
├── watcher.py
│
├── core/
│
├── commands/
│
├── modules/
│
├── binds/
│
├── themes/
│
├── scripts/
│
├── output/
│
├── cache/
│
├── tests/
│
├── README.md
├── README.tr.md
├── PROJECT.md
└── TASKS.md
```

---

# Klasör Açıklamaları

## core/

Ana motor bileşenlerini içerir.

Örnek:

```
scanner

validator

dependency resolver

builder

writer

deployment

history
```

---

## modules/

Niri yapılandırma modüllerini içerir.

Örnek:

```
layout.kdl

input.kdl

outputs.kdl
```

---

## binds/

Klavye ve fare kısayollarını içerir.

Örnek:

```
apps.kdl

windows.kdl

media.kdl

workspaces.kdl
```

---

## themes/

Görsel temaları içerir.

Örnek:

```
default.kdl

catppuccin.kdl

gruvbox.kdl
```

---

## scripts/

Niri tarafından kullanılan yardımcı scriptleri içerir.

Örnek:

```
wallpaper.sh

screenshot.sh
```

---

## output/

Oluşturulan derlemeleri içerir.

Örnek:

```
build-000001.kdl

build-000002.kdl

active.kdl
```

---

## cache/

Geçici çalışma verilerini içerir.

Örnek:

```
checksum

state.json

logs
```

Cache güvenle silinebilir.

---

# Yapılandırma Örneği

Modül:

```
modules/layout.kdl
```

```kdl
// @name layout
// @require variables

layout {
    gaps 8
}
```

Başka bir modül:

```
modules/animations.kdl
```

```kdl
// @name animations
// @require layout

animations {
    enable
}
```

Niric otomatik olarak:

```
variables

↓

layout

↓

animations
```

sırasını oluşturur.

---

# Komutlar

Planlanan komut arayüzü:

## Build

Yeni yapılandırma oluşturur.

```bash
niric build
```

---

## Validate

Dağıtım yapmadan kontrol eder.

```bash
niric validate
```

---

## Watch

Değişiklikleri otomatik takip eder.

```bash
niric watch
```

---

## Reload

Mevcut Niri yapılandırmasını yeniden yükler.

```bash
niric reload
```

---

## History

Geçmiş yapıları gösterir.

```bash
niric history
```

---

## Rollback

Eski bir yapıya döner.

```bash
niric rollback <id>
```

Örnek:

```bash
niric rollback 25
```

---

## Doctor

Sorun analizi yapar.

```bash
niric doctor
```

Kontroller:

- Eksik dosyalar
- İzinler
- Bağımlılıklar
- Niri kullanılabilirliği
- Yapılandırma yolları

---

## Theme

Tema yönetimi.

```bash
niric theme list
```

---

## Clean

Geçici dosyaları temizler.

```bash
niric clean
```

---

# Geliştirme Durumu

Mevcut durum:

```
Ön geliştirme aşaması
```

Tamamlananlar:

```
✓ Proje fikri

✓ Mimari tasarım

✓ Teknik dokümantasyon

✓ Geliştirme planı
```

Planlananlar:

```
□ Core modeller

□ Scanner

□ Metadata sistemi

□ Validator

□ Dependency resolver

□ Builder

□ History sistemi

□ Rollback

□ Deployment

□ CLI

□ Watch mode

□ Stabil sürüm
```

---

# Dokümantasyon

## PROJECT.md

Teknik proje tasarımıdır.

İçeriği:

- Mimari
- Bileşenler
- Veri akışı
- Güvenlik modeli
- Tasarım kararları
- Sürüm hedefleri

---

## TASKS.md

Geliştirme yol haritasıdır.

İçeriği:

- Geliştirme aşamaları
- Kodlama görevleri
- İlerleme takibi

---

# Tasarım Felsefesi

Niric şu prensipleri takip eder:

## Önce Güvenlik

Bozuk bir yapılandırma çalışan bir yapılandırmanın yerini alamaz.

---

## Deterministik Derleme

Aynı kaynak dosyalar her zaman aynı sonucu üretmelidir.

---

## Sorumlulukların Ayrılması

Her bileşenin tek ve açık bir görevi vardır.

---

## Kaynak Dosyalar Gerçektir

Oluşturulan dosyalar manuel düzenlenmemelidir.

---

## Her Zaman Geri Dönüş Mümkündür

Başarılı her durum tekrar yüklenebilir.

---

# Gelecek Fikirleri

İleride eklenebilecek özellikler:

- Yapılandırma karşılaştırması
- Build karşılaştırma sistemi
- Gelişmiş CLI
- İstatistik sistemi
- Grafik arayüz
- Uzaktan yedekleme
- Migration araçları

Bu özellikler ilk stabil sürüm için gerekli değildir.

---

# Sürüm Hedefleri

## v0.1

Temel çalışma:

```
✓ Modül yükleme

✓ Yapı oluşturma

✓ Temel doğrulama

✓ Dağıtım
```

---

## v0.2

Güvenlik özellikleri:

```
✓ Yapı geçmişi

✓ Checksum

✓ Rollback

✓ Daha iyi hata mesajları
```

---

## v0.3

Geliştirici deneyimi:

```
✓ Watch mode

✓ Doctor komutu

✓ Gelişmiş CLI
```

---

## v1.0

Stabil sürüm:

```
✓ Güvenilir build sistemi

✓ Stabil metadata yapısı

✓ Tam dokümantasyon

✓ Test sistemi

✓ Güvenli rollback

✓ Günlük kullanım desteği
```

---

# Felsefe

> Yapılandırma değişiklikleri kolay yapılmalı ve güvenli şekilde geri alınabilmelidir.

Niri masaüstü ortamını sağlar.

Niric ise daha iyi bir yapılandırma deneyimi sağlar.

---

# Lisans

Bu çalışma [MIT Lisansı](LICENSE) altında lisanslanmıştır.
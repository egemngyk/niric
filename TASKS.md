# Niric — Görevler

---

## Phase 0 — Kurulum

- [x] Repository oluşturuldu
- [x] Python ortamı kuruldu (uv, .venv, .python-version)
- [x] pyproject.toml oluşturuldu
- [x] Proje yapısı oluşturuldu (src/, sandbox/)
- [x] `niric.py` CLI giriş noktası (`--help` çalışıyor olmalı)
- [x] `src/core/config.py` — yollar ve sabitler
- [x] `src/core/logger.py` — INFO, WARNING, ERROR, DEBUG
- [x] `src/core/console.py` — colors, symbols, status
- [x] `src/core/workspace.py` — workspace hazırlama ve kontrol sistemi

---

## Phase 1 — Modeller

- [x] `src/models/result.py` — Result modeli
- [x] `src/models/context.py` — BuildContext modeli
- [x] `src/models/module.py` — Module modeli
- [x] `src/models/build.py` — Build metadata modeli

---

## Phase 2 — Scanner

- [x] `src/core/scanner.py`
  - [x] Module dosyalarını keşfet
  - [x] Bind dosyalarını keşfet
  - [x] Theme dosyalarını keşfet
  - [x] Scripts dosyalarını keşfet
  - [x] Gizli ve geçici dosyaları atla
- [x] Scanner testleri

---

## Phase 3 — Metadata Parser

- [x] Module metadata oku (@name, @require, @optional, @enabled)
- [x] Bind metadata oku
- [x] Theme metadata oku
- [x] Script metadata oku
- [x] Metadata nesnelerini oluştur
- [ ] Parser testleri

---

## Phase 4 — Validator

- [ ] `src/core/validator.py`
  - [ ] Eksik modülleri tespit et
  - [ ] Döngüsel bağımlılıkları tespit et
  - [ ] Yinelenen isim, bind ve değişken çakışmalarını tespit et
  - [ ] Boş veya okunamayan dosyaları tespit et
  - [ ] Geçersiz theme referansını tespit et
- [ ] Validator testleri

---

## Phase 5 — Dependency Resolver

- [ ] `src/core/dependency.py`
  - [ ] Topological sort
  - [ ] Döngüsel bağımlılık tespiti
  - [ ] Eksik bağımlılık tespiti
- [ ] Dependency resolver testleri

---

## Phase 6 — Builder

- [ ] `src/core/builder.py`
  - [ ] Modülleri çözülmüş sırayla birleştir
  - [ ] Header ve ayraç ekle
  - [ ] Theme uygula
  - [ ] Bind'ları ekle
  - [ ] Sonucu string olarak döndür (dosya yazma yok)
- [ ] Builder testleri

---

## Phase 7 — Writer ve Git Entegrasyonu

- [ ] `src/core/writer.py` — output dosyasını yaz, active'i güncelle
- [ ] `src/core/git.py` — git entegrasyonu
  - [ ] Workspace'in bir git repo olup olmadığını kontrol et
  - [ ] Build sonrası otomatik commit at
  - [ ] `git diff` ile değişiklik tespiti (değişiklik yoksa build'i atla)
  - [ ] `niric history` → `git log --oneline` çıktısı
  - [ ] `niric rollback <commit>` → `git checkout <commit> -- output.kdl`
- [ ] Git entegrasyonu testleri

---

## Phase 8 — Deployment

- [ ] `src/core/deployment.py` — active build'i `~/.config/niri/config.kdl`'e kopyala
- [ ] `src/core/reload.py` — `niri msg reload` çalıştır, sonucu yakala
- [ ] `src/core/notifications.py` — masaüstü bildirimleri
- [ ] Deployment testleri

---

## Phase 9 — Theme Desteği

- [ ] `src/core/theme.py`
  - [ ] Aktif theme'i bul
  - [ ] Theme dosyasını doğrula
  - [ ] Yükle ve builder'a aktar
- [ ] Theme testleri

---

## Phase 10 — CLI

- [ ] `niric.py` içindeki tüm komutlar
  - [ ] `build`
  - [ ] `build -m "mesaj"` — custom commit mesajı
  - [ ] `watch`
  - [ ] `validate`
  - [ ] `reload`
  - [ ] `history` — git log çıktısı
  - [ ] `rollback <commit>` — git checkout ile geri al
  - [ ] `theme list`
  - [ ] `theme set <isim>`

---

## Phase 11 — Watcher

- [ ] `src/core/watcher.py`
  - [ ] Workspace'teki dosya değişikliklerini izle
  - [ ] Değişiklikte build tetikle
  - [ ] Alakasız değişiklikleri atla

---

## Phase 12 — v1.0

- [ ] Tüm phase'ler tamamlandı
- [ ] Tüm testler geçiyor
- [ ] README tamamlandı
- [ ] Gerçek Niri kurulumunda test edildi
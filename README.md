# AYRATMA BLOX FRUIT — Script Hub

GitHub Pages üzerinde çalışan statik Lua script hub / loader sitesi.

## Kurulum

1. Bu klasörü GitHub'da `AYRATMABLOXFRUIT` adlı public repoya yükle.
2. `index.html` içindeki `CONFIG.user` değerini GitHub kullanıcı adınla değiştir.
3. Repo → **Settings → Pages → Deploy from branch → `main` / `/ (root)`** seç.
4. Site adresi: `https://KULLANICI.github.io/AYRATMABLOXFRUIT/`

## Erişim

- Site açılırken erişim anahtarı ister (varsayılan: `ayratma`).
- Anahtarı değiştirmek için `index.html` içindeki `CONFIG.keyHash` değerini, yeni
  anahtarın SHA-256 özetiyle değiştir:
  `printf 'YENI_ANAHTAR' | sha256sum`

## Script ekleme

Scriptler `scripts/` altında **paketlenmiş** (XOR'lu sayı dizisi) olarak durur; böylece
raw dosyayı açan biri doğrudan kaynak kodu göremez, sadece executor çalıştırınca
gerçek Lua kodu çözülür.

1. Gerçek Lua kodunu `AYRATMABLOXFRUIT-src/<ad>.lua` olarak kaydet.
2. Paketle:
   ```bash
   python3 tools/pack.py ../AYRATMABLOXFRUIT-src/farm.lua scripts/farm.lua
   ```
3. `index.html` içindeki `SCRIPTS` listesine bir satır ekle:
   ```js
   { name: "Farm", file: "farm.lua", desc: "Otomatik farm." },
   ```
4. Commit + push et (GitHub Pages birkaç saniyede yenilenir).

## Loadstring formatı

```lua
loadstring(game:HttpGet("https://raw.githubusercontent.com/KULLANICI/AYRATMABLOXFRUIT/main/scripts/ornek.lua"))()
```

## Not

GitHub Pages statik olduğu için "sadece şu executor'lar görebilsin" **sunucu taraflı**
olarak garanti edilemez. Burada yapılan: site kilidi + scriptlerin paketlenmesi; normal
tarayıcıdan kaynak kod okunamaz, ancak işini bilen biri paketi yine çözebilir.

# AYRATMA BLOX FRUIT — Script Hub

GitHub Pages üzerinde çalışan statik Lua script hub / loader sitesi.

## Kurulum

1. Bu klasörü GitHub'da `AYRATMABLOXFRUIT` adlı public repoya yükle.
2. `index.html` içindeki `CONFIG.user` değerini GitHub kullanıcı adınla değiştir.
3. Repo → **Settings → Pages → Deploy from branch → `main` / `/ (root)`** seç.
4. Site adresi: `https://KULLANICI.github.io/AYRATMABLOXFRUIT/`

## Script ekleme

1. Lua dosyanı `scripts/` klasörüne koy (ör. `farm.lua`).
2. `index.html` içindeki `SCRIPTS` listesine bir satır ekle:

```js
{ name: "Farm", file: "farm.lua", desc: "Otomatik farm." },
```

## Loadstring formatı

```lua
loadstring(game:HttpGet("https://raw.githubusercontent.com/KULLANICI/AYRATMABLOXFRUIT/main/scripts/ornek.lua"))()
```

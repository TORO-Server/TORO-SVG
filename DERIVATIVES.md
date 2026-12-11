# ロゴの正本と派生物

TORO Server のロゴの正本は、このリポジトリの `svg/TORO.svg` である。各所で使う画像は、すべてこのファイルから機械的に生成した派生物とする。同じ画像を手で複製して複数箇所へ置くことはしない。

## 派生物の生成

`derivatives/` フォルダーには、正本から生成した画像と `manifest.json` が入っている。生成には `tools/generate_derivatives.py` を使う。要るものは Python 3 と cairosvg と Pillow である。

```sh
python3 tools/generate_derivatives.py
```

`manifest.json` には、正本の SHA-256 ハッシュと、生成した各ファイルの SHA-256 ハッシュが記録される。使用中の画像が現在の正本と一致しているかは、生成し直してハッシュを比べるか、使用中のファイルのハッシュを `manifest.json` の記録と比べて確認する。

## 派生物の一覧と使い先の制約

| ファイル | 形式と寸法 | 使い先と制約 |
| :--- | :--- | :--- |
| `icon-1024.png` | PNG、1024×1024 | Discord のアプリケーションアイコンの素材。Discord 側の設定は開発者ポータルで行う |
| `icon-512.png` | PNG、512×512 | Discord のサーバーアイコン、PWA のアイコン、サイトのロゴ画像 |
| `icon-192.png` | PNG、192×192 | PWA のアイコン |
| `icon-180.png` | PNG、180×180 | Apple のタッチアイコン |
| `maskable-512.png` | PNG、512×512 | PWA のマスカブルアイコン。ロゴを70パーセントに縮小し、安全領域へ収めている |
| `server-icon-64.png` | PNG、64×64 | Minecraft のサーバーアイコン。Minecraft の仕様で 64×64 の PNG に限られる |
| `server-icon-64-inverse.png` | PNG、64×64 | Minecraft のサーバーアイコンの色反転版。`server-icon-64.png` の各ピクセルの色を反転して生成する |
| `lgbtoro-64.png` | PNG、64×64 | Minecraft のサーバーアイコンの虹色版。生成元は `svg/LGBTORO.svg` である |
| `favicon-32.png` | PNG、32×32 | ブラウザーのファビコン |
| `favicon.ico` | ICO、16×16 と 32×32 と 48×48 を同梱 | ブラウザーのファビコン |

SVG をそのまま使える場所では、派生物ではなく正本の `svg/TORO.svg` を使う。

## 地図向けの派生デザイン

3D 地図のアイコンは、文字が TORO 3D Map となる派生デザインであり、生成元は `svg/TORO-3DMap.svg` である。字形は正本と同じ Newsreader Light のアウトラインで、正本の配置を地図向けに組み替えている。`manifest.json` では生成元が `svg/TORO-3DMap.svg` であることを各ファイルへ記録している。

## 正本のデザイン

文字は Newsreader Light の字形をアウトライン化したパスで保持しているため、表示する環境のフォントには依存しない。左半分は黒地に白文字、右半分は白地に黒文字で、分割の位置は横幅の中央である。

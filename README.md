# FreewayGo 高速神器 · 官方網站

為台灣道路設計的導航與測速提醒 App 官網，提供產品介紹、支援、隱私政策及帳號與資料刪除申請方式。

**[開啟官網](https://quiveryang.github.io/freewaygo-website/)** ·
[支援中心](https://quiveryang.github.io/freewaygo-website/support/) ·
[隱私權政策](https://quiveryang.github.io/freewaygo-website/privacy/) ·
[帳號與資料刪除](https://quiveryang.github.io/freewaygo-website/delete-account/)

本 repository 只包含公開官網的 HTML、CSS、JavaScript、介紹圖片與部署文件，**不包含 FreewayGo App 原始碼**。

## 內容

| 目錄 | 用途 |
| --- | --- |
| `site/` | GitHub Pages 唯一發布目錄，包含 6 個 HTML 頁面、圖片、搜尋引擎資訊與廣告驗證副本。 |
| `.github/workflows/pages.yml` | 驗證後自動部署到 GitHub Pages。 |
| `.github/ISSUE_TEMPLATE/` | 公開官網問題與內容建議表單。 |
| `scripts/check_site.py` | 公開檔案允許清單、站內連結與 metadata 檢查。 |
| `docs/PUBLISHING.md` | 商店可填網址、AdMob 根目錄與後續更新方式。 |
| `docs/CONTENT_SOURCES.md` | 圖片、政策與產品內容來源。 |

## 本機預覽

不需安裝 npm 套件，使用 Python 3.9 以上即可。

```sh
python3 scripts/check_site.py
python3 -m http.server 4173 --directory site
```

開啟 `http://localhost:4173/`。合併至 `main` 後，GitHub Actions 會自動發布。

## 聯絡與資料申請

- 開發及營運：yangmenglin
- Email：[yangmenglin1119.work@gmail.com](mailto:yangmenglin1119.work@gmail.com)
- 個人資料、刪除申請與安全問題請用 Email，不要貼在公開 Issues。

## 上架與授權

目前下載區標示「準備上架」，待正式商店連結取得後再更新。商店網址與尚待確認的產品事項，請見 [上架及維護說明](docs/PUBLISHING.md)。

網站及品牌素材保留所有權利；第三方資料適用原授權，詳見 [LICENSE](LICENSE) 與[資料來源頁](https://quiveryang.github.io/freewaygo-website/sources/)。

# 上架網址與官網維護

## 可填入商店的網址

| 欄位 | 網址 |
| --- | --- |
| 官網 / Marketing URL / Developer website | https://quiveryang.github.io/freewaygo-website/ |
| Support URL | https://quiveryang.github.io/freewaygo-website/support/ |
| Privacy Policy URL | https://quiveryang.github.io/freewaygo-website/privacy/ |
| Account deletion URL | https://quiveryang.github.io/freewaygo-website/delete-account/ |

這份網站完成了網頁與聯絡管道，沒有自動送出商店審查、修改商店後台或變更 App 內設定。

## AdMob 根目錄

AdMob 依商店列出的網站「網域」尋找 `/app-ads.txt`，不會沿用 `/freewaygo-website/` 子目錄。

- 驗證位置：`https://quiveryang.github.io/app-ads.txt`
- 根目錄來源：[QuiverYang/QuiverYang.github.io](https://github.com/QuiverYang/QuiverYang.github.io)
- 本 repo 的 `site/app-ads.txt` 保留相同副本；修改發布商聲明時，兩處都要更新。
- 根網站首頁導向本官網；根網站不含 App 原始碼。
- 更換網域時，必須在新網域根目錄重新提供檔案，再確認 AdMob 的檢索結果。

## 正式送審前需完成的產品事項

- 正式 App Store、Google Play 商品頁成立後，將首頁下載區及支援 FAQ 的「準備上架」改為真實連結與狀態。
- 確認商店名稱與官網並列的「FreewayGo / 高速神器」一致。
- 以實際送審版本核對隱私政策與商店資料揭露；目前政策本文是既有的 2026-11-26 版本。若新增例如行車平穩度的感測資料處理，需同步更新政策與揭露。
- 本網站提供 Email 刪除申請管道。若 App 可建立帳號，仍需確認 App 內也有商店要求的明顯帳號刪除入口；外部網頁不會自動補上 App 功能。
- 確認能收到支援及刪除申請信件，並具備驗證身分、刪除關聯資料及回覆使用者的作業方式。
- 若 App 繼續連到原 Firebase 隱私政策，後續更新要同步兩份政策，避免內容不同。
- 在 AdMob 後台檢查 `app-ads.txt` 檢索與驗證狀態。HTTP 200 不代表 AdMob 已完成驗證。

## 更新網站

直接修改 `site/` 內的 HTML、CSS、JS 或介紹圖片；不需安裝套件。

```sh
python3 scripts/check_site.py
python3 -m http.server 4173 --directory site
```

本機開啟 `http://localhost:4173/`。內頁使用相對連結，可部署在 GitHub Pages 的專案子路徑；404 頁使用正式專案路徑。

送到 `main` 後，GitHub Actions 會先檢查公開檔案清單、站內連結、錨點、基本 metadata 與常見金鑰格式，再只上傳 `site/` 目錄。新增公開檔案時，先審查用途與內容，再更新 `scripts/check_site.py` 的明確允許清單。

網站使用靜態 HTML，沒有表單後端、分析追蹤、外部字型或資料庫。Email 按鈕只開啟使用者的郵件程式。

## 權利與公開範圍

本 repo 公開的是官網檔案、部署設定及維護文件。App 原始碼、簽章檔、憑證與後端設定不應加入；`.gitignore` 和部署目錄是輔助措施，推送前仍須檢查 `git diff --cached`。

此 repo 未授予開源再利用授權，詳見 `LICENSE`。第三方資料依各自授權，官網提供資料來源頁。

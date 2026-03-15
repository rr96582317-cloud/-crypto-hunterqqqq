# 🏹 「現貨 10% 獵手」部署圖文指南

這份指南將協助您在 **1 分鐘內** 完成部署，並取得您的專屬網址。

---

### 📦 第一步：準備檔案
請確保您已下載並解壓縮我提供的 `crypto_scanner_v2.zip`。您會看到以下三個關鍵檔案：
- `app.py` (核心程式碼)
- `requirements.txt` (套件清單)
- `README.md` (說明文件)

---

### 🐙 第二步：上傳到 GitHub (圖解流程)

1.  **登入 GitHub**：前往 [github.com](https://github.com/)。
2.  **建立新儲存庫 (New Repository)**：
    - 點擊右上角的 `+` 號，選擇 `New repository`。
    - **Repository name**: 填入 `crypto-hunter`。
    - **Public/Private**: 選擇 `Public` (公開)。
    - 點擊最下方的 **`Create repository`**。
3.  **上傳檔案**：
    - 在新頁面中，點擊 **`uploading an existing file`**。
    - 將解壓後的 `app.py`、`requirements.txt`、`README.md` 三個檔案**拖進去**。
    - 點擊下方的綠色按鈕 **`Commit changes`**。

> **💡 小提醒**：確保這三個檔案都在根目錄（不要放在資料夾內）。

---

### 🚀 第三步：在 Streamlit Cloud 啟動 (圖解流程)

1.  **前往部署頁面**：登入 [share.streamlit.io](https://share.streamlit.io/deploy)。
2.  **填寫設定**：
    - **Repository**: 選擇您的 `您的帳號/crypto-hunter`。
    - **Branch**: 選擇 `main` (或 `master`)。
    - **Main file path**: 填入 `app.py`。
3.  **點擊部署**：
    - 點擊 **`Deploy!`** 按鈕。

---

### ✅ 第四步：測試與收獲
- **網址生成**：大約 1 分鐘後，您會看到一個類似 `https://crypto-hunter.streamlit.app` 的網址。
- **立即掃描**：點擊網頁上的 **「🔥 立即掃描 500 檔幣種」**。
- **Telegram 通知**：如果掃描到符合條件的幣種，您的 Telegram 應該會立即收到訊息！

---

### 🛠️ 常見問題
- **如果網頁報錯？** 請檢查 `requirements.txt` 內是否有 `ccxt`、`pandas`、`pandas-ta`、`requests`、`streamlit`。
- **Telegram 沒反應？** 請確認您的 `TG_TOKEN` 和 `TG_CHAT_ID` 是否正確，且機器人已啟動 (對它輸入過 `/start`)。

祝您獵取 10% 獲利順利！🚀

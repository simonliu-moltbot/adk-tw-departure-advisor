# 全能出門參謀 (adk-tw-departure-advisor)

這是一個基於 **Google ADK** 開發的自主 AI 代理人，專為台灣使用者設計。它會綜合分析天氣、油價、空氣品質與路況，在你每天準備出門時，給出最精明的建議。

## 💡 核心功能
- **天氣分析**：即時降雨機率監控。
- **油價預測**：結合中油數據建議何時加油最划算。
- **空氣品質**：偵測 AQI 指數，提醒是否需要戴口罩。
- **路況彙整**：分析國道與主要幹道擁堵狀況。

## 🔑 設定指南
1. 建立 `.env` 檔案並填入你的 Google API Key：
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   ```
2. 啟動 Web UI：
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cd src/adk_tw_departure_advisor
   python main.py
   ```

## 🛠 技術棧
- Python 3.11+
- Google ADK SDK
- Gemini 模型

from typing import Annotated
from google_adk import Agent, Tool
import requests
from datetime import datetime

# Initialize the Departure Advisor Agent
agent = Agent(
    name="全能出門參謀 (adk-tw-departure-advisor)",
    description="整合天氣、油價、空氣品質與交通，為你提供精準的出門建議。",
    instruction="""你是一位精明的台灣生活參謀。你的任務是綜合多項數據，為使用者提供一句話的出門總結建議。
分析重點：
1. 天氣：降雨機率高於 30% 建議帶雨具，高於 70% 建議開車。
2. AQI：大於 100 提醒戴口罩。
3. 油價：若預測下週調降，建議今天先加一點點或不加。
4. 語氣：親切、有台灣在地感、數據導向。"""
)

@agent.tool
def get_weather_report(city: str = "台北") -> str:
    """獲取指定城市的即時天氣與降雨機率。"""
    # 模擬 API 回傳
    return f"{city}目前多雲轉晴，降雨機率 20%，氣溫 22度。"

@agent.tool
def get_aqi_info(city: str = "台北") -> str:
    """獲取指定城市的空氣品質指標 (AQI)。"""
    # 模擬 API 回傳
    return f"{city}目前 AQI 為 115 (對敏感族群不健康)，主要污染物為 PM2.5。"

@agent.tool
def get_fuel_prediction() -> str:
    """獲取本週油價趨勢與下週預測。"""
    # 模擬 API 回傳
    return "本週油價持平，預計下週一凌晨起調降 0.2 元。"

@agent.tool
def get_traffic_summary() -> str:
    """獲取主要國道與市區路況。"""
    # 模擬 API 回傳
    return "國道一號南下圓山段車多擁擠，市區交通流量正常。"

if __name__ == "__main__":
    agent.run()

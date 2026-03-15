import streamlit as st
import ccxt
import pandas as pd
import pandas_ta as ta
import requests
from datetime import datetime
import time

# --- 用戶已提供的 Telegram 參數 ---
TG_TOKEN = "8224467786:AAHp6bJrfCWjNi_qYPKteYdhc7RzF2-2ezg"
TG_CHAT_ID = "1303259816"

def send_msg(text):
    url = f"https://api.telegram.org/bot{TG_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": TG_CHAT_ID, "text": text, "parse_mode": "Markdown"}, timeout=5)
    except:
        pass

# 網頁設定
st.set_page_config(page_title="現貨 10% 獵手 (穩定版)", layout="wide")
st.title("🏹 10% 爆發預警系統 (07:00-22:00)")
st.info("系統提示：已針對大量掃描進行優化，若掃描中請勿頻繁點擊按鈕。")

# 初始化交易所
@st.cache_resource
def get_exchange():
    return ccxt.binance()

exchange = get_exchange()

# 掃描邏輯
@st.cache_data(ttl=60)
def scan_500():
    try:
        tickers = exchange.fetch_tickers()
        symbols = [s for s in tickers if '/USDT' in s and 'UP/' not in s and 'DOWN/' not in s]
        symbols = sorted(symbols, key=lambda x: tickers[x]['quoteVolume'], reverse=True)[:500]
    except Exception as e:
        st.error(f"獲取市場數據失敗: {e}")
        return pd.DataFrame()

    hits = []
    
    # 使用單一容器避免頻繁渲染 DOM 導致 JavaScript 報錯
    progress_container = st.empty()
    status_container = st.empty()
    
    for i, s in enumerate(symbols):
        try:
            # 每 50 檔更新一次進度，減少 DOM 操作頻率
            if i % 10 == 0:
                progress_val = (i + 1) / len(symbols)
                progress_container.progress(progress_val)
                status_container.text(f"正在掃描: {s} ({i+1}/{len(symbols)})")
            
            # 獲取 K 線
            ohlcv = exchange.fetch_ohlcv(s, '5m', 50)
            if not ohlcv: continue
            
            df = pd.DataFrame(ohlcv, columns=['t','o','h','l','c','v'])
            vol_ma = df['v'].rolling(20).mean().iloc[-1]
            curr_v, curr_p, open_p = df['v'].iloc[-1], df['c'].iloc[-1], df['o'].iloc[-1]
            
            # 偵測爆發前兆：量增 3 倍，漲幅處於 1.5%~3% (提前 10 分鐘訊號)
            if curr_v > vol_ma * 3 and 0.015 < (curr_p/open_p - 1) < 0.03:
                msg = (f"🚀 *【10% 爆發預警】*\n💎 幣種: `{s}`\n"
                       f"📍 *分批進場:*\n- 第一批 (30%): `{curr_p}`\n- 第二批 (70%): `{curr_p * 0.992}`\n"
                       f"🎯 *分批賣出:*\n- 目標 A (+4%): `{curr_p * 1.04}`\n- 目標 B (+10%): `{curr_p * 1.10}`\n"
                       f"🛑 *止損:* `{curr_p * 0.96}`")
                send_msg(msg)
                hits.append({"幣種": s, "現價": curr_p, "狀態": "🔥 通知已發送"})
        except:
            continue
            
    # 清除進度顯示
    progress_container.empty()
    status_container.empty()
    
    return pd.DataFrame(hits)

st.markdown("---")
if st.button('🔥 立即掃描 500 檔幣種'):
    now = datetime.now().hour
    if 7 <= now < 22:
        with st.spinner('正在獵取 10% 爆發標的...'):
            res = scan_500()
            if not res.empty:
                st.success(f"獵取成功！找到 {len(res)} 個標的。")
                st.table(res)
            else:
                st.info("目前無符合條件標的，請稍後再試。")
    else:
        st.warning(f"目前時間 {datetime.now().strftime('%H:%M')}，為休息時段 (22:00-07:00)。")

st.markdown("---")
st.caption("註：本工具僅供技術分析參考，現貨交易請務必嚴格執行止損。")

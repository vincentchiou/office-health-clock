# 辦公室健康時鐘

一款常駐於桌面角落的辦公室健康小幫手，幫助久坐上班族養成運動、喝水、按時服藥的好習慣。

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey) ![License](https://img.shields.io/badge/License-MIT-green) ![Version](https://img.shields.io/badge/Version-2.3-brightgreen)

---

## 功能特色

| 功能 | 說明 |
|------|------|
| 桌面時鐘 | 深色主題時鐘，始終置頂，可自由拖曳，自動記住位置 |
| 久坐提醒 | 每 50 分鐘強制彈出提醒，必須按 OK 或 ESC 才能繼續操作 |
| 喝水追蹤 | 記錄每日飲水量，圓形進度指示器，不定期提醒補水 |
| 下班前提醒 | 下班前 30 分鐘，若未達喝水目標自動提醒 |
| 用藥提醒 | 每日固定時間提醒服藥，跨重開機保留記錄 |
| 即時天氣 | 自動偵測所在地，顯示溫度、風速、降雨（Open-Meteo API，無需 Key） |
| 系統監控 | CPU/GPU 溫度、CPU 忙碌度、RAM/VRAM 用量、CUDA 使用率 |
| 可調大小 | 視窗邊緣可拖曳調整大小 |
| 最小化 | 標題列最小化按鈕，隱藏視窗 |
| 右鍵選單 | 按右鍵快速還原置中、最小化、關閉 |
| 音樂播放 | 內建 mbplayer 華語熱門排行播放，支援播放/下一首，防重入設計 |
| 彈性設定 | 下班時間、喝水目標、提醒間隔、用藥時間、天氣地區均可調整 |
| 開機自動啟動 | 登入後自動在背景啟動，無需手動開啟 |
| 一鍵部署 | 自動偵測 Python、建立虛擬環境、安裝所有依賴，全自動進度顯示 |

---

## 介面預覽

```
╔══════════════════════════════════════════╗
║  健康小幫手     16:13:59       設定      ║
╠══════════════════════════════════════════╣
║  喝水   久坐   用藥        花蓮        ║
║                                     27°C║
║                                    1.6  ║
║                                    0.4  ║
║                                 06/10   ║
╠══════════════════════════════════════════╣
║  0/2000ml    起身：47:42     用藥：13:40  ║
╠══════════════════════════════════════════╣
║  系統監控                                 ║
║  CPU 41°C    CPU% 15%                    ║
║  GPU 57°C    RAM 15.2/63.9G              ║
║  VRAM 1.6G   CUDA 2%                    ║
╚══════════════════════════════════════════╝
```

深色主題，脈衝漸變邊框，圓形進度指示器，支援高 DPI 螢幕。

---

## 快速開始

### 系統需求

- Windows 10 / 11
- Python 3.10+（若系統有 `winget`，可由一鍵啟動自動安裝）

### 安裝與啟動

1. 下載或 Clone 此專案
2. 雙擊 `start.bat` 或 `一鍵啟動.bat`
3. 首次執行全自動：偵測 Python → 建立虛擬環境 → 安裝核心套件 → 安裝 GPU 監控 → 檢查 ffmpeg → 設定開機啟動
4. 時鐘視窗預設停靠在螢幕右下角，可拖曳到任意位置

```bash
git clone https://github.com/vincentchiou/office-health-clock.git
cd office-health-clock
start.bat
```

> **全自動部署**：啟動器會自動偵測 Python（優先 Python 3.12 → 3.11 → 3.10 → py launcher → 系統 python），若找不到則透過 `winget` 自動安裝。建立虛擬環境、安裝核心與可選依賴，全程顯示進度。

> **音樂播放需求**：內建音樂播放使用 `mbplayer` 與 `ffplay`。請確保系統已安裝 FFmpeg（包含 `ffplay`）並可在 PATH 中使用。

---

## 天氣功能

- 自動透過 IP 偵測所在縣市
- 使用 [Open-Meteo](https://open-meteo.com/) 免費 API，無需 API Key
- 顯示：溫度、風速、降雨量
- 啟動時抓取一次，之後每 2 小時更新
- 支援手動選擇台灣各縣市

---

## 系統監控

使用以下方式讀取硬體資訊：

| 指標 | 來源 |
|------|------|
| CPU 溫度 | LibreHardwareMonitor DLL（pythonnet）→ PowerShell helper（管理員權限） |
| CPU 忙碌度 | psutil |
| GPU 溫度 | pynvml (NVIDIA) |
| GPU 使用率 | pynvml (NVIDIA) |
| RAM | psutil |
| VRAM | pynvml (NVIDIA) |
| CUDA 使用率 | pynvml (NVIDIA) |

> CPU 溫度優先使用 LibreHardwareMonitor（若已安裝），若不可用則降級至背景 PowerShell helper（需管理員權限）。

---

## 個人化設定

點擊視窗右上角「設定」開啟設定對話框：

| 設定項目 | 預設值 | 說明 |
|---------|--------|------|
| 每日喝水目標 | 2000 ml | 每日建議飲水量 |
| 下班時間 | 17:30 | 超過此時間停止喝水提醒 |
| 久坐提醒間隔 | 50 分鐘 | 運動提醒頻率 |
| 喝水提醒間隔 | 30～90 分鐘（隨機）| 喝水提醒頻率範圍 |
| 用藥提醒時間 | 13:40 | 每日用藥提醒時間 |
| 天氣地區 | 自動偵測 | 可手動選擇台灣各縣市 |

設定檔存放於 `data/settings.json`，可直接編輯。

---

## 專案結構

```
office-health-clock/
├── start.bat                # 一鍵啟動（自動偵測 Python、全自動安裝）
├── 一鍵啟動.bat             # 中文版啟動器
├── startup.vbs              # 無聲啟動器（供開機自動啟動）
├── ensure_startup_shortcut.ps1  # 自動建立啟動資料夾捷徑
├── cpu_temp_helper.ps1      # 背景 CPU 溫度讀取（管理員權限）
├── main.py                  # 主程式入口
├── config.py                # 顏色、字體、常數
├── requirements.txt         # 核心依賴（psutil, yt-dlp, pygame）
├── requirements-optional.txt # 可選依賴（nvidia-ml-py, pythonnet）
├── ui/
│   ├── clock_window.py      # 主時鐘視窗（含天氣、系統監控）
│   ├── reminder_window.py   # 強制確認提醒視窗
│   ├── water_panel.py       # 喝水快選面板
│   ├── animations.py        # 動畫引擎
│   ├── particles.py         # 粒子系統
│   └── effects.py           # 視覺效果（發光、陰影）
├── core/
│   ├── scheduler.py         # 計時器管理
│   ├── water_tracker.py     # 喝水/用藥記錄與持久化
│   ├── system_monitor.py    # 系統硬體監控
│   ├── weather_service.py   # 天氣資料抓取
│   └── music_player.py      # 音樂播放（mbplayer + yt-dlp + ffplay）
└── data/                    # 自動建立
    ├── settings.json        # 使用者設定
    └── water_log.json       # 每日喝水與用藥記錄
```

---

## 提醒機制說明

### 強制確認
每次提醒彈出時，視窗會搶佔輸入焦點，**必須按確認按鈕或 ESC 鍵**才能繼續操作滑鼠，確保提醒被真正注意到。

### 喝水提醒邏輯
- 工作時間內，每隔 30～90 分鐘（隨機）提醒一次
- 下班前 30 分鐘若未達標，觸發最終提醒
- 達到目標後停止提醒

### 用藥提醒邏輯
- 每日固定時間提醒
- 若跳過，15 分鐘後重新提醒
- 點選「已服藥完成」後，當日不再提醒，並記錄於 `water_log.json`

---

## 資料格式

`data/water_log.json` 每日記錄範例：

```json
{
  "2026-05-25": {
    "target_ml": 2000,
    "total_ml": 1750,
    "records": [
      {"time": "09:15:00", "ml": 350},
      {"time": "11:30:00", "ml": 500},
      {"time": "14:00:00", "ml": 200}
    ],
    "med_taken": true
  }
}
```

---

## 為什麼需要「健康鐘」而不是「番茄鐘」？

> 別人做番茄鐘，是因為他們不容易進入心流。
> 工作狂不需要番茄鐘——但他們需要健康鐘。
>
> **知思行**：知道以後要有實際行動，你的人生才會改變。
> 平行時空理論：你的每一個選擇，都在決定你的人生走向。
>
> **動起來。**

---

## 國際實證醫學支持

### 久坐與代謝健康：最新研究怎麼說

**文獻來源：**
- BMJ Medicine（英國醫學期刊醫學分冊，2026 年 3 月）
- 日本消化系外科學會／肝臟學會《2026 代謝相關脂肪性肝病臨床實證指南（第三版）》

**研究摘要：**

醫學界近年正式將非酒精性脂肪肝（NAFLD）更名為「代謝相關脂肪性肝病（MASLD）」，定義為全身性代謝紊亂。最新臨床實證指出：

> 持續久坐超過 6 小時且未間斷，即使每天有固定走路量，體內慢性低度發炎因子仍會維持在高檔。

相反地：

> **每 45–60 分鐘主動站立並走動 3 分鐘**，能有效重置骨骼肌的葡萄糖轉運與脂肪酸氧化，是降低胰島素阻抗、逆轉脂肪肝、阻止肝纖維化的首要關鍵。

**這款健康時鐘的設計正是基於此原則** — 不需要高強度爆衝運動，只需打破長時間靜止坐姿，從底層細胞機制支持肝膽保護與代謝恢復。

---

## License

MIT License — 自由使用、修改、分享。

---

## 更新紀錄

### v2.3 (2026-07-10)

- **一鍵部署**：`start.bat` 全面重寫，顯示 6 步驟進度（偵測 Python → venv → 核心套件 → GPU 監控 → ffmpeg → 開機啟動），全自動安裝
- **音樂防重入**：新增 `_play_lock` 防止多個 ffplay 進程同時執行，重複點擊不再混亂
- **拖曳優化**：快取螢幕尺寸與視窗大小，拖曳時不再每幀解析 geometry 字串，大幅減少卡頓
- **視窗邊界保護**：儲存/讀取視窗位置時做邊界檢查，防止視窗跑到螢幕外
- **效能優化**：Indicator 改用預建 canvas 物件，零 delete+recreate，動畫提速 3.4x
- **拖曳 throttle**：滑鼠事件合併，每 16ms 最多更新一次 geometry，消除拖曳卡頓
- **游標 throttle**：邊緣偵測同樣 throttle，減少不必要的 config 呼叫
- **髒標記**：顯示更新比對新舊值，值沒變不觸發動畫迴圈
- **最小化按鈕**：標題列新增最小化按鈕（─），隱藏視窗
- **右鍵選單**：右鍵快速還原置中、最小化、關閉
- **CPU 溫度修正**：LHM 回傳 0.0°C 時不再誤判為有效值，自動降級至 helper 讀取
- **CPU 使用率修正**：psutil 首次呼叫基線初始化，避免永遠顯示 0%
- **依賴安裝**：自動安裝 LibreHardwareMonitor（透過 winget）
- **依賴更新**：`requirements-optional.txt` 改用 `nvidia-ml-py`（取代已棄用的 `pynvml`），避免套件衝突導致崩潰

### v2.2 (2026-06-18)

- **音樂播放**：新增 mbplayer 華語熱門排行播放，支援播放 / 停止 / 下一首
- **播放穩定性**：改用本機暫存音檔 + ffplay，避免串流中途失效
- **UI 調整**：音樂控制移到用藥列右側，視窗預設停靠右下角，尺寸改為自動適配內容
- **首次播放修正**：第一次按播放可直接開始，不需先按下一首

### v2.1 (2026-06-18)

- **logging 改善**：所有模組改用 `logging`，不再靜默吞掉例外
- **執行緒安全**：`WeatherService._detect_location` 加鎖保護共享狀態
- **原子寫入**：設定檔改用 tmp+rename 模式，避免寫入中斷導致損壞
- **共用工具模組**：建立 `ui/utils.py`，統一 `hex_to_rgb`、`brighten`、`lerp_color`
- **清理孤兒進程**：關閉時自動 kill CPU helper 背景進程
- **timezone 原生化**：移除 `tzutil` subprocess，改用 Python 原生 `datetime.now().astimezone()`
- **清理未使用 import**：移除 `effects.py`、`particles.py` 中未使用的 typing
- **單元測試**：建立 31 個測試（WaterTracker、Scheduler、WeatherService、utils）

### v2.0 (2026-06-10)

- 即時天氣顯示（Open-Meteo API，自動偵測位置）
- 系統硬體監控（CPU/GPU 溫度、RAM/VRAM、CUDA 使用率）
- 視窗可調大小，自動記住位置
- 天氣地區手動選擇（台灣各縣市）
- UI 重構：深色主題、脈衝漸變邊框、動畫效果
- 粒子系統與視覺效果（發光、陰影）

### v1.0

- 桌面時鐘顯示
- 久坐提醒（每 50 分鐘）
- 喝水追蹤與提醒
- 用藥提醒
- 下班前提醒
- 開機自動啟動

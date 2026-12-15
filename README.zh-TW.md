# MCP TWFood

[![PyPI version](https://img.shields.io/pypi/v/mcp-twfood)](https://pypi.org/project/mcp-twfood/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-twfood)](https://pypi.org/project/mcp-twfood/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-twfood)](https://github.com/asgard-ai-platform/mcp-twfood/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-twfood)](https://github.com/asgard-ai-platform/mcp-twfood/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-twfood)](https://github.com/asgard-ai-platform/mcp-twfood/commits/main)

[MCP (Model Context Protocol)](https://modelcontextprotocol.io/) 伺服器，串接 **twfood.cc** — 台灣農產品批發市場即時行情資料平台。提供 6 個 AI 可呼叫工具，搜尋品項、查詢每日/每週/每月/每年交易資料，以及跨市場價格比較。

[English](README.md)

## 功能特色

- **6 個 MCP 工具** — 品項搜尋、4 種時間粒度交易查詢、跨市場比較
- **無需認證** — 使用 twfood.cc 公開 API，無需任何憑證
- **歷史資料** — 年度彙總可追溯至 1996 年
- **16+ 批發市場** — 跨市場交易量與價格比較
- **2,000+ 品項** — 蔬菜、水果、花卉、進口品

## 前置需求

- Python 3.10+
- 無需 API 憑證（公開資料）

## 快速開始

### 安裝

```bash
pip install mcp-twfood
```

或使用 uvx（免安裝）：

```bash
uvx mcp-twfood
```

或從原始碼安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-twfood.git
cd mcp-twfood
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 搭配 Claude Code

開啟專案目錄時會自動發現 `.mcp.json`。也可以透過 Claude CLI 加入伺服器：

```bash
claude mcp add --transport stdio twfood -- mcp-twfood
```

### 搭配 Claude Desktop

從原始碼 checkout 使用時，新增至 `~/Library/Application Support/Claude/claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "twfood": {
      "command": "python",
      "args": ["/path/to/mcp-twfood/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/path/to/mcp-twfood"
      }
    }
  }
}
```

### 搭配 Cursor

新增至 Cursor MCP 設定：

```json
{
  "mcpServers": {
    "twfood": {
      "command": "python",
      "args": ["/path/to/mcp-twfood/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/path/to/mcp-twfood"
      }
    }
  }
}
```

### 驗證與啟動

```bash
# Test connection
python scripts/auth/test_connection.py

# Run all tool tests
python tests/test_all_tools.py

# Start MCP server
python mcp_server.py
```

## 使用範例

### 「我想知道上週高麗菜的批發價格」

> **你：** 我想知道上週高麗菜的批發價格

**AI 呼叫：**

```
search_products(keyword="高麗菜")
```

找到品項代碼 `LA1`，接著：

```
get_weekly_trades(item_code="LA1", start_date="2026/03/24")
```

**結果：** `SUCCESS` — 上週（第 14 週）高麗菜平均 **6.47 元/公斤**，總交易量 4,041,510 公斤。三月初以來價格從 5.76 元逐步上漲。

---

### 「全台各批發市場的高麗菜行情比較」

> **你：** 全台各批發市場的高麗菜行情比較

**AI 呼叫：**

```
get_market_history(item_code="LA1")
```

**結果：** `SUCCESS` — 回傳 17 個市場的交易量與價格時間序列。例如台北二平均 7.2 元/公斤，西螺鎮平均 5.1 元/公斤 — 地區差價一目瞭然。

---

### 「三月份金鑽鳳梨每天的批發價多少？」

> **你：** 三月份金鑽鳳梨每天的批發價多少？

**AI 呼叫：**

```
get_daily_trades(item_code="B2", start_date="2026/03/01")
```

**結果：** `SUCCESS` — 33 筆日資料。3/1：均價 28.02，最高 36.75，最低 20.02 元/公斤，交易量 126,913 公斤。整月價格在 20–37 元之間波動。

---

### 「草莓歷年來的價格變化？」

> **你：** 草莓歷年來的價格變化？

**AI 呼叫：**

```
get_yearly_trades(item_code="N1")
```

**結果：** `SUCCESS` — 自 1996 年起共 31 年資料。2000 年代初約 40 元/公斤，近年攀升至 80–98 元（2022: 97.8, 2023: 80.73, 2024: 81.86, 2025: 94.23 元/公斤）。

---

### 「香蕉近一年的月度走勢」

> **你：** 香蕉近一年的月度走勢

**AI 呼叫：**

```
get_monthly_trades(item_code="A1", start_date="2025/04/01")
```

**結果：** `SUCCESS` — 12 筆月度彙總，清楚呈現季節性價量變化，適合了解供應週期與採購規劃。

---

### 「有哪些鳳梨品種？」

> **你：** 有哪些鳳梨品種？

**AI 呼叫：**

```
search_products(keyword="鳳梨")
```

**結果：** `SUCCESS` — 找到 7 個品種：鳳梨-開英 (B1)、**鳳梨-金鑽鳳梨 (B2)**、鳳梨-香水鳳梨 (B3)、鳳梨-鳳梨花 (B4)、鳳梨-蜜鳳梨 (B5)、鳳梨-其他 (B9)，以及釋迦-鳳梨釋迦 (32)。

---

### 「最近蒜頭貴不貴？」

> **你：** 最近蒜頭貴不貴？幫我查一下

**AI 呼叫：**

```
search_products(keyword="蒜頭")
```

找到「大蒜-蒜頭」代碼 `SG5`，接著：

```
get_daily_trades(item_code="SG5", start_date="2026/03/01")
```

**結果：** `SUCCESS` — 回傳每日價格，可與近期趨勢比較，判斷現在買划不划算。

---

### 「哪個批發市場的高麗菜最便宜？」

> **你：** 哪個批發市場的高麗菜最便宜？

**AI 呼叫：**

```
get_market_history(item_code="LA1")
```

**結果：** `SUCCESS` — AI 分析 17 個市場的價格時間序列，找出價格持續較低的市場。中南部市場（如西螺鎮、溪湖鎮）通常比台北二便宜。

## 工具（6）

| 工具 | 說明 | 參數 |
|------|------|------|
| `search_products` | 搜尋 2,000+ 品項（依名稱或代碼） | `keyword` |
| `get_daily_trades` | 每日交易資料（交易量、均/高/低價） | `item_code`, `start_date` |
| `get_weekly_trades` | 每週交易彙總 | `item_code`, `start_date` |
| `get_monthly_trades` | 每月交易彙總 | `item_code`, `start_date` |
| `get_yearly_trades` | 每年交易彙總（可追溯至 1996） | `item_code` |
| `get_market_history` | 跨市場交易量與價格比較（約 17 市場） | `item_code` |

## 品項代碼參考

| 分類 | 前綴 | 範例 |
|------|------|------|
| 葉菜類 | `LA` | LA1（高麗菜） |
| 豆菜類 | `FB` | FB1 |
| 香辛類 | `SA` | SA3 |
| 果菜類 | `FJ` | FJ3 |
| 莖菜類 | `SB` | SB2 |
| 水果 | 各式 | A1（香蕉）、B2（鳳梨）、P1（芭樂）、N1（草莓） |
| 玫瑰 | `FR` | FR102 |
| 進口玫瑰 | `IR` | IR101 |

使用 `search_products` 可查詢任何品項的確切代碼。

## 架構

```
stdio (JSON-RPC 2.0)
  → mcp_server.py（入口）
    → app.py（FastMCP 單例）
      → tools/twfood_tools.py（@mcp.tool() — 6 個工具）
        → connectors/rest_client.py（HTTP GET + 重試）
          → auth/none.py（無認證 — 公開 API）
            → config/settings.py（twfood.cc 端點）
```

## 發布至 PyPI

本專案使用 GitHub Actions 自動發布至 PyPI。

### 設定（僅需一次）

1. **PyPI Trusted Publisher** — 前往 [pypi.org/manage/account/publishing](https://pypi.org/manage/account/publishing/) 新增：
   - PyPI 專案名稱：`mcp-twfood`
   - Owner：`asgard-ai-platform`
   - Repository：`mcp-twfood`
   - Workflow name：`publish.yml`
   - Environment name：`pypi`

2. **GitHub Environment** — Repo Settings > Environments > 新增 `pypi` 環境

### 發布

```bash
# 建立 tag 與 release — 自動觸發發布流程
gh release create v0.1.0 --title "v0.1.0 - Initial Release" --notes "初始版本，提供 6 個台灣農產品批發市場行情查詢工具"
```

## 貢獻

請參閱 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 資料來源與致謝

本 MCP 伺服器的資料來自 [**twfood.cc（當季好蔬果）**](https://www.twfood.cc/)，一個結合大數據與資料視覺化技術的台灣農產品批發市場即時價格資料平台。

- **網站：** https://www.twfood.cc/
- **資料授權：** 價格相關圖表採用 [Creative Commons BY-NC-ND 4.0 國際授權條款](https://creativecommons.org/licenses/by-nc-nd/4.0/)
- **資料來源：** 台灣批發市場交易紀錄（蔬菜、水果、花卉）

誠摯感謝 **twfood.cc（當季好蔬果）** 團隊將珍貴的農產品市場資料公開供大眾使用。他們的努力讓台灣農產品批發市場的資訊更加透明，惠及農民、貿易商、研究者與消費者。

> **注意：** 本專案為獨立的開源 MCP 伺服器，與 twfood.cc 無官方隸屬或背書關係。使用透過本伺服器取得的資料時，請遵守其資料授權條款。

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

MIT 授權僅適用於本 MCP 伺服器的原始碼。透過 twfood.cc 存取的農產品市場資料受其 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) 授權條款約束。

## Asgard 生態系

此伺服器是 [Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分，連接 AI 至電商、金融、政府開放資料、IoT、社群媒體等真實世界服務。

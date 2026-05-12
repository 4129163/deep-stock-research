# 📈 Deep Stock Research

> AI 驱动的 A 股 / 港股 / 美股深度基本面分析系统  
> 融合快速决策看板 + 8 步深度研究框架 + 专业 HTML 可视化报告

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

---

## 核心功能

### 三种分析模式

| 模式 | 命令 | 产出 |
|------|------|------|
| **快速决策** | `python main.py --stocks 600519` | AI 决策看板（评分/趋势/买卖点/风控） |
| **深度基本面** | `python main.py --stocks 600519 --deep-analysis` | 8 步框架完整研究报告（Markdown） |
| **深度+HTML报告** | `python main.py --stocks 600519 --deep-analysis --html-report` | 专业 HTML 可视化报告（ECharts 图表） |

### 8 步深度基本面分析框架

```
Step 0: 任务锁定         标的确认、周期定位、风格预判
Step 1: 宏观与周期定位    经济周期映射、政策扫描、核心矛盾
Step 2: 产业链深度拆解    产业链图谱、趋势三要素、价值链分布
Step 3: 公司筛选与质量评分 6 维度评分（100 分制）、正面筛选、负面排查
Step 4: 业绩弹性测算      弹性树、敏感度公式、三情景分析
Step 5: 风险分析          风险清单、5 个具体止损信号
Step 6: 估值与买卖时机    三档目标价、资金面/技术面、盈亏比量化
Step 7: 对标分析          对标公司对比、增长引擎切换
Step 8: 跟踪计划与综合结论 跟踪锚点、执行清单、五维综合评分
```

### HTML 报告特性

- 深色/浅色双主题一键切换
- ECharts K 线图（MA5/20/60 均线、红涨绿跌成交量）
- 主营业务构成环形饼图
- 评分条可视化、三情景分析卡片
- 止损信号清单、对标分析表格
- 响应式布局，浏览器直接打开

### 多市场支持

| 市场 | 代码格式 | 示例 |
|:----:|---------|------|
| A 股 | 6 位数字 | `600519`, `000858` |
| 港股 | hk + 数字 | `hk00700`, `hk09988` |
| 美股 | 字母代码 | `AAPL`, `MSFT` |

### 多数据源与 AI 模型

**数据源：** AkShare、Tushare、YFinance、Pytdx、Baostock、efinance（自动故障转移）

**AI 模型：** DeepSeek、Gemini、OpenAI 兼容、Claude、通义千问、Ollama 本地模型（通过 LiteLLM 统一调用）

**搜索服务：** SerpAPI、Tavily、Brave、Bocha、SearXNG（可选配置）

### 通知推送（可选）

支持企业微信、飞书、Telegram、Discord、Slack、邮件多渠道推送。

---

## 快速开始

### 1. 克隆

```bash
git clone https://github.com/4129163/deep-stock-research.git
cd deep-stock-research
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
cp .env.example .env
# 至少配置一个 AI 模型 API Key
```

编辑 `.env`，填入你的 API Key（以 DeepSeek 为例）：

```bash
DEEPSEEK_API_KEY=sk-your-key-here
STOCK_LIST=600519,hk00700,AAPL
```

### 4. 运行

**快速分析：**
```bash
python main.py --stocks 600519
```

**深度分析：**
```bash
python main.py --stocks 600519
# 深度分析由 AI 手动执行 8 步框架，使用 src/fundamental_analysis/ 模块生成
```

**生成 HTML 报告：**
```python
from src.html_report import generate_html_report

generate_html_report(
    stock_name="贵州茅台",
    stock_code="600519",
    md_content=md_text,
    kline_data=kline_data,
    business_data=business_data,
)
```

### 常用命令

```bash
python main.py                        # 分析全部自选股
python main.py --stocks 600519,AAPL   # 指定股票
python main.py --market-review        # 大盘复盘
python main.py --debug                # 调试模式
python main.py --dry-run              # 试运行（不调用 LLM）
python main.py --serve                # 启动 API 服务
```

---

## 项目结构

```
├── src/
│   ├── fundamental_analysis/     # 8 步深度基本面分析框架
│   │   ├── framework.py          # 步骤定义、评分维度
│   │   ├── prompts.py            # 各步骤 LLM 提示词
│   │   └── analyzer.py           # 分析引擎（评分/止损/情景 HTML）
│   ├── html_report/              # 专业 HTML 报告生成
│   │   ├── static/template.css   # 双主题 CSS 模板
│   │   ├── static/template.js    # ECharts JS 模板
│   │   └── __init__.py           # 报告生成器
│   ├── core/pipeline.py          # 分析管道编排
│   ├── analyzer.py               # LLM 分析引擎
│   └── ...                       # 数据源、通知、存储等
├── strategies/
│   ├── fundamental_analysis.yaml # 深度分析策略定义
│   ├── chan_theory.yaml          # 缠论策略
│   ├── wave_theory.yaml          # 波浪理论策略
│   └── ...                       # 共 12 个策略
├── docs/
│   ├── 分析框架.md               # 8 步方法论完整文档
│   ├── LLM_CONFIG_GUIDE.md       # LLM 配置指南
│   └── full-guide.md             # 完整配置与部署指南
├── SKILL.md                      # AI 工作流说明书
├── main.py                       # 主入口
├── server.py                     # FastAPI 服务
└── webui.py                      # Web 界面启动
```

---

## Python API 示例

```python
# 快速分析
from src.services.analyzer_service import analyze_stock
result = analyze_stock("600519")
print(result.operation_advice, result.sentiment_score)

# 深度分析框架
from src.fundamental_analysis import DeepFundamentalAnalyzer
analyzer = DeepFundamentalAnalyzer()
prompt = analyzer.generate_analysis_prompt("贵州茅台", "600519", "白酒")

# 生成 HTML 报告
from src.html_report import generate_html_report
generate_html_report(
    stock_name="贵州茅台",
    stock_code="600519",
    md_content=md_report,
    kline_data=kline_data,
    business_data=business_data,
)
```

---

## License

[MIT License](LICENSE)

## 免责声明

本项目仅供学习和研究使用，不构成任何投资建议。股市有风险，投资需谨慎。使用本项目产生的任何投资决策及其后果，均由使用者自行承担。

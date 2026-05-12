---
name: "stock_analyzer"
description: "分析股票和市场。支持快速决策分析、深度基本面8步研究和专业HTML报告生成。当用户说"分析XXX股票"、"研究XXX"、"生成报告"时调用。"
version: "3.0"
last_updated: "2026-05-12"
---

# 智能股票分析系统 v3.0

> 融合快速决策 + 深度基本面分析 + 专业HTML报告

---

## 三种分析模式

### 模式一：快速决策分析（默认）

调用 `src/services/analyzer_service.py`，快速生成AI决策看板。

**输出结构：**
- `core_conclusion`: 一句话总结、信号类型、仓位建议
- `data_perspective`: 技术数据、趋势状态、量能分析、筹码结构
- `intelligence`: 新闻、风险警报、积极催化剂
- `battle_plan`: 狙击点、仓位策略、风控清单

**参考:** [`analyze_stock`](src/services/analyzer_service.py)

### 模式二：深度基本面分析（8步框架）

调用 `src/fundamental_analysis/` 模块，按8步框架进行深度研究。

**分析流程：**

```
Step 0: 任务锁定（10行）     → 标的/周期/风格预判
Step 1: 宏观与周期定位（50行）  → 经济周期/核心矛盾
Step 2: 产业链深度拆解（100行） → 产业链图谱/价值链
Step 3: 质量评分（50行）     → 6维度评分/正面筛选/负面排查
Step 4: 弹性测算（80行）     → 弹性树/敏感度/三情景
Step 5: 风险分析（40行）     → 风险清单/5个止损信号
Step 6: 估值与时机（100行）   → 三档目标价/盈亏比量化
Step 7: 对标分析（60行）     → 对标对比/增长引擎
Step 8: 跟踪与结论（50行）    → 跟踪锚点/五维综合评分
```

**参考:** [`DeepFundamentalAnalyzer`](src/fundamental_analysis/analyzer.py)

### 模式三：专业HTML报告

调用 `src/html_report/` 模块，生成双主题ECharts可视化报告。

**特性：**
- 深色/浅色双主题切换
- ECharts K线图（MA5/20/60均线）
- 主营业务饼图 + 8步分析内容

**参考:** [`generate_html_report`](src/html_report/__init__.py)

---

## 使用方式

### CLI
```bash
python main.py --stocks 600519                    # 快速分析
python main.py --stocks 600519 --deep-analysis     # 深度分析
python main.py --stocks 600519 --deep-analysis --html-report  # 深度+HTML
```

### Python API
```python
from src.services.analyzer_service import analyze_stock
from src.fundamental_analysis import DeepFundamentalAnalyzer
from src.html_report import generate_html_report

# 快速分析
result = analyze_stock("600519")

# 深度分析
analyzer = DeepFundamentalAnalyzer()
prompt = analyzer.generate_analysis_prompt("贵州茅台", "600519", "白酒")

# 生成HTML报告
generate_html_report(stock_name="贵州茅台", stock_code="600519", md_content=text)
```

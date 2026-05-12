"""
专业HTML报告生成模块

基于 stock-analysis 项目的双主题ECharts报告设计，
生成本地HTML研究报告，可作为推送报告的增强补充。
"""

from __future__ import annotations

import json
import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)

_STATIC_DIR = Path(__file__).resolve().parent / "static"

# 数据占位符（供JS模板使用）
RAW_DATA_PLACEHOLDER = "__RAW_DATA_ARRAY__"
PIE_DATA_PLACEHOLDER = "__PIE_DATA_ARRAY__"


def _load_static(filename: str) -> str:
    """加载静态模板文件"""
    filepath = _STATIC_DIR / filename
    if filepath.exists():
        return filepath.read_text(encoding="utf-8")
    logger.warning("Static file not found: %s", filepath)
    return ""


def _build_kline_data(kline_records: List[Dict]) -> str:
    """
    将K线记录转换为ECharts数据数组
    格式: [[date, open, high, low, close, volume], ...]
    """
    if not kline_records:
        return "[]"
    data = []
    for r in kline_records[-240:]:  # 最多240条
        date = r.get("日期", r.get("date", ""))
        if isinstance(date, str) and len(date) >= 10:
            date = date[:10]
        open_v = r.get("开盘", r.get("open", 0))
        high = r.get("最高", r.get("high", 0))
        low = r.get("最低", r.get("low", 0))
        close = r.get("收盘", r.get("close", 0))
        volume = r.get("成交量", r.get("volume", 0))
        data.append([date, open_v, high, low, close, volume])
    return json.dumps(data, ensure_ascii=False)


def _build_pie_data(business_composition: List[Dict]) -> str:
    """将主营业务构成转换为ECharts饼图数据"""
    if not business_composition:
        # 返回默认样例数据
        return '[{ "name": "暂无数据", "value": 1 }]'
    items = []
    for item in business_composition[:6]:
        name = item.get("name", item.get("主营构成", "未知"))
        value = item.get("ratio", item.get("收入比例", 0))
        if isinstance(value, float) and value > 1:
            value = round(value, 2)
        items.append({"name": name, "value": value})
    return json.dumps(items, ensure_ascii=False)


def generate_html_report(
    stock_name: str,
    stock_code: str,
    md_content: str,
    kline_data: Optional[List[Dict]] = None,
    business_data: Optional[List[Dict]] = None,
    output_dir: Optional[str] = None,
) -> Optional[str]:
    """
    生成专业HTML研究报告

    Args:
        stock_name: 股票名称
        stock_code: 股票代码
        md_content: Markdown分析报告内容
        kline_data: K线数据列表
        business_data: 主营业务构成数据
        output_dir: 输出目录（默认: ./output）

    Returns:
        0生成的文件路径，失败返回None
    """
    if output_dir is None:
        from src.config import get_config
        config = get_config()
        output_dir = getattr(config, "output_dir", "./output")

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 从MD内容中提取关键信息
    title = f"{stock_name}（{stock_code}）深度研究"
    report_date = datetime.now().strftime("%Y-%m-%d")

    # 加载静态资源
    css_content = _load_static("template.css")
    js_content = _load_static("template.js")

    # 构建K线和饼图数据
    kline_json = _build_kline_data(kline_data or [])
    pie_json = _build_pie_data(business_data or [])

    # 注入数据到JS模板
    js_content = js_content.replace(RAW_DATA_PLACEHOLDER, kline_json)
    js_content = js_content.replace(PIE_DATA_PLACEHOLDER, pie_json)

    # 构建MD内容的HTML版本（基本转换）
    md_html = _md_to_html_simple(md_content)

    # 组装HTML
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<script src="https://cdn.jsdelivr.net/npm/echarts@5.5.1/dist/echarts.min.js"></script>
<style>
{css_content}
</style>
</head>
<body>

<nav class="top-nav">
  <div class="logo">
    <div class="logo-icon">📊</div>
    <span class="stock-name">{stock_name}</span>
    <span class="stock-code">{stock_code}</span>
  </div>
  <div class="nav-links">
    <a href="#hero">行情</a>
    <a href="#conclusion">结论</a>
    <a href="#charts">图表</a>
    <a href="#mission">任务</a>
    <a href="#macro">宏观</a>
    <a href="#chain">产业链</a>
    <a href="#quality">质量</a>
    <a href="#elasticity">弹性</a>
    <a href="#risk">风险</a>
    <a href="#valuation">估值</a>
    <a href="#compare">对标</a>
    <a href="#tracking">跟踪</a>
  </div>
  <button class="theme-toggle" id="themeToggle">🌙 深色模式</button>
</nav>

<div class="container">

  <div class="hero" id="hero">
    <div class="hero-price-block">
      <span class="hero-price" id="heroPrice">--</span>
      <span class="hero-change" id="heroChange">--</span>
    </div>
    <div class="hero-meta" id="heroMeta"></div>
    <div class="hero-tags" id="heroTags"></div>
  </div>

  <div class="conclusion-top" id="conclusion">
    <div class="big-verdict" id="bigVerdict">深度研究分析报告</div>
    <div class="verdict-detail" id="verdictDetail">{report_date} · {stock_code}</div>
  </div>

  <div class="card" id="charts">
    <div class="card-header">
      <div class="icon">📈</div>
      <h2>主营业务与K线分析</h2>
    </div>
    <div class="grid-2">
      <div id="chart-business-pie" style="height:360px;"></div>
      <div id="chart-kline-full" style="height:480px;"></div>
    </div>
    <div class="kpi-info-row" id="kpiRow">
      <div class="kpi-info-item"><div class="label">向上空间</div><div class="value" id="kpiUpside">--</div></div>
      <div class="kpi-info-item"><div class="label">盈亏比</div><div class="value" id="kpiRatio">--</div></div>
      <div class="kpi-info-item"><div class="label">目标价</div><div class="value" id="kpiTarget">--</div></div>
      <div class="kpi-info-item"><div class="label">研究周期</div><div class="value" id="kpiCycle">中线</div></div>
    </div>
  </div>

  <div class="content-analyze">
    {md_html}
  </div>

</div>

<footer>
  <p>⚠️ 本报告仅供学习研究参考，不构成任何投资建议</p>
  <p>数据来源: AkShare / 东方财富 / 新浪财经 • 报告生成: {report_date}</p>
  <p>Generated by Enhanced Stock Analysis System</p>
</footer>

<script>
{js_content}
</script>
</body>
</html>"""

    output_file = output_path / f"{stock_name}-{stock_code}-深度研究.html"
    output_file.write_text(html, encoding="utf-8")
    logger.info("HTML report generated: %s", output_file)

    return str(output_file)


def _md_to_html_simple(md_content: str) -> str:
    """
    简单将Markdown转为HTML
    仅供HTML报告中嵌入使用，完整的MD→HTML需要更复杂的渲染
    """
    if not md_content:
        return "<p>暂无分析内容</p>"

    lines = md_content.split("\n")
    html_parts = []
    in_table = False

    for line in lines:
        stripped = line.strip()

        # 跳过空行
        if not stripped:
            if in_table:
                html_parts.append("</tbody></table>")
                in_table = False
            html_parts.append("<br>")
            continue

        # 表格行
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped.split("|")[1:-1]]
            if "---" in stripped:
                continue  # 忽略分隔行
            if not in_table:
                html_parts.append('<table class="cons"><thead><tr>')
                for c in cells:
                    html_parts.append(f"<th>{c}</th>")
                html_parts.append("</tr></thead><tbody>")
                in_table = True
            else:
                html_parts.append("<tr>")
                for c in cells:
                    html_parts.append(f"<td>{c}</td>")
                html_parts.append("</tr>")
            continue

        # 关闭表格
        if in_table:
            html_parts.append("</tbody></table>")
            in_table = False

        # 标题
        if stripped.startswith("### "):
            html_parts.append(f"<h3>{stripped[4:]}</h3>")
        elif stripped.startswith("## "):
            html_parts.append(f"<h2>{stripped[3:]}</h2>")
        elif stripped.startswith("# "):
            html_parts.append(f"<h1>{stripped[2:]}</h1>")

        # 列表
        elif stripped.startswith("- ") or stripped.startswith("* "):
            text = stripped[2:]
            html_parts.append(f"<li>{text}</li>")

        # 代码块
        elif stripped.startswith("```"):
            html_parts.append("<pre><code>")

        # 普通段落
        else:
            # 处理加粗
            text = stripped.replace("**", "<strong>", 1)
            if "**" in text:
                text = text.replace("**", "</strong>", 1)
            # 处理内联代码
            text = text.replace("`", "<code>", 1)
            if "<code>" in text and "`" in text:
                text = text.replace("`", "</code>", 1)
            html_parts.append(f"<p>{text}</p>")

    if in_table:
        html_parts.append("</tbody></table>")

    return "\n".join(html_parts)

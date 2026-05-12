"""
深度基本面分析引擎
整合8步框架与现有分析流程
"""

from typing import Optional

from src.fundamental_analysis.framework import FundamentalAnalysisFramework
from src.fundamental_analysis.prompts import get_full_analysis_prompt


class DeepFundamentalAnalyzer:
    """
    深度基本面分析器

    基于8步框架对个股进行全面的基本面分析。
    可以作为现有分析流程的增强插件使用。
    """

    def __init__(self):
        self.framework = FundamentalAnalysisFramework()

    def generate_analysis_prompt(
        self,
        stock_name: str,
        stock_code: str,
        industry: str,
    ) -> str:
        """生成LLM分析提示词"""
        return get_full_analysis_prompt(stock_name, stock_code, industry)

    def get_framework_summary(self) -> dict:
        """返回框架概要信息"""
        return {
            "total_steps": len(self.framework.STEPS),
            "total_min_lines": self.framework.total_min_lines(),
            "steps": [
                {
                    "step": s.step,
                    "name": s.name,
                    "min_lines": s.min_lines,
                    "needs_search": bool(s.mcp_searches),
                }
                for s in self.framework.STEPS
            ],
        }

    def get_quality_scores_html(self, scores: dict) -> str:
        """
        生成评分条的HTML代码
        用于HTML报告中的可视化展示
        """
        html = '<div class="score-section">'
        for dim, info in self.framework.get_quality_dimensions().items():
            score = scores.get(dim, 0)
            pct = int(score / info["weight"] * 100) if info["weight"] > 0 else 0
            color_class = "high" if pct >= 70 else ("mid" if pct >= 40 else "low")
            html += f"""
            <div class="score-bar">
                <span class="score-label">{dim}</span>
                <div class="score-track">
                    <div class="score-fill {color_class}" style="width:{pct}%;"></div>
                </div>
                <span class="score-num">{score}/{info["weight"]}</span>
            </div>"""
        html += '\n</div>'
        return html

    def get_stop_loss_html(self, signals: list) -> str:
        """生成止损信号的HTML"""
        if not signals:
            return ""
        html = '<ul class="alert-list">\n'
        for signal in signals:
            html += f'    <li>🔴 {signal}</li>\n'
        html += "</ul>"
        return html

    def get_scenario_html(self, scenarios: dict) -> str:
        """
        生成三情景分析的HTML
        scenarios: {"pessimistic": {...}, "baseline": {...}, "optimistic": {...}}
        """
        mapping = {
            "pessimistic": ("悲观", "bear"),
            "baseline": ("基准", ""),
            "optimistic": ("乐观", "bull"),
        }
        html = '<div class="grid-3">\n'
        for key, (label, css_class) in mapping.items():
            s = scenarios.get(key, {})
            html += f"""    <div class="scenario {css_class}">
        <div class="prob">{s.get('probability', '--')}</div>
        <div class="scenario-label">{label}</div>
        <div class="scenario-val">{s.get('revenue', '--')}</div>
        <div class="scenario-val">{s.get('profit', '--')}</div>
    </div>\n"""
        html += "</div>"
        return html

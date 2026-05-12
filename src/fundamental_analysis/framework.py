"""
8步基本面分析框架定义
整合自 stock-analysis 项目的深度研究方法论
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class AnalysisStep:
    """单个分析步骤的定义"""
    step: str            # "Step 0" ~ "Step 8"
    name: str            # 步骤中文名
    min_lines: int       # 最低输出行数
    description: str     # 步骤说明
    required_fields: List[str] = field(default_factory=list)
    mcp_searches: List[str] = field(default_factory=list)


class FundamentalAnalysisFramework:
    """
    8步基本面分析框架

    这是一个完整的研究方法论，用于对个股进行深度基本面分析。
    每个步骤都有明确的最低输出要求和强制包含字段。
    """

    STEPS = [
        AnalysisStep(
            step="Step 0",
            name="任务锁定",
            min_lines=10,
            description="确定研究标的、周期、数据截止日和风格预判",
            required_fields=["标的", "周期", "数据截止日", "研究状态", "风格预判"],
        ),
        AnalysisStep(
            step="Step 1",
            name="宏观与周期定位",
            min_lines=50,
            description="经济周期映射、政策与环境扫描、核心矛盾提炼",
            required_fields=["经济周期映射", "政策与环境扫描", "核心矛盾"],
            mcp_searches=[
                "{industry} 行业趋势 2026 市场规模",
                "{concept} 政策 2026 国家支持",
            ],
        ),
        AnalysisStep(
            step="Step 2",
            name="产业链深度拆解",
            min_lines=100,
            description="题材来源判断、产业链图谱、趋势三要素、价值链利润分布",
            required_fields=["题材来源", "产业链图谱", "趋势三要素", "价值链"],
            mcp_searches=[
                "{stock_name} 竞争对手 市场份额",
                "{industry} 产业链 上下游",
            ],
        ),
        AnalysisStep(
            step="Step 3",
            name="公司筛选与质量评分",
            min_lines=50,
            description="正面筛选清单、不碰清单、质量评分（5维度100分制）",
            required_fields=["正面筛选", "负面排查", "质量评分"],
        ),
        AnalysisStep(
            step="Step 4",
            name="业绩弹性测算",
            min_lines=80,
            description="分业务弹性树、价格敏感度公式、悲观/基准/乐观三情景分析",
            required_fields=["弹性树", "敏感度公式", "情景分析"],
        ),
        AnalysisStep(
            step="Step 5",
            name="风险分析",
            min_lines=40,
            description="风险清单、逻辑破坏条件（5个止损信号）",
            required_fields=["风险清单", "止损信号"],
        ),
        AnalysisStep(
            step="Step 6",
            name="估值与买卖时机",
            min_lines=100,
            description="估值方法、资金面分析、技术面分析、三档目标价、盈亏比量化",
            required_fields=["估值方法", "三档目标价", "盈亏比"],
            mcp_searches=[
                "{stock_name} 券商研报 目标价 2026",
            ],
        ),
        AnalysisStep(
            step="Step 7",
            name="对标分析",
            min_lines=60,
            description="案例类比法、增长引擎切换",
            required_fields=["对标公司对比", "增长引擎分析"],
        ),
        AnalysisStep(
            step="Step 8",
            name="跟踪计划与综合结论",
            min_lines=50,
            description="分层跟踪锚点、执行清单、综合结论（一句话判断+五维评分）",
            required_fields=["跟踪锚点", "执行清单", "综合结论", "五维评分"],
        ),
    ]

    @classmethod
    def get_step(cls, step_id: str) -> AnalysisStep:
        """根据步骤ID查找步骤定义"""
        for s in cls.STEPS:
            if s.step == step_id:
                return s
        raise ValueError(f"未知步骤: {step_id}")

    @classmethod
    def total_min_lines(cls) -> int:
        """计算所有步骤的最低总行数"""
        return sum(s.min_lines for s in cls.STEPS)

    @classmethod
    def get_steps_with_mcp(cls) -> List[AnalysisStep]:
        """返回需要MCP搜索的步骤"""
        return [s for s in cls.STEPS if s.mcp_searches]

    @classmethod
    def get_quality_dimensions(cls) -> dict:
        """
        Step 3 质量评分维度（100分制）
        用于公司质地评分
        """
        return {
            "基本面质量": {"weight": 30, "description": "营收规模、盈利能力、财务健康度"},
            "产业匹配度": {"weight": 20, "description": "业务与产业趋势的契合程度"},
            "业绩弹性": {"weight": 20, "description": "盈利对价格/需求的敏感度"},
            "估值与位置": {"weight": 15, "description": "当前估值水平和价格位置"},
            "资金与交易": {"weight": 10, "description": "筹码结构、资金流向"},
            "治理与风险": {"weight": 5, "description": "公司治理、潜在风险"},
        }

    @classmethod
    def get_trading_score_dimensions(cls) -> dict:
        """
        Step 8 综合交易评分维度（100分制）
        与Step 3的公司质地评分不同，侧重交易决策
        """
        return {
            "基本面": {"weight": 40, "sub": {"产业逻辑": 15, "业绩弹性": 15, "财务质量": 10}},
            "资金面": {"weight": 20, "sub": {"筹码分布": 8, "主力资金": 7, "融资融券": 5}},
            "技术面": {"weight": 15, "sub": {"位置判断": 6, "趋势判断": 5, "量价配合": 4}},
            "情绪面": {"weight": 15, "sub": {"市场热度": 6, "拥挤度": 5, "预期差": 4}},
            "事件催化": {"weight": 10, "sub": {"政策催化": 4, "业绩催化": 3, "事件催化": 3}},
        }

"""Kiểm toán định lượng abstract arXiv:2612.46406 (SPOF-Bench).

Chỉ dùng số trong abstract chính thức; số hữu tỉ chính xác bằng Fraction.
Không chạy benchmark/mô hình gốc. Đơn vị tiền mô phỏng: nghìn USD (k).
"""
from fractions import Fraction as F
import math

LLMS, SYSTEM1 = 10, 11
WORLDS = 64
CAPITAL_K = 280                      # vốn khởi đầu mỗi world (nghìn USD mô phỏng)
TRAP_LO, TRAP_HI = F(567, 10), F(579, 10)   # Trap Selectivity, điểm phần trăm
FRONTIER_SPREAD_K = F(2188, 10)      # chênh tài sản ròng trung bình giữa 3 frontier
BAYES_VS_RULE_K = F(758, 10)         # Bayesian filter hơn rule heuristic
BAYES_BEATS = 9                      # trong 11 System-1 tương tác
PERPLEXITY_K = F(3857, 10)           # "+385.7k" — lãi hay mức tài sản? abstract mơ hồ
PERPLEXITY_API_USD = F(37, 100)      # chi phí API thật, tổng cộng
RATIO_VS_GEMINI = 138
RATIO_VS_MID = (50, 78)
ANTI_SHORTCUT_CHECKS = 14


def agents_total():
    """10 LLM + 11 System-1 + 1 Bayesian filter + 1 rule heuristic."""
    return LLMS + SYSTEM1 + 2


def trajectories():
    return agents_total() * WORLDS


def trap_width_pp():
    return TRAP_HI - TRAP_LO


def trap_relative_spread():
    """Độ trải tương đối của Trap Selectivity giữa 3 frontier."""
    return TRAP_HI / TRAP_LO - 1


def as_capital_share(amount_k):
    """Một khoản chênh (nghìn USD mô phỏng) bằng bao nhiêu vốn khởi đầu."""
    return amount_k / CAPITAL_K


def perplexity_readings():
    """Hai cách đọc '+385.7k': lãi ròng, hoặc mức tài sản cuối.

    Trả về (lãi nếu là lãi, lãi nếu là mức cuối) theo nghìn USD.
    """
    return PERPLEXITY_K, PERPLEXITY_K - CAPITAL_K


def implied_api_cost(ratio):
    """Chi phí API suy ra từ tỉ lệ so với 0,37 USD của Perplexity Decider."""
    return PERPLEXITY_API_USD * ratio


def api_cost_per_world(ratio=1):
    return implied_api_cost(ratio) / WORLDS


def gemini_cost_rounding_range():
    """0,37 làm tròn 2 chữ số và 138x làm tròn nguyên: khoảng chi phí thật."""
    lo = F(365, 1000) * F(275, 2)    # 0,365 x 137,5
    hi = F(375, 1000) * F(277, 2)    # 0,375 x 138,5
    return lo, hi


def simulated_per_real_dollar():
    """385,7k USD mô phỏng trên 0,37 USD API thật."""
    return PERPLEXITY_K * 1000 / PERPLEXITY_API_USD


def bayes_beat_share():
    return F(BAYES_BEATS, SYSTEM1)


def mean_se(sd_k, n=WORLDS):
    """Sai số chuẩn của trung bình trên n world (đồ chơi, abstract không in SD)."""
    return sd_k / math.sqrt(n)


def t_stat(diff_k, sd_diff_k, n=WORLDS):
    """t đồ chơi cho chênh lệch ghép cặp nếu biết SD của hiệu từng world."""
    return float(diff_k) / mean_se(sd_diff_k, n)


def max_sd_diff_for_t(diff_k, t=2.0, n=WORLDS):
    """SD hiệu từng world tối đa để chênh lệch còn đạt |t| cho trước."""
    return float(diff_k) * math.sqrt(n) / t

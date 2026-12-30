from fractions import Fraction as F
import spof_lab as s


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== 1. Quy mô thí nghiệm ==")
print(f"{s.LLMS} LLM + {s.SYSTEM1} System-1 + Bayesian filter + rule heuristic "
      f"= {s.agents_total()} agent x {s.WORLDS} world = {s.trajectories()} trajectory")
print(f"Vốn khởi đầu {s.CAPITAL_K}k USD mô phỏng/world; {s.ANTI_SHORTCUT_CHECKS} anti-shortcut check; "
      "tỉ lệ world 2-hop/3-hop không in")

print("\n== 2. Trap Selectivity giống nhau, tài sản chênh 78% vốn ==")
print(f"Trap Selectivity 3 frontier: 56,7-57,9 pp, rộng {float(s.trap_width_pp()):.1f} pp "
      f"({pct(s.trap_relative_spread())} tương đối)")
print(f"Chênh tài sản ròng trung bình {float(s.FRONTIER_SPREAD_K)}k = "
      f"{pct(s.as_capital_share(s.FRONTIER_SPREAD_K))} vốn khởi đầu, "
      f"tổng trên 64 world {float(s.FRONTIER_SPREAD_K) * 64:,.1f}k")
print("Tỉ lệ nền cấu thành selectivity (chấp nhận trap/tốt) không in; "
      "mức tài sản tuyệt đối của từng frontier cũng không")

print("\n== 3. Bayesian filter và rule heuristic ==")
print(f"Hơn rule heuristic {float(s.BAYES_VS_RULE_K)}k = {pct(s.as_capital_share(s.BAYES_VS_RULE_K))} vốn; "
      f"thắng {s.BAYES_BEATS}/{s.SYSTEM1} System-1 = {pct(s.bayes_beat_share())}")
print("2 System-1 trên filter không nêu tên — có gồm Perplexity Decider hay không không rõ; "
      "mức tài sản tuyệt đối của filter/heuristic không in")

print("\n== 4. '+385.7k' của Perplexity Decider: lãi hay mức cuối? ==")
gain, level_gain = s.perplexity_readings()
print(f"Nếu là lãi: +{float(gain)}k = {pct(s.as_capital_share(gain))} vốn, tài sản cuối 665,7k")
print(f"Nếu là mức cuối: lãi +{float(level_gain)}k = {pct(s.as_capital_share(level_gain))} vốn")
print(f"Hai cách đọc chênh nhau đúng vốn khởi đầu {s.CAPITAL_K}k; abstract không phân giải")

print("\n== 5. Chi phí API thật suy ra từ tỉ lệ ==")
print(f"Perplexity: 0,37 USD tổng = {float(s.api_cost_per_world()):.5f} USD/world")
print(f"Gemini 4 Neon suy ra: 0,37 x 138 = {float(s.implied_api_cost(138)):.2f} USD "
      f"({float(s.api_cost_per_world(138)):.3f} USD/world)")
lo, hi = s.gemini_cost_rounding_range()
print(f"  tính cả làm tròn: [{float(lo):.2f}, {float(hi):.2f}] USD")
print(f"GLM-5.4/Qwen4-Max suy ra: {float(s.implied_api_cost(50)):.2f}-{float(s.implied_api_cost(78)):.2f} USD")
print(f"385,7k mô phỏng / 0,37 thật = {float(s.simulated_per_real_dollar()):,.0f}x — "
      "hai loại USD không cùng thang")
print("Ngân sách probe 'matched' nhưng chi phí đô-la chênh 138x: công bằng theo probe, không theo tiền")

print("\n== 6. 64 world không kèm độ phân tán ==")
for sd in (100, 280, 500, 1000):
    print(f"SD hiệu/world đồ chơi {sd}k: SE = {s.mean_se(sd):.1f}k, "
          f"t của chênh 218,8k = {s.t_stat(s.FRONTIER_SPREAD_K, sd):.2f}")
print(f"Chênh 218,8k còn |t|>=2 chừng nào SD hiệu <= {s.max_sd_diff_for_t(s.FRONTIER_SPREAD_K):.1f}k/world")
print("Abstract không in SD/CI nào, nên ý nghĩa thống kê của mọi chênh lệch tài sản chưa kiểm được")

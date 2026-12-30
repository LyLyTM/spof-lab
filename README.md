# spof-lab

Kiểm toán định lượng abstract arXiv:2612.46406 — *SPOF-Bench:
Matched-Budget Evaluation of Multi-Hop Fourth-Party Risk Across LLM
Agents and System-1 Decision Models* (Zidan Zhu, nộp 29/12/2026).
Chỉ đọc abstract chính thức, không chạy benchmark/mô hình gốc; số hữu
tỉ chính xác bằng `Fraction`, thư viện chuẩn thuần.

## Khẳng định gốc trong abstract

Benchmark underwriting xác định trên đồ thị vendor ẩn 2-3 hop, vendor
đổi dây giữa kỳ không công bố; 14 anti-shortcut check, Monte Carlo
run-off chênh lệch replay offline 0.000000. **10 LLM tool-calling, 11
System-1, 1 Bayesian HMM filter** cùng ngân sách probe, **64 world ghép
cặp, vốn khởi đầu 280k USD mô phỏng**. Ba frontier (Gemini 4 Neon,
Claude Opus 5.5, GPT-6.3-Astra) Trap Selectivity gần như nhau
**56,7-57,9 pp** nhưng tài sản ròng trung bình chênh **218,8k USD mô
phỏng**. Bayesian filter hơn rule heuristic **+75,8k**, thắng **9/11**
System-1 tương tác; frontier dẫn đầu dưới drift 3-hop. Perplexity
Decider V1.2 (single-pass) ngang tài sản LLM tầm trung (**+385,7k USD
mô phỏng**) với chi phí API thật **0,37 USD** tổng — thấp hơn Gemini
4 Neon **138×**, thấp hơn GLM-5.4/Qwen4-Max **50-78×**.

## Phát hiện

- **Selectivity giống nhau, tiền chênh 78% vốn:** dải Trap Selectivity
  rộng 1,2 pp (2,12% tương đối) trong khi chênh tài sản 218,8k bằng
  78,14% vốn khởi đầu mỗi world. Đây đúng là luận điểm của bài (tư thế
  underwriting + kỷ luật thoát vị thế quyết định tiền), nhưng abstract
  không in tỉ lệ nền cấu thành selectivity, cũng không in mức tài sản
  tuyệt đối của từng frontier — chỉ in độ trải.
- **"+385.7k" mơ hồ đúng một vốn khởi đầu:** nếu là lãi, Perplexity
  lãi 137,75% vốn (cuối kỳ 665,7k); nếu là mức tài sản cuối, lãi chỉ
  37,75% (105,7k). Abstract không phân giải, và hai cách đọc đổi hẳn
  vị thế của nó so với chênh 218,8k của frontier.
- **Chi phí thật suy ra được, nhưng là tiền thật cạnh tiền mô phỏng:**
  0,37 × 138 = 51,06 USD cho Gemini 4 Neon (0,798 USD/world; tính cả
  làm tròn 50,19-51,94 USD), 18,50-28,86 USD cho hai LLM tầm trung,
  Perplexity 0,00578 USD/world. Tỉ lệ 385,7k mô phỏng / 0,37 thật ≈
  1.042.432× nghe ấn tượng nhưng hai loại USD không cùng thang: vốn
  280k là mô phỏng, 0,37 là hóa đơn thật.
- **"Matched budget" là matched probe, không matched đô-la:** cùng
  ngân sách probe nhưng chi phí chênh 138× nghĩa là công bằng theo số
  lần thăm dò, không theo tiền/compute. Kết luận "rẻ hơn 138×" và kết
  luận "cùng ngân sách" nói về hai ngân sách khác nhau.
- **Bayesian filter: +75,8k = 27,07% vốn, thắng 9/11 = 81,8%
  System-1** — nhưng 2 System-1 trên filter không nêu tên (có gồm
  Perplexity Decider không?), và mức tuyệt đối của filter/heuristic
  không in nên không đặt được filter lên cùng thang với frontier.
- **64 world, không một độ phân tán:** abstract không in SD/CI cho bất
  kỳ chênh lệch tài sản nào. Đồ chơi: chênh 218,8k còn |t| ≥ 2 chừng
  nào SD hiệu từng world ≤ 875,2k; nếu SD hiệu bằng vốn khởi đầu
  (280k) thì t ≈ 6,25, nếu 1.000k thì t ≈ 1,75. Ghép cặp world giúp,
  nhưng mức giúp không kiểm được từ abstract. Tỉ lệ world 2-hop/3-hop
  và số liệu riêng cho drift 3-hop ("frontier dẫn đầu") cũng không in.
- **Replay discrepancy "0.000000"** là khẳng định độ chính xác 6 chữ
  số thập phân không kèm đơn vị — kiểm được tính xác định của bộ máy,
  không nói gì về độ đúng của mô hình rủi ro.

## Chạy

```bash
python3 benchmark.py      # 6 bảng kiểm toán
python3 -m unittest       # 10 test
```

## English summary

A quantitative audit of the arXiv:2612.46406 abstract (SPOF-Bench).
Exact rational arithmetic shows the three frontier LLMs' Trap
Selectivity spans only 1.2 pp (2.12% relative) while their mean net
wealth differs by 218.8k simulated USD, 78.14% of the 280k starting
capital per world; the "+385.7k" for Perplexity Decider is ambiguous
by exactly one starting capital (137.75% gain if profit, 37.75% if a
final level); implied real API costs are 51.06 USD for Gemini 4 Neon
(50.19-51.94 allowing rounding) and 18.50-28.86 USD for mid-tier LLMs
against Perplexity's 0.37 USD total, so "matched budget" means matched
probes, not matched dollars; the Bayesian filter's +75.8k is 27.07% of
capital with 9/11 System-1 models beaten but the two above it unnamed;
and no dispersion is printed for any wealth difference over the 64
paired worlds.

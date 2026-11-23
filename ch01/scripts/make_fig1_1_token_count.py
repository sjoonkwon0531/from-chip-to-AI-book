"""Figure 1.1: 같은 뜻의 세 문장(영어, 중국어, 한국어)을 공개 토크나이저 다섯 개로 센 실측값.
측정: js-tiktoken 1.0.21(gpt2, cl100k_base, o200k_base), llama-tokenizer-js 1.2.2, llama3-tokenizer-js 1.2.0, 2026-11-21.
특수 토큰 제외, 라마 2는 앞 공백 규칙 적용."""
import numpy as np, matplotlib as mpl, sjfig
K, D, M = "#1A1A1A", "#4D4D4D", "#8C8C8C"
names = ["GPT-2\n(2019)", "GPT-4\n(2023)", "라마 2\n(2023)", "GPT-4o\n(2024)", "라마 3\n(2024)"]
en = np.array([38, 38, 42, 37, 38]); zh = np.array([125, 62, 69, 42, 45]); ko = np.array([165, 73, 123, 45, 48])
fig, (a, b) = sjfig.figure("note", width=120, height_mm=62, ncols=2, gridspec_kw={"width_ratios": [1.45, 1]})
x = np.arange(5); w = 0.26
for i, (v, fc, h, lab) in enumerate([(en, "white", "", "영어"), (zh, M, "", "중국어"), (ko, K, "", "한국어")]):
    a.bar(x + (i - 1) * w, v, w, color=fc, edgecolor=K, lw=0.6, hatch=h, label=lab)
a.set_xticks(x, names, fontsize=7.6)
a.set_ylabel("토큰 수")
a.set_ylim(0, 180)
a.legend(loc="upper right", fontsize=7.8)
for xi, v in zip(x, ko):
    a.text(xi + w, v + 3, str(v), ha="center", fontsize=7.2)
b.plot(x, ko / en, "o", color=K, mfc=K, ms=5, label="한국어")
b.plot(x, zh / en, "s", color=D, mfc="white", ms=5, label="중국어")
b.axhline(1, color=M, ls=":", lw=0.9)
b.set_xticks(x, names, fontsize=7.6)
b.set_ylabel("영어 대비 토큰 수 (배)")
b.set_ylim(0, 4.8)
b.legend(loc="upper right", fontsize=7.8)
sjfig.label_panels(fig, [a, b])
sjfig.audit(fig)
sjfig.save(fig, "fig1_1_token_count", "note", outdir=".")

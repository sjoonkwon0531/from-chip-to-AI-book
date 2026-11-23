"""1장 그림 1.2, 1.4, 1.5, 1.6, 1.7 (책의 그림 번호 기준) (그레이스케일, 최종 인쇄 폭 120 mm, Liberation Sans Narrow + Noto Sans CJK KR).
모든 수치는 본문과 같은 출처 또는 본문의 가상 계산에서 나온다. 텍스트 상자는 투명."""
import numpy as np
import matplotlib as mpl
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import sjfig

W = 120  # mm
K, D, M, L = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8"   # 검정, 진회색, 중회색, 연회색


def gray_style():
    mpl.rcParams["axes.prop_cycle"] = mpl.cycler(color=[K, D, M, L])


def box(ax, x, y, w, h, text, fc="none", ec=K, fs=8.5, lw=0.8, style="round,pad=0.02,rounding_size=0.08"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)


def arrow(ax, x0, y0, x1, y1, lw=0.9):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=8, lw=lw, color=K))


# ---------------------------------------------------------------- Figure 1.2
def fig1():
    fig, axes = sjfig.figure("note", width=W, height_mm=78, ncols=2,
                             gridspec_kw={"width_ratios": [1.25, 1]})
    gray_style()
    a, b = axes
    a.set_xlim(0, 10); a.set_ylim(0, 10); a.set_axis_off()
    a.text(5, 9.3, "“보고서를 요약해 줘”", ha="center", fontsize=9)
    arrow(a, 5, 8.7, 5, 7.9)
    toks = ["보고", "서를", "요약", "해", " 줘"]
    xs = [0.4, 2.3, 4.2, 6.1, 8.0]
    for x, t in zip(xs, toks):
        box(a, x, 6.7, 1.6, 1.0, t, fc=L)
    a.text(10, 7.2, "토큰", ha="right", va="center", fontsize=7.5, color=D, alpha=0)
    ids = ["40512", "18233", "71920", "2087", "90311"]
    for x, i in zip(xs, ids):
        arrow(a, x + 0.8, 6.6, x + 0.8, 5.9)
        a.text(x + 0.8, 5.45, i, ha="center", va="center", fontsize=8)
    for x in xs:
        arrow(a, x + 0.8, 5.0, x + 0.8, 4.3)
        rng = np.random.default_rng(int(x * 10))
        v = rng.uniform(0.15, 1.0, 6)
        for k, vv in enumerate(v):
            a.add_patch(mpl.patches.Rectangle((x + 0.35, 3.7 - k * 0.55), 0.9, 0.5,
                                              fc=str(1 - 0.75 * vv), ec=K, lw=0.4))
    a.text(0.0, 6.2, "", fontsize=7)
    a.text(5, 0.25, "토큰 → 번호 → 숫자 목록(임베딩)", ha="center", fontsize=8.5)
    # b: 2차원으로 줄인 의미 공간 (모식)
    pts = {"사과": (1.0, 4.2), "배": (2.1, 3.8), "포도": (0.9, 3.1),
           "보고서": (4.2, 1.2), "계약서": (4.8, 1.7), "회의": (3.8, 0.7),
           "은행(금융)": (4.4, 4.3), "은행(열매)": (1.6, 2.4)}
    for k_, (x, y) in pts.items():
        b.plot(x, y, "o", ms=4, color=K if "은행" not in k_ else D, mfc="white" if "은행" in k_ else K)
        b.text(x + 0.12, y + 0.15, k_, fontsize=8.5)
    b.set_xlim(0, 6.2); b.set_ylim(0, 5)
    b.set_xticks([]); b.set_yticks([])
    b.set_xlabel("의미 축 1"); b.set_ylabel("의미 축 2")
    for s in ("top", "right"):
        b.spines[s].set_visible(True)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig1_2_embedding", "note", outdir=".")


# ---------------------------------------------------------------- Figure 1.4
def fig2():
    words = ["보고서는", "문서는", "자료는", "내용은", "고양이는"]
    z = np.array([4.0, 3.2, 2.6, 2.2, -1.0])          # 가상의 점수
    fig, ax = sjfig.figure("note", width=W, height_mm=55)
    gray_style()
    x = np.arange(len(words)); w = 0.26
    for i, (T, fc, h) in enumerate([(0.5, K, ""), (1.0, M, ""), (2.0, "white", "////")]):
        p = np.exp(z / T); p /= p.sum()
        ax.bar(x + (i - 1) * w, p, w, color=fc, edgecolor=K, lw=0.6, hatch=h,
               label=f"온도 T = {T}")
    ax.set_xticks(x, words)
    ax.set_ylabel("다음 토큰이 될 확률")
    ax.set_ylim(0, 1.0)
    ax.legend(loc="upper right")
    sjfig.audit(fig)
    sjfig.save(fig, "fig1_4_softmax", "note", outdir=".")


# ---------------------------------------------------------------- Figure 1.5
def fig3():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=58, ncols=2)
    gray_style()
    C_train = 3.14e23                       # GPT-3 학습 연산량 (Brown 외 2020, 표 D.1)
    c_q = 2 * 175e9 * 1000                  # 질문 하나 (가상: 토큰 1,000개)
    q = np.logspace(5, 11, 200)
    a.loglog(q, c_q * q, color=K, lw=1.3, label="대답에 쓴 누적 연산")
    a.axhline(C_train, color=D, ls="--", lw=1.1, label="학습 연산 (한 번)")
    qx = C_train / c_q
    a.plot(qx, C_train, "o", color=K, mfc="white", ms=5)
    a.annotate(f"약 {qx/1e8:.0f}억 번", (qx, C_train), xytext=(qx * 6, C_train / 40),
               fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.6, color=K))
    a.set_xlabel("누적 질문 수")
    a.set_ylabel("연산 횟수")
    a.set_xlim(1e5, 1e11)
    a.legend(loc="upper left", fontsize=7.8)
    # b: 매개변수 하나당 학습 토큰 수
    names = ["GPT-3\n(2020)", "고퍼\n(2021)", "친칠라\n(2022)", "라마 3 405B\n(2024)"]
    N = np.array([175e9, 280e9, 70e9, 405e9])
    Dt = np.array([300e9, 300e9, 1.4e12, 15.6e12])
    r = Dt / N
    bars = b.bar(range(4), r, color=[M, M, K, D], edgecolor=K, lw=0.6)
    for i, v in enumerate(r):
        b.text(i, v + 1, f"{v:.1f}", ha="center", fontsize=8)
    b.axhline(20, color=K, ls=":", lw=0.9)
    b.text(0.5, 21.5, "약 20", ha="center", fontsize=8)
    b.set_xticks(range(4), names, fontsize=7.5)
    b.set_ylabel("매개변수 하나당 학습 토큰")
    b.set_ylim(0, 45)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig1_5_train_infer", "note", outdir=".")


# ---------------------------------------------------------------- Figure 1.6
def fig4():
    P, BW = 989, 3.35            # H100 SXM: BF16 밀집 약 989 TFLOPS, 3.35 TB/s
    fig, ax = sjfig.figure("note", width=W, height_mm=62)
    gray_style()
    I = np.logspace(-0.3, 4, 400)
    ax.loglog(I, np.minimum(P, I * BW), color=K, lw=1.5)
    ridge = P / BW
    ax.axvline(ridge, color=M, ls=":", lw=0.9)
    ax.text(ridge * 1.08, 1.6, f"꺾이는 점 약 {ridge:.0f}", fontsize=8.5, color=D)
    pts = [(1, "쓰기, 사용자 1명"), (100, "쓰기, 사용자 100명 묶음"), (3000, "읽기(프리필)")]
    for x, lab in pts:
        y = min(P, x * BW)
        ax.plot(x, y, "o", color=K, mfc="white", ms=5, zorder=3)
    ax.annotate("쓰기, 사용자 1명", (1, 3.35), xytext=(1.6, 1.2), fontsize=8.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.annotate("쓰기, 100명 묶음", (100, 335), xytext=(4.5, 420), fontsize=8.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.annotate("읽기(프리필)", (3000, 989), xytext=(900, 250), fontsize=8.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    ax.text(0.62, 30, "메모리 대역폭이\n속도를 정하는 구간", fontsize=8.5, color=D)
    ax.text(700, 1500, "계산 장치가 속도를 정하는 구간", fontsize=8.5, color=D, ha="center")
    ax.set_xlim(0.5, 1e4); ax.set_ylim(0.8, 3000)
    ax.set_xlabel("연산 강도 (연산/바이트)")
    ax.set_ylabel("낼 수 있는 성능 (TFLOPS)")
    sjfig.audit(fig)
    sjfig.save(fig, "fig1_6_roofline", "note", outdir=".")


# ---------------------------------------------------------------- Figure 1.7
def fig5():
    per_tok_gqa = 2 * 80 * 8 * 128 * 2          # 바이트, 라마 3 70B 구조
    per_tok_mha = per_tok_gqa * 8
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=58, ncols=2,
                               gridspec_kw={"width_ratios": [1.35, 1]})
    gray_style()
    n = np.linspace(0, 130_000, 300)
    a.plot(n / 1000, n * per_tok_mha / 1e9, color=D, ls="--", lw=1.2, label="모든 갈래를 따로 적을 때")
    a.plot(n / 1000, n * per_tok_gqa / 1e9, color=K, lw=1.4, label="8갈래만 적을 때 (실제 설계)")
    a.axhline(80, color=M, ls=":", lw=1.0)
    a.text(128, 84, "H100 한 장의 메모리 80 GB", fontsize=8, color=D, ha="right")
    x0 = 30_200
    a.plot(x0 / 1000, x0 * per_tok_gqa / 1e9, "o", color=K, mfc="white", ms=5)
    a.annotate("50쪽 보고서\n약 10 GB", (x0 / 1000, x0 * per_tok_gqa / 1e9), xytext=(72, 3),
               fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
    a.set_xlabel("글의 길이 (천 토큰)")
    a.set_ylabel("KV 캐시 (GB)")
    a.set_xlim(0, 130); a.set_ylim(0, 160)
    a.legend(loc="upper right", fontsize=7.6)
    # b: H100 8장(640 GB)에서 매개변수 140 GB를 뺀 자리에 들어가는 3만 토큰 사용자 수
    free = 640 - 140
    users = [free / (x0 * per_tok_mha / 1e9), free / (x0 * per_tok_gqa / 1e9)]
    b.bar([0, 1], users, color=["white", K], edgecolor=K, lw=0.6, hatch=["////", ""])
    for i, u in enumerate(users):
        b.text(i, u + 1.5, f"{int(u)}명", ha="center", fontsize=8.5)
    b.set_xticks([0, 1], ["모든 갈래", "8갈래"])
    b.set_ylabel("동시에 응대할 수 있는 사용자")
    b.set_ylim(0, 60)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig1_7_kvcache", "note", outdir=".")


if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5()

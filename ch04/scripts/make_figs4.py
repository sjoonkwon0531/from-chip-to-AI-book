"""4장 그림 4.1~4.5 (회색조, 최종 폭 120 mm). 계산 그림의 식은 4장 부록 식 (4.1)~(4.9)와 같다."""
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon, Circle, Arc
import sjfig

K, D, M, L, W = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8", "white"


def box(ax, x, y, w, h, t, fc=W, fs=8.2, tc=K, lw=0.8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02", fc=fc, ec=K, lw=lw))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, color=tc, linespacing=1.1)


def arr(ax, a, b, style="-|>", ms=8, lw=0.9, color=K, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, lw=lw, color=color,
                                 shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}"))


# ------------------------------------------------------------ Figure 4.1 공정 흐름
def fig4_1():
    fig, ax = sjfig.figure("note", width=120, height_mm=62)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.2); ax.set_axis_off()
    steps = ["막 쌓기\n(증착)", "감광액\n바르기", "빛 쬐기\n(노광)", "현상", "깎기\n(식각)", "불순물 넣기,\n감광액 벗기기"]
    cx, cy, rx, ry = 5.9, 3.15, 2.6, 2.1
    ang = np.deg2rad(np.array([90, 30, -30, -90, -150, 150]))
    pts = [(cx + rx * np.cos(a), cy + ry * np.sin(a)) for a in ang]
    bw, bh = 1.75, 0.95
    for i, ((x, y), s_) in enumerate(zip(pts, steps)):
        box(ax, x - bw / 2, y - bh / 2, bw, bh, s_, fc=K if i == 2 else W, tc=W if i == 2 else K, fs=7.6)
    for i in range(6):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % 6]
        v = np.array([x1 - x0, y1 - y0]); u = v / np.linalg.norm(v)
        arr(ax, (x0 + u[0] * 0.95, y0 + u[1] * 0.62), (x1 - u[0] * 0.95, y1 - u[1] * 0.62), ms=7, rad=-0.15)
    ax.text(cx, cy, "층마다\n되풀이\n(수십 층)", ha="center", va="center", fontsize=8, color=D)
    # 오른쪽: 설계도와 마스크
    box(ax, 10.1, 4.5, 1.8, 1.1, "설계도\n(회로 배치)", fc=L, fs=7.8)
    box(ax, 10.1, 2.1, 1.8, 1.1, "마스크\n(원판)", fc=L, fs=7.8)
    arr(ax, (11.0, 4.5), (11.0, 3.2))
    arr(ax, (10.1, 2.4), (pts[2][0] + bw / 2, pts[2][1] - 0.1), ms=7)
    # 왼쪽: 마지막 층이 끝나면
    box(ax, 0.1, 2.6, 1.7, 1.1, "검사,\n자르기,\n패키징", fc=L, fs=7.6)
    arr(ax, (pts[5][0] - bw / 2, pts[5][1] - 0.2), (1.8, 3.4), ms=7, color=D)
    ax.text(0.95, 4.35, "마지막 층이\n끝나면", ha="center", va="bottom", fontsize=7.4, color=D)
    ax.text(0.95, 2.45, "전체 석 달 이상,\n수천 단계", ha="center", va="top", fontsize=7.4, color=D)
    sjfig.audit(fig)
    sjfig.save(fig, "fig4_1_process_loop", "note", outdir=".")


# ------------------------------------------------------------ Figure 4.2 파장과 해상도
GEN = [("수은등 i선", 365, 0.65, "1990년 무렵"), ("KrF", 248, 0.85, "1990년대 중반"),
       ("ArF", 193, 0.93, "2000년대 초"), ("ArF 액침", 193, 1.35, "2006년"),
       ("EUV", 13.5, 0.33, "2019년"), ("High-NA EUV", 13.5, 0.55, "2026년")]


def fig4_2():
    fig, ax = sjfig.figure("note", width=120, height_mm=66)
    k1 = 0.3
    x = np.arange(len(GEN))
    lam = np.array([g[1] for g in GEN]); na = np.array([g[2] for g in GEN])
    hp = k1 * lam / na
    ax.plot(x, lam, "s-", color=M, mfc=W, ms=5, lw=1.2, label="빛의 파장")
    ax.plot(x, hp, "o-", color=K, ms=5, lw=1.5, label="그릴 수 있는 선폭의 어림 (k₁ = 0.3)")
    for xi, h in zip(x, hp):
        ax.text(xi, h * 0.72, f"{h:.0f}", ha="center", va="top", fontsize=7.6)
    ax.set_yscale("log"); ax.set_ylim(3, 1500)
    ax.set_xticks(x, [f"{g[0]}\nNA {g[2]}\n{g[3]}" for g in GEN], fontsize=7.2)
    ax.set_ylabel("길이 (nm, 로그 스케일)")
    ax.set_xlim(-0.5, len(GEN) - 0.5)
    ax.legend(loc="lower left", fontsize=7.6)
    sjfig.audit(fig)
    sjfig.save(fig, "fig4_2_wavelength_resolution", "note", outdir=".")
    print("half-pitch", dict(zip([g[0] for g in GEN], np.round(hp, 1))))


# ------------------------------------------------------------ Figure 4.3 액침
def fig4_3():
    fig, axs = sjfig.figure("note", width=120, height_mm=58, ncols=2)
    for ax, wet in zip(axs, [False, True]):
        ax.set_xlim(-1.6, 1.6); ax.set_ylim(-0.75, 1.65); ax.set_axis_off()
        ax.add_patch(Polygon([[-1.4, 1.25], [1.4, 1.25], [1.0, 0.55], [-1.0, 0.55]], closed=True, fc=L, ec=K, lw=0.8))
        ax.text(0, 1.33, "마지막 렌즈", ha="center", va="bottom", fontsize=7.8)
        ax.add_patch(Rectangle((-1.5, -0.6), 3.0, 0.3, fc=M, ec=K, lw=0.8))
        ax.text(0, -0.45, "웨이퍼", ha="center", va="center", fontsize=7.6, color=W)
        if wet:
            ax.add_patch(Rectangle((-1.0, -0.3), 2.0, 0.85, fc=W, ec=D, lw=0.6, hatch="...."))
            ax.text(1.12, 0.12, "물", ha="left", va="center", fontsize=8)
        else:
            ax.text(1.12, 0.12, "공기", ha="left", va="center", fontsize=8)
        # 작은 각도 광선: 둘 다 웨이퍼에 닿는다
        for s_ in (-1, 1):
            ax.plot([s_ * 0.2, s_ * 0.3], [1.15, 0.55], color=D, lw=0.9, ls="--")
            ax.plot([s_ * 0.3, 0], [0.55, -0.3], color=D, lw=0.9, ls="--")
        # 큰 각도 광선
        for s_ in (-1, 1):
            ax.plot([s_ * 0.35, s_ * 0.8], [1.15, 0.55], color=K, lw=1.3)
            if wet:
                ax.plot([s_ * 0.8, 0], [0.55, -0.3], color=K, lw=1.3)
            else:
                ax.annotate("", (s_ * 1.25, 1.15), (s_ * 0.8, 0.55),
                            arrowprops=dict(arrowstyle="-|>", lw=1.3, color=K, mutation_scale=8))
        ax.plot(0, -0.3, "o", color=K, ms=3.5)
    axs[0].text(0, -0.72, "큰 각도의 빛은 렌즈 안으로 되튕긴다", ha="center", va="top", fontsize=7.4, color=D)
    axs[1].text(0, -0.72, "물 덕분에 큰 각도의 빛까지 초점에 모인다", ha="center", va="top", fontsize=7.4, color=D)
    for ax in axs: ax.set_ylim(-1.0, 1.62)
    sjfig.label_panels(fig, axs)
    sjfig.audit(fig)
    sjfig.save(fig, "fig4_3_immersion", "note", outdir=".")


# ------------------------------------------------------------ Figure 4.4 EUV 거울과 광자
def fig4_4():
    fig, (a, b) = sjfig.figure("note", width=120, height_mm=60, ncols=2, gridspec_kw={"width_ratios": [1.25, 1]})
    n = np.arange(0, 12)
    a.bar(n, 100 * 0.7 ** n, color=[K if i == 11 else L for i in n], edgecolor=K, lw=0.6, width=0.75)
    a.set_xlabel("반사 횟수")
    a.set_ylabel("남은 빛 (%)")
    a.set_ylim(0, 105); a.set_xticks([0, 2, 4, 6, 8, 10, 11])
    a.text(11, 0.7 ** 11 * 100 + 4, "약 2%", ha="center", fontsize=7.8)
    a.text(5.5, 80, "거울 한 장의 반사율\n약 70%로 가정", ha="center", fontsize=7.6, color=D)
    # (b) 10 nm x 10 nm 칸에 도착하는 광자 수
    N = np.array([29147, 2039]); lab = ["ArF\n(193 nm)", "EUV\n(13.5 nm)"]
    b.bar([0, 1], N, color=[L, K], edgecolor=K, lw=0.6, width=0.6)
    for i, v in enumerate(N):
        b.text(i, v * 1.03 + 300, f"약 {round(v, -2):,}개\n(흔들림 ±{100 / np.sqrt(v):.1f}%)", ha="center", va="bottom", fontsize=7.4)
    b.set_xticks([0, 1], lab)
    b.set_ylabel("광자 수 (개)")
    b.text(1.0, 16000, "10 nm × 10 nm 칸\n하나에 떨어지는 광자", ha="center", va="center", fontsize=7.4, color=D)
    b.set_ylim(0, 40000); b.set_yticks([0, 10000, 20000, 30000, 40000], ["0", "1만", "2만", "3만", "4만"]); b.set_xlim(-0.6, 1.6)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig4_4_euv_mirrors_photons", "note", outdir=".")


# ------------------------------------------------------------ Figure 4.5 수율
def fig4_5():
    fig, (a, b) = sjfig.figure("note", width=120, height_mm=60, ncols=2, gridspec_kw={"width_ratios": [1.3, 1]})
    A = np.linspace(10, 860, 400)  # mm2
    for D0, ls in ((0.05, ":"), (0.1, "-"), (0.2, "--")):
        a.plot(A, 100 * np.exp(-D0 * A / 100), ls, color=K, lw=1.3, label=f"결함 {D0}개/cm²")
    for x0, t in ((100, "스마트폰 칩"), (814, "H100")):
        a.axvline(x0, color=L, lw=0.9, zorder=0)
        a.text(x0 + (12 if x0 < 500 else -12), 104 if x0 < 500 else 8, t, ha="left" if x0 < 500 else "right", va="top" if x0 < 500 else "bottom", fontsize=7.6, color=D)
    a.axvline(858, color=M, lw=0.8, ls="-.")
    a.set_xlabel("칩 한 개의 면적 (mm²)"); a.set_ylabel("수율 (%)")
    a.set_ylim(0, 112); a.set_xlim(0, 900)
    a.legend(loc="lower left", fontsize=7.2)
    # (b) 웨이퍼 한 장의 정상 칩 수 (결함 0.1개/cm2)
    def dpw(Ar, d=300):
        return np.pi * d * d / (4 * Ar) - np.pi * d / np.sqrt(2 * Ar)
    g = [dpw(100), dpw(814)]
    y = [g[0] * np.exp(-0.1), g[1] * np.exp(-0.814)]
    xs = np.array([0, 1])
    b.bar(xs - 0.18, g, width=0.36, color=L, edgecolor=K, lw=0.6, label="웨이퍼에서 나오는 칩")
    b.bar(xs + 0.18, y, width=0.36, color=K, edgecolor=K, lw=0.6, label="그중 정상 칩")
    for xi, gi, yi in zip(xs, g, y):
        b.text(xi - 0.18, gi + 12, f"{gi:.0f}", ha="center", fontsize=7.4)
        b.text(xi + 0.18, yi + 12, f"{yi:.0f}", ha="center", fontsize=7.4)
    b.set_xticks(xs, ["100 mm² 칩", "814 mm² 칩"])
    b.set_ylabel("300 mm 웨이퍼 한 장당 개수"); b.set_ylim(0, 760)
    b.legend(loc="upper right", fontsize=7.2)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig4_5_yield", "note", outdir=".")
    print("dpw", [round(v) for v in g], "good", [round(v) for v in y])


if __name__ == "__main__":
    fig4_1(); fig4_2(); fig4_3(); fig4_4(); fig4_5()

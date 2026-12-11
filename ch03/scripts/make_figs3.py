"""3장 그림 3.1~3.5 (그레이스케일, 최종 인쇄 폭 120 mm, Liberation Sans Narrow + Noto Sans CJK KR, 투명 글상자).
계산 그림의 식은 3장 부록의 식 (3.1)~(3.8)과 같다."""
import numpy as np
import matplotlib as mpl
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle, Polygon, FancyArrowPatch
import sjfig

K, D, M, L = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8"
W = "white"


def box(ax, x, y, w, h, text, fc=W, fs=8.5, ec=K, lw=0.8, color=K):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color,
            linespacing=1.15)


def arrow(ax, x0, y0, x1, y1, lw=0.9, color=K, style="-|>", ms=8):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=ms,
                                 lw=lw, color=color, shrinkA=0, shrinkB=0))


# ---------------------------------------------------------------- Figure 3.1
def fig3_1():
    fig, (a, b) = sjfig.figure("note", width=120, height_mm=84, nrows=2,
                               gridspec_kw={"height_ratios": [0.85, 1.05]})
    a.set_xlim(0, 6); a.set_ylim(0, 1); a.set_axis_off()
    stages = [("모래\n(석영, SiO₂)", W, K), ("금속급\n실리콘", L, K), ("삼염화\n실레인", W, K),
              ("폴리\n실리콘", L, K), ("단결정\n잉곳", M, W), ("웨이퍼", K, W)]
    notes = ["산소와 결합,\n남의 원소 섞임", "약 98%", "액체로 바꿔\n증류", "9가 10~11개\n(10N~11N)",
             "원자가 한 방향\n으로 줄 섬", "얇게 썰고\n거울처럼 연마"]
    steps = ["탄소로\n산소 제거", "염화수소와\n반응", "수소와 함께\n분해, 증착", "녹여서\n끌어올리기", "자르고\n갈기"]
    bw, bh, y0 = 0.80, 0.34, 0.46
    for i, ((t, fc, tc), n) in enumerate(zip(stages, notes)):
        x = i + (1 - bw) / 2
        box(a, x, y0, bw, bh, t, fc=fc, fs=8.2, color=tc)
        a.text(i + 0.5, y0 - 0.06, n, ha="center", va="top", fontsize=7.4, color=D, linespacing=1.1)
    for i, s in enumerate(steps):
        arrow(a, i + 0.5 + bw / 2 + 0.005, y0 + bh / 2, i + 1.5 - bw / 2 - 0.005, y0 + bh / 2, ms=7)
        a.text(i + 1.0, y0 + bh + 0.06, s, ha="center", va="bottom", fontsize=6.9, color=D, linespacing=1.05)

    # (b) 순도: 원자 10억 개 가운데 남의 원자 수 (로그 눈금)
    cats = ["금속급 실리콘\n(순도 약 98%)", "태양전지용\n(6N~9N)", "반도체용\n(10N~11N)"]
    lo = [2e7, 1, 1e-2]; hi = [2e7, 1e3, 1e-1]
    y = np.arange(3)[::-1]
    for yi, l, h in zip(y, lo, hi):
        if l == h:
            b.plot([l], [yi], "o", color=K, ms=6)
        else:
            b.plot([l, h], [yi, yi], "-", color=K, lw=4.5, solid_capstyle="butt")
    b.set_yticks(y, cats, fontsize=8.2)
    b.set_xscale("log"); b.set_xlim(3e-3, 3e8); b.set_ylim(-0.6, 2.6)
    b.set_xlabel("원자 10억 개 가운데 섞인 남의 원자 수 (로그 눈금)")
    b.axvline(1, color=M, ls=":", lw=0.9)
    b.text(1.3, 2.35, "10억 개에 하나", fontsize=7.6, color=D, va="center")
    b.text(2e7, 2.0 + 0.32, "약 2,000만 개", ha="center", fontsize=7.6, color=D)
    b.text(3e-2, 0.32, "0.01~0.1개", ha="center", fontsize=7.6, color=D)
    b.text(3e1, 1.32, "1~1,000개", ha="center", fontsize=7.6, color=D)
    b.tick_params(axis="y", length=0)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig3_1_sand_to_wafer", "note", outdir=".")


# ---------------------------------------------------------------- Figure 3.2
def lattice(ax, center=None, kind=None):
    n = 4
    ax.set_xlim(-0.6, n - 0.4); ax.set_ylim(-0.6, n - 0.4); ax.set_aspect("equal"); ax.set_axis_off()
    for i in range(n):
        for j in range(n):
            if i < n - 1:
                for d in (-0.06, 0.06):
                    ax.plot([i + 0.2, i + 0.8], [j + d, j + d], color=M, lw=0.9)
            if j < n - 1:
                for d in (-0.06, 0.06):
                    ax.plot([i + d, i + d], [j + 0.2, j + 0.8], color=M, lw=0.9)
    for i in range(n):
        for j in range(n):
            lab, fc, tc = "Si", W, K
            if center is not None and (i, j) == center:
                lab, fc, tc = ("P" if kind == "n" else "B"), K, W
            ax.add_patch(Circle((i, j), 0.27, fc=fc, ec=K, lw=0.8, zorder=3))
            ax.text(i, j, lab, ha="center", va="center", fontsize=7.2, color=tc, zorder=4)
    # 결합 전자 (점)
    for i in range(n):
        for j in range(n):
            if i < n - 1:
                for d in (-0.06, 0.06):
                    if kind == "p" and (i, j) == (1, 1) and d > 0:
                        continue
                    ax.plot(i + 0.5, j + d, "o", ms=1.8, color=K, zorder=5)
            if j < n - 1:
                for d in (-0.06, 0.06):
                    ax.plot(i + d, j + 0.5, "o", ms=1.8, color=K, zorder=5)


def fig3_2():
    fig, axs = sjfig.figure("note", width=120, height_mm=52, ncols=3)
    lattice(axs[0])
    lattice(axs[1], (1, 1), "n")
    axs[1].plot(1.48, 1.32, "o", ms=5.5, color=K, zorder=6)
    axs[1].plot(0.2, -0.72, "o", ms=5.5, color=K)
    axs[1].text(0.38, -0.72, "남는 전자", va="center", fontsize=7.8)
    lattice(axs[2], (1, 1), "p")
    # 빈자리: 결합 하나의 전자 하나를 흰 원으로
    axs[2].plot(1.5, 1.06, "o", ms=5.5, mfc=W, mec=K, mew=0.9, zorder=6)
    axs[2].plot(0.2, -0.72, "o", ms=5.5, mfc=W, mec=K, mew=0.9)
    axs[2].text(0.38, -0.72, "빈자리(양공)", va="center", fontsize=7.8)
    for ax, t in zip(axs, ["순수한 실리콘", "인(P)을 넣은 n형", "붕소(B)를 넣은 p형"]):
        ax.text(1.5, -1.3, t, ha="center", va="center", fontsize=8.2)
        ax.set_ylim(-1.5, 3.4)
    sjfig.label_panels(fig, axs)
    sjfig.audit(fig)
    sjfig.save(fig, "fig3_2_doping", "note", outdir=".")


# ---------------------------------------------------------------- Figure 3.3
kB = 8.617e-5  # eV/K


def ni(T, ni300, Eg):
    """식 (3.2): 300 K 값을 기준으로 온도에 따라 늘리는 어림식. 띠틈의 온도 변화는 무시."""
    return ni300 * (T / 300.0) ** 1.5 * np.exp(-Eg / (2 * kB) * (1 / T - 1 / 300.0))


def fig3_3():
    fig, ax = sjfig.figure("note", width=120, height_mm=66)
    tC = np.linspace(0, 200, 401); T = tC + 273.15
    si = ni(T, 1.0e10, 1.12); ge = ni(T, 2.0e13, 0.66)
    ax.plot(tC, si, "-", color=K, lw=1.5, label="실리콘 (띠틈 1.12 eV)")
    ax.plot(tC, ge, "--", color=D, lw=1.5, label="저마늄 (띠틈 0.66 eV)")
    ax.axhline(1e15, color=M, ls=":", lw=1.0)
    ax.text(3, 1.5e15, "흔히 쓰는 가장 낮은 도핑 농도 (10¹⁵)", fontsize=7.8, color=D, va="bottom")
    ax.set_yscale("log"); ax.set_ylim(1e8, 1e17); ax.set_xlim(0, 200)
    ax.set_xlabel("온도 (°C)")
    ax.set_ylabel("열로 풀려난 전자 (cm⁻³)")
    for t in (27, 127):
        ax.axvline(t, color=L, lw=0.8, zorder=0)
    # 표시점
    for t in (27, 127):
        Tk = t + 273.15
        for f, ni300, Eg, mk in ((si, 1.0e10, 1.12, "o"), (ge, 2.0e13, 0.66, "s")):
            ax.plot(t, ni(Tk, ni300, Eg), mk, color=K, mfc=W, ms=4.5, mew=0.9)
    ax.legend(loc="lower right", fontsize=8)
    sjfig.audit(fig)
    sjfig.save(fig, "fig3_3_ni_temperature", "note", outdir=".")
    for t in (27, 127):
        Tk = t + 273.15
        print("T", t, "Si %.2e Ge %.2e" % (ni(Tk, 1e10, 1.12), ni(Tk, 2e13, 0.66)))
    print("Ge reaches 1e15 at", tC[np.argmax(ge >= 1e15)], "C; Si at",
          tC[np.argmax(si >= 1e15)] if (si >= 1e15).any() else ">200")


# ---------------------------------------------------------------- Figure 3.4
def fig3_4():
    fig, (a, b) = sjfig.figure("note", width=120, height_mm=58, ncols=2,
                               gridspec_kw={"width_ratios": [1, 1.15]})
    a.set_xlim(0, 1); a.set_ylim(0, 1); a.set_axis_off()
    a.add_patch(Rectangle((0.05, 0.05), 0.9, 0.33, fc=L, ec=K, lw=0.8))
    a.add_patch(Rectangle((0.05, 0.38), 0.9, 0.22, fc=W, ec=K, lw=0.8, hatch="///"))
    a.text(0.5, 0.15, "실리콘 (Si)", ha="center", va="center", fontsize=8.5)
    a.text(0.5, 0.49, "산화막 (SiO₂)", ha="center", va="center", fontsize=8.5,
           bbox=dict(fc=W, ec="none", pad=1.2))
    a.text(0.5, 0.92, "산소 (O₂, 기체)", ha="center", va="center", fontsize=8.5)
    for x in (0.2, 0.8):
        arrow(a, x, 0.84, x, 0.40, ms=8)
    a.text(0.5, 0.71, "① 막을 뚫고 들어간다", ha="center", va="center", fontsize=7.6, color=D,
           bbox=dict(fc=W, ec="none", pad=0.5, alpha=0))
    a.plot([0.05, 0.95], [0.38, 0.38], color=K, lw=2.0)
    a.text(0.5, 0.31, "② 경계에서 반응해 막이 자란다", ha="center", va="center", fontsize=7.4, color=K)

    # (b) 정규화한 딜-그로브 곡선: x/A 대 t/(A^2/B), tau = 0
    s = np.linspace(0, 6, 400)
    x = 0.5 * (np.sqrt(1 + 4 * s) - 1)
    b.plot(s, x, "-", color=K, lw=1.6, label="딜-그로브 식")
    b.plot(s, s, "--", color=M, lw=1.0, label="얇을 때: 시간에 비례")
    b.plot(s, np.sqrt(s), ":", color=D, lw=1.2, label="두꺼울 때: 시간의 제곱근")
    b.set_xlim(0, 6); b.set_ylim(0, 2.6)
    b.set_xlabel("가열 시간 (상대 단위)")
    b.set_ylabel("산화막 두께 (상대 단위)")
    b.legend(loc="lower right", fontsize=7.6, handlelength=1.8)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig3_4_oxidation", "note", outdir=".")


# ---------------------------------------------------------------- Figure 3.5
def fig3_5():
    fig, (a, b) = sjfig.figure("note", width=120, height_mm=64, ncols=2,
                               gridspec_kw={"width_ratios": [0.85, 1.15]})
    a.set_xlim(0, 1); a.set_ylim(0, 1); a.set_aspect("auto"); a.set_axis_off()
    # 도가니와 녹은 실리콘
    a.add_patch(Polygon([[0.12, 0.30], [0.88, 0.30], [0.84, 0.06], [0.16, 0.06]], closed=True,
                        fc=L, ec=K, lw=0.9))
    a.add_patch(Polygon([[0.15, 0.27], [0.85, 0.27], [0.82, 0.09], [0.18, 0.09]], closed=True,
                        fc=W, ec=D, lw=0.6, hatch="...."))
    a.text(0.5, 0.17, "녹은 실리콘\n(1,414 °C 이상)", ha="center", va="center", fontsize=7.6,
           bbox=dict(fc=W, ec="none", pad=0.8))
    a.text(0.93, 0.18, "석영\n도가니", ha="left", va="center", fontsize=7.6, color=D)
    # 잉곳
    a.add_patch(Polygon([[0.43, 0.27], [0.57, 0.27], [0.62, 0.34], [0.62, 0.72], [0.56, 0.80],
                         [0.44, 0.80], [0.38, 0.72], [0.38, 0.34]], closed=True, fc=M, ec=K, lw=0.9))
    a.text(0.5, 0.53, "단결정\n잉곳", ha="center", va="center", fontsize=8, color=W)
    a.add_patch(Rectangle((0.485, 0.80), 0.03, 0.10, fc=K, ec=K))
    a.text(0.55, 0.86, "씨앗 결정", ha="left", va="center", fontsize=7.6)
    arrow(a, 0.30, 0.62, 0.30, 0.88, ms=8)
    a.text(0.27, 0.75, "천천히\n끌어올림", ha="right", va="center", fontsize=7.4, color=D)
    a.annotate("", (0.70, 0.62), (0.70, 0.50),
               arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.9", lw=0.8, color=K))
    a.text(0.75, 0.56, "회전", ha="left", va="center", fontsize=7.4, color=D)
    a.set_xlim(0, 1.08)

    f = np.linspace(0, 0.95, 300)
    for k, ls, lab in ((0.8, "-", "붕소 (k ≈ 0.8)"), (0.35, "--", "인 (k ≈ 0.35)"),
                       (8e-6, ":", "철 (k ≈ 0.000008)")):
        b.plot(f, k * (1 - f) ** (k - 1), ls, color=K if k != 0.35 else D, lw=1.4, label=lab)
    b.set_yscale("log"); b.set_ylim(3e-6, 10); b.set_xlim(0, 1)
    b.axhline(1, color=L, lw=0.8, zorder=0)
    b.set_xlabel("굳은 비율 (잉곳의 머리 0 → 꼬리 1)")
    b.set_ylabel("결정 속 농도 ÷ 처음 농도")
    b.legend(loc="center right", fontsize=7.6, bbox_to_anchor=(1.0, 0.42))
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig3_5_czochralski", "note", outdir=".")
    for k in (0.8, 0.35):
        print("k", k, "f0 %.2f f0.9 %.2f" % (k, k * 0.1 ** (k - 1)))


if __name__ == "__main__":
    fig3_1(); fig3_2(); fig3_3(); fig3_4(); fig3_5()

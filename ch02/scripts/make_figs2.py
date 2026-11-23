"""2장 그림 2.1, 2.2, 2.5 (책의 그림 번호 기준) (그레이스케일, 120 mm, Liberation Sans Narrow + Noto Sans CJK KR, 투명 글상자)."""
import numpy as np
import matplotlib as mpl
from matplotlib.patches import Rectangle, FancyBboxPatch
import sjfig

W = 120
K, D, M, L, LL = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8", "#E6E6E6"


def gray():
    mpl.rcParams["axes.prop_cycle"] = mpl.cycler(color=[K, D, M, L])


def rect(ax, x, y, w, h, fc, ec=K, lw=0.7, hatch=None, z=1):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=z))


# ---------------------------------------------------------------- Figure 2.1
def fig1():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=60, ncols=2,
                               gridspec_kw={"width_ratios": [1.1, 1]})
    gray()
    a.set_xlim(0, 10); a.set_ylim(0, 8); a.set_axis_off()
    rect(a, 0.3, 0.4, 9.4, 4.2, LL)                       # 실리콘 기판
    rect(a, 0.3, 3.2, 2.6, 1.4, M)                        # 소스
    rect(a, 7.1, 3.2, 2.6, 1.4, M)                        # 드레인
    rect(a, 2.6, 4.6, 4.8, 0.35, "white")                 # 절연막
    rect(a, 2.6, 4.95, 4.8, 1.3, K)                       # 게이트
    a.plot([2.9, 7.1], [4.45, 4.45], color=K, lw=1.6, ls=(0, (2, 1.2)))   # 채널
    a.text(1.6, 3.9, "소스", ha="center", va="center", fontsize=9)
    a.text(8.4, 3.9, "드레인", ha="center", va="center", fontsize=9)
    a.text(5.0, 5.6, "게이트", ha="center", va="center", fontsize=9, color="white")
    a.annotate("절연막(얇은 산화막)", (7.3, 4.78), xytext=(7.0, 7.3), fontsize=8.5, ha="center",
               arrowprops=dict(arrowstyle="-", lw=0.6))
    a.text(5.0, 3.6, "채널", ha="center", fontsize=8.5)
    a.text(5.0, 1.6, "실리콘", ha="center", fontsize=9)
    # b: 게이트 전압과 전류 (모형)
    Vth, Ion = 0.30, 1e-4
    V = np.linspace(0, 0.8, 400)
    for S, ls, lab in [(0.060, "-", "S = 60 mV/dec (이상적 바닥)"), (0.080, "--", "S = 80 mV/dec")]:
        I = Ion / (1 + 10 ** (-(V - Vth) / S))
        b.semilogy(V, I, color=K if S == 0.06 else D, ls=ls, lw=1.3, label=lab)
    b.axvline(Vth, color=M, ls=":", lw=0.9)
    b.text(Vth + 0.02, 1e-8, "문턱 전압", fontsize=8.5, color=D)
    b.set_xlabel("게이트 전압 (V)")
    b.set_ylabel("전류 (A, 상대값)")
    b.set_ylim(1e-12, 1e-3)
    b.legend(loc="lower right", fontsize=7.8)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig2_1_mosfet", "note", outdir=".")


# ---------------------------------------------------------------- Figure 2.2
def fig2():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=58, ncols=2)
    gray()
    g = np.arange(0, 7)
    a.semilogy(g, np.ones_like(g, dtype=float), "o-", color=K, mfc=K, ms=4, lw=1.3, label="전압도 함께 줄일 때")
    a.semilogy(g, 2.0 ** g, "s--", color=D, mfc="white", ms=4, lw=1.3, label="전압을 고정할 때")
    a.set_xlabel("세대 (길이 0.7배씩)")
    a.set_ylabel("단위 면적당 열 (처음 = 1)")
    a.set_ylim(0.5, 200)
    a.set_xticks(g)
    a.legend(loc="upper left", fontsize=7.8)
    dv = np.linspace(0, 200, 300)
    for S, ls, c in [(60, "-", K), (80, "--", D), (100, ":", M)]:
        b.semilogy(dv, 10 ** (dv / S), ls=ls, color=c, lw=1.4, label=f"S = {S} mV/dec")
    for S in (60, 80):
        b.plot(100, 10 ** (100 / S), "o", color=K, mfc="white", ms=4.5, zorder=3)
    b.annotate("약 46배", (100, 46.4), xytext=(30, 110), fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.6))
    b.annotate("약 18배", (100, 17.8), xytext=(130, 5), fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.6))
    b.set_xlabel("문턱 전압을 낮춘 폭 (mV)")
    b.set_ylabel("누설 전류의 증가 배수")
    b.set_xlim(0, 200); b.set_ylim(1, 3e3)
    b.legend(loc="upper left", fontsize=7.8)
    sjfig.label_panels(fig, [a, b])
    sjfig.audit(fig)
    sjfig.save(fig, "fig2_2_scaling", "note", outdir=".")


# ---------------------------------------------------------------- Figure 2.5
def fig3():
    fig, axes = sjfig.figure("note", width=W, height_mm=44, ncols=3)
    gray()
    for ax in axes:
        ax.set_xlim(0, 6); ax.set_ylim(0, 5.4); ax.set_axis_off(); ax.set_aspect("equal")
    a, b, c = axes
    # a: 평면 - 채널은 표면에 누워 있고 게이트가 위에서만 덮는다
    rect(a, 0.3, 0.4, 5.4, 2.2, LL)
    rect(a, 1.2, 2.6, 3.6, 0.25, "white")
    rect(a, 1.2, 2.85, 3.6, 1.0, K)
    a.plot([1.3, 4.7], [2.45, 2.45], color=K, lw=1.6, ls=(0, (2, 1.2)))
    a.text(3, 4.6, "한 면", ha="center", fontsize=9)
    # b: 핀펫 - 세운 지느러미를 게이트가 세 면에서 감싼다
    rect(b, 0.3, 0.4, 5.4, 1.2, LL)
    rect(b, 1.6, 1.6, 2.8, 3.0, K)                 # 게이트(뒤)
    rect(b, 2.15, 1.6, 0.25 + 1.45, 2.45, "white", lw=0.5)  # 절연막
    rect(b, 2.4, 1.6, 1.2, 2.2, M)                # 지느러미(채널)
    b.text(3, 4.95, "세 면", ha="center", fontsize=9)
    # c: GAA - 판 세 장을 게이트가 사방에서 감싼다
    rect(c, 0.3, 0.4, 5.4, 1.0, LL)
    rect(c, 1.2, 1.4, 3.6, 3.3, K)
    for y in (1.75, 2.75, 3.75):
        rect(c, 1.65, y - 0.15, 2.7, 0.75, "white", lw=0.5)
        rect(c, 1.9, y, 2.2, 0.45, M)
    c.text(3, 4.95, "네 면", ha="center", fontsize=9)
    sjfig.label_panels(fig, axes)
    sjfig.audit(fig)
    sjfig.save(fig, "fig2_5_structures", "note", outdir=".")


if __name__ == "__main__":
    fig1(); fig2(); fig3()

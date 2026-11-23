"""2장 신규 그림: 전압 최적점(2.3), 터널링과 하이-k(2.4), 자연 길이(2.6), 노드 이름(2.7). 모두 단순 모형 계산."""
import numpy as np, matplotlib as mpl, sjfig
K, D, M, L = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8"
W = 120

# ---------- Figure 2.3: 같은 속도를 낼 때 전압에 따른 전력 (알파 거듭제곱 지연 + 문턱 아래 누설)
V0, VT0, SHARE, ALPHA, S25 = 1.2, 0.45, 0.01, 1.3, 0.080   # 기준 설계(가정): 1.2 V, 문턱 0.45 V, 누설은 전력의 1%
def vdd_model(Vdd, S):
    Vt = Vdd - (Vdd / V0) ** (1 / ALPHA) * (V0 - VT0)          # 같은 지연(같은 클록)을 지키는 문턱 전압
    dyn = (Vdd / V0) ** 2                                       # 동적 전력, 기준 = 1
    c = SHARE / (V0 * 10 ** (-VT0 / S25))
    leak = c * Vdd * 10 ** (-Vt / S)                            # 누설 전력 = N I_off V
    return Vt, dyn, leak
def fig3():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=60, ncols=2)
    V = np.linspace(0.6, 1.3, 400)
    Vt, dyn, leak = vdd_model(V, S25)
    tot = dyn + leak
    a.plot(V, dyn, color=M, ls="--", lw=1.2, label="동적 전력")
    a.plot(V, leak, color=D, ls=":", lw=1.4, label="누설 전력")
    a.plot(V, tot, color=K, lw=1.5, label="합계")
    i = np.argmin(tot); a.plot(V[i], tot[i], "o", color=K, mfc="white", ms=5)
    a.annotate(f"최소점 {V[i]:.2f} V", (V[i], tot[i]), xytext=(1.08, 1.22), fontsize=8.5,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    a.set_xlabel("공급 전압 (V)"); a.set_ylabel("전력 (기준 설계의 동적 전력 = 1)")
    a.set_ylim(0, 2.0); a.legend(loc="upper right", fontsize=7.8)
    res = {}
    for T, ls, c in [(25, "-", K), (85, "--", D)]:
        S = S25 * (273 + T) / 298
        _, d2, l2 = vdd_model(V, S); t2 = d2 + l2; j = np.argmin(t2); res[T] = (round(V[j], 3), round(t2[j], 3), round(l2[j] / t2[j], 3))
        b.plot(V, t2, color=c, ls=ls, lw=1.4, label=f"섭씨 {T}도")
        b.plot(V[j], t2[j], "o", color=c, mfc="white", ms=5)
    b.set_xlabel("공급 전압 (V)"); b.set_ylabel("전력 합계 (같은 기준)")
    b.set_ylim(0, 2.0); b.legend(loc="upper right", fontsize=7.8)
    sjfig.label_panels(fig, [a, b]); sjfig.audit(fig); sjfig.save(fig, "fig2_3_vdd_opt", "note", outdir=".")
    print("opt25", V[i], tot[i], "Vt", Vt[i], "leakshare", leak[i] / tot[i], res)

# ---------- Figure 2.4: 터널링 (WKB, 장벽 높이와 유효 질량은 가정값)
hbar, me, q = 1.054571817e-34, 9.1093837e-31, 1.602176634e-19
def T_wkb(t_nm, phi_eV, mr=0.5):
    kap = np.sqrt(2 * mr * me * phi_eV * q) / hbar
    return np.exp(-2 * kap * t_nm * 1e-9)
def fig4():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=58, ncols=2)
    t = np.linspace(0.5, 3.0, 300)
    a.semilogy(t, T_wkb(t, 3.1), color=K, lw=1.5)
    for x in (1.0, 2.0):
        a.plot(x, T_wkb(x, 3.1), "o", color=K, mfc="white", ms=4.5)
    a.annotate("1 nm 얇아질 때마다\n약 35만 배", (1.5, T_wkb(1.5, 3.1)), xytext=(1.75, 3e-5), fontsize=8.5,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    a.set_xlabel("이산화규소 막의 두께 (nm)"); a.set_ylabel("전자가 막을 뚫고 지날 확률")
    eot = np.linspace(0.5, 2.0, 300)
    b.semilogy(eot, T_wkb(eot, 3.1), color=K, lw=1.5, label="이산화규소 (k = 3.9)")
    b.semilogy(eot, T_wkb(eot * 20 / 3.9, 1.5), color=D, ls="--", lw=1.5, label="하이-k (k = 20)")
    b.set_xlabel("등가 산화막 두께 EOT (nm)"); b.set_ylabel("뚫고 지날 확률")
    b.legend(loc="lower left", fontsize=7.8)
    sjfig.label_panels(fig, [a, b]); sjfig.audit(fig); sjfig.save(fig, "fig2_4_tunnel", "note", outdir=".")
    print("T 1nm", T_wkb(1.0, 3.1), "T 2nm", T_wkb(2.0, 3.1), "per nm", T_wkb(1.0,3.1)/T_wkb(2.0,3.1),
          "hk@EOT1", T_wkb(1.0*20/3.9, 1.5))

# ---------- Figure 2.6: 자연 길이와 짧은 채널 효과
def lam(n, tsi=5.0, tox=1.0, eratio=11.7 / 3.9):
    return np.sqrt(eratio * tsi * tox / n)
def fig6():
    fig, (a, b) = sjfig.figure("note", width=W, height_mm=58, ncols=2, gridspec_kw={"width_ratios": [0.8, 1.2]})
    ns = [1, 2, 3, 4]; labs = ["1면", "2면", "3면", "4면"]
    vals = [lam(n) for n in ns]
    a.bar(range(4), vals, color=[L, M, D, K], edgecolor=K, lw=0.6)
    for i, v in enumerate(vals): a.text(i, v + 0.08, f"{v:.1f}", ha="center", fontsize=8)
    a.set_xticks(range(4), labs); a.set_ylabel("자연 길이 λ (nm)"); a.set_ylim(0, 4.6)
    Lg = np.linspace(4, 30, 300)
    for n, ls, c in [(1, ":", M), (2, "-.", D), (3, "--", D), (4, "-", K)]:
        b.semilogy(Lg, np.exp(-Lg / (2 * lam(n))), color=c, ls=ls, lw=1.4, label=f"{n}면")
    b.axvline(12, color=M, ls=":", lw=0.8); b.text(12.5, 0.6, "12 nm", fontsize=8, color=D)
    b.set_xlabel("게이트 길이 (nm)"); b.set_ylabel("짧은 채널 효과의 상대 크기")
    b.legend(loc="lower left", fontsize=7.8, title="게이트가 감싼 면", title_fontsize=7.8)
    sjfig.label_panels(fig, [a, b]); sjfig.audit(fig); sjfig.save(fig, "fig2_6_natlen", "note", outdir=".")
    print("lam", vals, "SCE@12", [np.exp(-12 / (2 * lam(n))) for n in ns])

# ---------- Figure 2.7: 노드 이름은 세대마다 약 0.7배
def fig7():
    names = [10000, 6000, 3000, 1500, 1000, 800, 600, 350, 250, 180, 130, 90, 65, 45, 32, 22, 14, 10, 7, 5, 3, 2]
    labels = ["10 μm", "6", "3", "1.5", "1", "0.8", "0.6", "0.35", "0.25", "0.18", "0.13", "90 nm", "65", "45", "32", "22", "14", "10", "7", "5", "3", "2"]
    g = np.arange(len(names))
    fig, ax = sjfig.figure("note", width=W, height_mm=62)
    ax.semilogy(g, names, "o", color=K, mfc="white", ms=4.5, label="공정 이름")
    fitg = np.polyfit(g, np.log(names), 1); r = np.exp(fitg[0])
    ax.semilogy(g, np.exp(np.polyval(fitg, g)), color=M, ls="--", lw=1.0, label=f"세대마다 {r:.2f}배")
    ax.axhspan(45, 48, color=L, alpha=0.9, lw=0)
    ax.text(0.5, 60, "'3나노'의 실제 게이트 간격 45~48 nm", fontsize=8.5, color=D)
    for i in (0, 11, 20):
        ax.annotate(labels[i], (g[i], names[i]), xytext=(4, 6), textcoords="offset points", fontsize=8)
    ax.set_xlabel("세대 (1970년대 10 μm부터 차례로 센 번호)"); ax.set_ylabel("공정 이름의 숫자 (nm)")
    ax.legend(loc="upper right", fontsize=7.8)
    sjfig.audit(fig); sjfig.save(fig, "fig2_7_nodes", "note", outdir=".")
    print("ratio per gen", r)

fig3(); fig4(); fig6(); fig7()

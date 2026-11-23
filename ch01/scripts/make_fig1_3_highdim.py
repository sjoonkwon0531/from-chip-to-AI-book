"""무작위 방향 쌍의 코사인 유사도: 2차원 대 고차원 (몬테카를로, 쌍 2만 개, 시드 0)."""
import numpy as np, sjfig
K, D, M, L = "#1A1A1A", "#4D4D4D", "#8C8C8C", "#C8C8C8"
rng = np.random.default_rng(0)
def cos_pairs(d, n=20000):
    a = rng.standard_normal((n, d)); b = rng.standard_normal((n, d))
    return (a * b).sum(1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1)
fig, (a, b) = sjfig.figure("note", width=120, height_mm=58, ncols=2, gridspec_kw={"width_ratios": [1.3, 1]})
bins = np.linspace(-1, 1, 81)
for d, c, ls, lab in [(2, M, "-", "2차원"), (100, D, "--", "100차원"), (8192, K, "-", "8,192차원")]:
    h, e = np.histogram(cos_pairs(d), bins=bins, density=True)
    a.step(e[:-1], h, where="post", color=c, ls=ls, lw=1.3, label=lab)
a.set_yscale("log"); a.set_ylim(0.2, 60)
a.set_xlabel("두 방향의 코사인 유사도"); a.set_ylabel("빈도 (확률 밀도)")
a.legend(loc="upper left", fontsize=7.8)
ds = np.array([2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192])
sd = [cos_pairs(d, 4000).std() for d in ds]
b.loglog(ds, 1 / np.sqrt(ds), color=M, ls=":", lw=1.1, label="1/√d")
b.loglog(ds, sd, "o", color=K, mfc="white", ms=4, label="모의실험")
b.set_xlabel("차원 d"); b.set_ylabel("코사인 유사도의 표준편차")
b.legend(loc="upper right", fontsize=7.8)
sjfig.label_panels(fig, [a, b]); sjfig.audit(fig)
sjfig.save(fig, "fig1_3_highdim", "note", outdir=".")
print("sd8192", sd[-1])

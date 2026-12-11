"""3장 부록 수식 (3.1)~(3.8): PNG(600 dpi)와 조판용 TeX 목록(tex.json, 3장_수식_TeX목록.tex)을 함께 만든다.
PNG는 matplotlib mathtext(stix)로 그리고, TeX 목록은 amsmath 기준의 같은 식이다."""
import json
import matplotlib as mpl, matplotlib.pyplot as plt
mpl.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
MM = 1 / 25.4
# (mathtext, LaTeX)
E = {
"3.1": (r"$n_i=\sqrt{N_c\,N_v}\;\exp\!\left(-\dfrac{E_g}{2\,kT}\right)$",
        r"n_i=\sqrt{N_c N_v}\,\exp\!\left(-\frac{E_g}{2kT}\right)"),
"3.2": (r"$\dfrac{n_i(T_2)}{n_i(T_1)}\approx\left(\dfrac{T_2}{T_1}\right)^{3/2}\exp\!\left[-\dfrac{E_g}{2k}\left(\dfrac{1}{T_2}-\dfrac{1}{T_1}\right)\right]$",
        r"\frac{n_i(T_2)}{n_i(T_1)}\approx\left(\frac{T_2}{T_1}\right)^{3/2}\exp\!\left[-\frac{E_g}{2k}\left(\frac{1}{T_2}-\frac{1}{T_1}\right)\right]"),
"3.3": (r"$E_d\approx 13.6\ \mathrm{eV}\times\dfrac{m^{*}/m_0}{\varepsilon_r^{2}}$",
        r"E_d\approx 13.6\ \mathrm{eV}\times\frac{m^{*}/m_0}{\varepsilon_r^{2}}"),
"3.4": (r"$a_d\approx a_0\times\dfrac{\varepsilon_r}{m^{*}/m_0}$",
        r"a_d\approx a_0\times\frac{\varepsilon_r}{m^{*}/m_0}"),
"3.5": (r"$x^{2}+A\,x=B\,(t+\tau)$",
        r"x^{2}+A\,x=B\,(t+\tau)"),
"3.6": (r"$x\approx\dfrac{B}{A}\,(t+\tau)\qquad(\mathrm{thin\ oxide})$",
        r"x\approx\frac{B}{A}\,(t+\tau)\qquad(\text{thin oxide})"),
"3.7": (r"$x\approx\sqrt{B\,t}\qquad(\mathrm{thick\ oxide})$",
        r"x\approx\sqrt{B\,t}\qquad(\text{thick oxide})"),
"3.8": (r"$C_s=k\,C_0\,(1-f)^{\,k-1}$",
        r"C_s=k\,C_0\,(1-f)^{k-1}"),
}
tex = {}
for k, (s, t) in E.items():
    h = 15 if r"\dfrac" in s else 9
    fig = plt.figure(figsize=(150 * MM, h * MM))
    fig.text(0.5, 0.5, s, ha="center", va="center", fontsize=12)
    fig.text(0.995, 0.5, f"({k})", ha="right", va="center", fontsize=11)
    fig.savefig(f"eq{k}.png", dpi=600, transparent=True); plt.close(fig)
    tex[k] = t
json.dump(tex, open("tex.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("3장_수식_TeX목록.tex", "w", encoding="utf-8") as f:
    f.write("% 3장 수식 TeX 목록 (amsmath). 번호는 원고의 식 번호와 같다.\n")
    for k, t in tex.items():
        f.write(f"% ({k})\n\\begin{{equation}}\\tag{{{k}}}\n{t}\n\\end{{equation}}\n\n")
print("ok", len(E))

"""4장 부록 수식 (4.1)~(4.9): PNG(600 dpi)와 조판용 TeX 목록(tex.json, 4장_수식_TeX목록.tex)을 함께 만든다.
PNG는 matplotlib mathtext(stix)로 그리고, TeX 목록은 amsmath 기준의 같은 식이다."""
import json
import matplotlib as mpl, matplotlib.pyplot as plt
mpl.rcParams.update({"mathtext.fontset": "stix", "font.family": "STIXGeneral"})
MM = 1 / 25.4
# (mathtext, LaTeX)
E = {
"4.1": (r"$R=k_1\,\dfrac{\lambda}{\mathrm{NA}}$", r"R=k_1\,\frac{\lambda}{\mathrm{NA}}"),
"4.2": (r"$\mathrm{DOF}=k_2\,\dfrac{\lambda}{\mathrm{NA}^{2}}$", r"\mathrm{DOF}=k_2\,\frac{\lambda}{\mathrm{NA}^{2}}"),
"4.3": (r"$\mathrm{NA}=n\,\sin\theta$", r"\mathrm{NA}=n\,\sin\theta"),
"4.4": (r"$T=R_m^{\,N}$", r"T=R_m^{\,N}"),
"4.5": (r"$N_{\mathrm{ph}}=\dfrac{E_{\mathrm{dose}}\,a}{hc/\lambda}$", r"N_{\mathrm{ph}}=\frac{E_{\mathrm{dose}}\,a}{hc/\lambda}"),
"4.6": (r"$\dfrac{\sigma_N}{N_{\mathrm{ph}}}=\dfrac{1}{\sqrt{N_{\mathrm{ph}}}}$", r"\frac{\sigma_N}{N_{\mathrm{ph}}}=\frac{1}{\sqrt{N_{\mathrm{ph}}}}"),
"4.7": (r"$Y=\exp\left(-D_0\,A\right)$", r"Y=\exp\left(-D_0\,A\right)"),
"4.8": (r"$Y=\left(\dfrac{1-e^{-D_0 A}}{D_0\,A}\right)^{2}$", r"Y=\left(\frac{1-e^{-D_0 A}}{D_0\,A}\right)^{2}"),
"4.9": (r"$N_{\mathrm{die}}\approx\dfrac{\pi d^{2}}{4A}-\dfrac{\pi d}{\sqrt{2A}}$", r"N_{\mathrm{die}}\approx\frac{\pi d^{2}}{4A}-\frac{\pi d}{\sqrt{2A}}"),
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
with open("4장_수식_TeX목록.tex", "w", encoding="utf-8") as f:
    f.write("% 4장 수식 TeX 목록 (amsmath). 번호는 원고의 식 번호와 같다.\n")
    for k, t in tex.items():
        f.write(f"% ({k})\n\\begin{{equation}}\\tag{{{k}}}\n{t}\n\\end{{equation}}\n\n")
print("ok", len(E))

import matplotlib as mpl, matplotlib.pyplot as plt
mpl.rcParams.update({"mathtext.fontset":"stix","font.family":"STIXGeneral"})
MM=1/25.4
E={
"2.1": r"$E_{\mathrm{cycle}}=Q\,V=C\,V^{2}$",
"2.2": r"$N(t)=N_0\times 2^{(t-t_0)/\tau}$",
"2.3": r"$P=\alpha\,C\,V^{2}f$",
"2.4": r"$\tau_d\approx\dfrac{C\,V}{I_{\mathrm{on}}}$",
"2.5": r"$I_{\mathrm{on}}\propto\dfrac{W}{L}\,\mu\,C_{\mathrm{ox}}\,(V-V_{\mathrm{th}})^{2}$",
"2.6": r"$\dfrac{(P/A)'}{(P/A)}=\kappa^{2}\left(\dfrac{V'}{V}\right)^{2}$",
"2.7": r"$I_D\propto\exp\!\left(\dfrac{q\,(V_G-V_{\mathrm{th}})}{m\,kT}\right),\qquad m=1+\dfrac{C_d}{C_{\mathrm{ox}}}$",
"2.8": r"$S=m\,\dfrac{kT}{q}\,\ln 10\;\geq\;\dfrac{kT}{q}\,\ln 10\approx 60\ \mathrm{mV/dec}$",
"2.9": r"$\tau_d\propto\dfrac{V_{dd}}{(V_{dd}-V_{\mathrm{th}})^{a}}$",
"2.10": r"$P=\alpha\,C\,V_{dd}^{2}f+N\,I_{\mathrm{off}}\,V_{dd}$",
"2.12": r"$\mathcal{T}\approx\exp\!\left(-\dfrac{2\,t_{\mathrm{ox}}\sqrt{2\,m^{*}\phi_B}}{\hbar}\right)$",
"2.11": r"$C_{\mathrm{ox}}=\dfrac{\varepsilon_{\mathrm{ox}}\,\varepsilon_{0}}{t_{\mathrm{ox}}}$",
"2.13": r"$\mathrm{EOT}=t_{\mathrm{hk}}\times\dfrac{\varepsilon_{\mathrm{SiO_2}}}{\varepsilon_{\mathrm{hk}}}$",
"2.14": r"$\lambda_n=\sqrt{\dfrac{\varepsilon_{\mathrm{si}}\,t_{\mathrm{si}}\,t_{\mathrm{ox}}}{n\,\varepsilon_{\mathrm{ox}}}}$",
"2.15": r"$\Delta V_{\mathrm{th}}\propto\exp\!\left(-\dfrac{L}{2\lambda_n}\right)$",
"2.16": r"$L_g=L_0\,r^{\,g}\quad\Longrightarrow\quad r=\left(\dfrac{L_g}{L_0}\right)^{1/g}$",
"2.17": r"$D=0.6\times\dfrac{N_{\mathrm{NAND2}}}{A_{\mathrm{NAND2}}}+0.4\times\dfrac{N_{\mathrm{SFF}}}{A_{\mathrm{SFF}}}$",
}
for k,s in E.items():
    h = 15 if r"\dfrac" in s else 9
    fig=plt.figure(figsize=(150*MM,h*MM))
    fig.text(0.5,0.5,s,ha="center",va="center",fontsize=12)
    fig.text(0.995,0.5,f"({k})",ha="right",va="center",fontsize=11)
    fig.savefig(f"eq{k}.png",dpi=600,transparent=True); plt.close(fig)
print("ok", len(E))

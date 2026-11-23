import matplotlib as mpl, matplotlib.pyplot as plt
mpl.rcParams.update({"mathtext.fontset":"stix","font.family":"STIXGeneral"})
MM=1/25.4
E={
"1.1": r"$p_i=\dfrac{\exp(z_i/T)}{\sum_{j=1}^{V}\exp(z_j/T)}$",
"1.2": r"$H=-\sum_{i}\,p_i\,\log_2 p_i$",
"1.3": r"$C_{\mathrm{inf}}\approx 2\,N\,n$",
"1.4": r"$C_{\mathrm{train}}\approx 6\,N\,D$",
"1.5": r"$L(N,D)=E+\dfrac{A}{N^{\alpha}}+\dfrac{B}{D^{\beta}}$",
"1.6": r"$P=\min\left(P_{\mathrm{peak}},\ I\times B_{\mathrm{mem}}\right)$",
"1.7": r"$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\!\left(\dfrac{QK^{\mathrm{T}}}{\sqrt{d_k}}\right)V$",
"1.8": r"$M_{\mathrm{KV}}=2\times n_{\mathrm{layer}}\times n_{\mathrm{kv}}\times d_{\mathrm{head}}\times b\times n$",
}
for k,s in E.items():
    tall = r"\dfrac" in s
    h = 15 if tall else 9
    fig=plt.figure(figsize=(150*MM,h*MM))
    fig.text(0.5,0.5,s,ha="center",va="center",fontsize=12)
    fig.text(0.995,0.5,f"({k})",ha="right",va="center",fontsize=11)
    fig.savefig(f"eq{k}.png",dpi=600,transparent=True)
    plt.close(fig)
print("ok")

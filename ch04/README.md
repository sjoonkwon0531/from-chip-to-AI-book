# 4장. 빛보다 가는 선을 어떻게 빛으로 그릴까?

본문은 쉽게 쓰고, 식과 유도는 장 끝 부록(4.A~4.C)에 두었습니다.

## 그림

| 책 번호 | 파일 | 내용 | 자료의 성격 |
|---|---|---|---|
| Figure 4.1 | `fig4_1_process_loop` | 증착, 감광액 도포, 노광, 현상, 식각, 세정이 수십 번 되풀이되는 공정 순환 | 모식도 |
| Figure 4.2 | `fig4_2_wavelength_resolution` | 노광 세대별 파장과 레일리 식으로 계산한 최소 선폭 | 계산. 식 (4.1), k₁ = 0.3으로 통일 |
| Figure 4.3 | `fig4_3_immersion` | (a) 건식 노광, (b) 액침 노광에서 빛이 렌즈를 빠져나가는 각도 | 모식도. 식 (4.3), 물의 굴절률 1.44 |
| Figure 4.4 | `fig4_4_euv_mirrors_photons` | (a) 거울 반사를 거듭할 때 남는 빛, (b) 10×10 nm 면적에 떨어지는 광자 수 | 계산. 식 (4.4)~(4.6), 반사율 0.7, 선량 30 mJ/cm² |
| Figure 4.5 | `fig4_5_yield` | (a) 칩 면적에 따른 수율, (b) 300 mm 웨이퍼 한 장의 칩 수와 양품 수 | 계산. 식 (4.7)~(4.9), D₀ = 0.1 cm⁻² (가정값) |

`figures/`에는 600 dpi PNG와 벡터 PDF가 있습니다.

```bash
cd ch04/scripts && python3 make_figs4.py
python3 make_eqs.py   # 식 PNG, tex.json, TeX 목록
```

`equations/tex.json`에 각 식의 TeX 코드가 있고, 1~4장 전체 목록은 `tools/equations_tex_ch01-04.tex`입니다.

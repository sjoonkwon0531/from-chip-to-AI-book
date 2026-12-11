# 3장. 모래는 흔한데, 왜 반도체 소재 때문에 나라가 흔들릴까?

3장부터는 본문을 쉽게 쓰고, 식과 유도는 장 끝 부록(3.A~3.D)으로 옮겼습니다.

## 그림

| 책 번호 | 파일 | 내용 | 자료의 성격 |
|---|---|---|---|
| Figure 3.1 | `fig3_1_sand_to_wafer` | (a) 모래에서 웨이퍼까지의 공정 흐름, (b) 순도 등급별로 원자 10억 개에 섞인 남의 원자 수 | 모식도와 순도 등급의 환산 |
| Figure 3.2 | `fig3_2_doping` | 순수한 실리콘, n형(인), p형(붕소)의 결합 모식도 | 모식도 |
| Figure 3.3 | `fig3_3_ni_temperature` | 실리콘과 저마늄에서 온도에 따라 열로 풀려나는 전자의 수 | 계산. 식 (3.2), 300 K 값 Si 1e10, Ge 2e13 cm⁻³, 띠틈의 온도 변화는 무시 |
| Figure 3.4 | `fig3_4_oxidation` | (a) 산화막이 자라는 원리, (b) 정규화한 딜-그로브 곡선 | 모식도와 계산. 식 (3.5)~(3.7), 상대 단위 |
| Figure 3.5 | `fig3_5_czochralski` | (a) 초크랄스키 장치 모식도, (b) 잉곳 속 불순물 농도(샤일 식) | 모식도와 계산. 식 (3.8), 분배 계수 B 0.8, P 0.35, Fe 8e-6 (Trumbore 1960) |

```bash
cd ch03/scripts && python3 make_figs3.py
cd ../equations && python3 make_eqs.py   # PNG, tex.json, TeX 목록
```

`equations/tex.json`에는 각 식의 TeX 코드가 들어 있습니다. 출판사 조판용 1~3장 전체 목록은 `tools/equations_tex_ch01-03.tex`입니다.

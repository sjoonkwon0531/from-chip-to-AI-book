# 1장. AI 모델은 학습이 다 되었다면서, 왜 대답할 때마다 돈이 든다는 것일까?

## 그림

| 책 번호 | 파일 | 내용 | 만드는 코드 | 자료의 성격 |
|---|---|---|---|---|
| Figure 1.1 | `fig1_1_token_count` | 같은 뜻의 문장을 영어, 중국어, 한국어로 쓰고 토크나이저 다섯 개로 센 토큰 수 | `make_fig1_1_token_count.py` | 실측 (아래 실습) |
| Figure 1.2 | `fig1_2_embedding` | 문장이 토큰, 번호, 숫자 목록(임베딩)으로 바뀌는 과정 | `make_figs.py` | 모식도. 자르는 위치와 번호는 예시 |
| Figure 1.3 | `fig1_3_highdim` | 무작위 두 방향의 코사인 유사도 분포(2, 100, 8,192차원)와 1/√d 곡선 | `make_fig1_3_highdim.py` | 몬테카를로 계산 (난수 시드 고정) |
| Figure 1.4 | `fig1_4_softmax` | 온도에 따른 소프트맥스 확률 | `make_figs.py` | 계산. 다섯 후보의 점수는 가상값 |
| Figure 1.5 | `fig1_5_train_infer` | GPT-3 크기 모델의 누적 추론 연산량과 학습 연산량 비교 | `make_figs.py` | 계산. 질문 하나에 토큰 1,000개 가정 |
| Figure 1.6 | `fig1_6_roofline` | 엔비디아 H100의 루프라인 | `make_figs.py` | 계산. 16비트 최고 성능 약 989 TFLOPS, 메모리 대역폭 3.35 TB/s (제조사 공개값) |
| Figure 1.7 | `fig1_7_kvcache` | 라마 3 70B 구조에서 글 길이에 따른 KV 캐시 크기, H100 8장의 메모리 배분 | `make_figs.py` | 계산. 식 (1.8) |

```bash
cd ch01/scripts
python3 make_figs.py                    # Figure 1.2, 1.4, 1.5, 1.6, 1.7
python3 make_fig1_1_token_count.py      # Figure 1.1
python3 make_fig1_3_highdim.py          # Figure 1.3
```

## 수식

`equations/make_eqs.py`가 본문 식 (1.1)부터 (1.8)까지를 PNG(600 dpi)로 만듭니다. 결과는 `equations/png/`에 있습니다.

## 실습: 토큰을 직접 세어 보기 (`tokenizer-experiment/`)

본문 상자 "토큰을 직접 세어 보기: 영어, 중국어, 한국어"의 실험입니다. 같은 뜻의 문장을 세 언어로 써서, 공개된 토크나이저 다섯 개가 각각 몇 개의 토큰으로 자르는지 셉니다. 인터넷 연결 없이 npm 패키지에 들어 있는 어휘 사전만으로 돌아갑니다.

```bash
cd ch01/tokenizer-experiment
npm install
node token_count.mjs
```

| 토크나이저 | npm 패키지 |
|---|---|
| GPT-2 (2019), GPT-4 cl100k_base (2023), GPT-4o o200k_base (2024) | `js-tiktoken` 1.0.21 |
| 라마 2 (2023) | `llama-tokenizer-js` 1.2.2 |
| 라마 3 (2024) | `llama3-tokenizer-js` 1.2.0 |

특수 토큰(문장 시작과 끝 표시)은 세지 않았습니다. `results.txt`는 2026-11-21에 돌린 결과입니다. 문단(세 문장) 기준 결과는 다음과 같습니다.

| 토크나이저 | 영어 | 중국어 | 한국어 |
|---|---|---|---|
| GPT-2 | 38 | 125 | 165 |
| GPT-4 (cl100k) | 38 | 62 | 73 |
| 라마 2 | 42 | 69 | 123 |
| GPT-4o (o200k) | 37 | 42 | 45 |
| 라마 3 | 38 | 45 | 48 |

`token_count.mjs` 안의 `texts`에 다른 문장을 넣어 보면, 같은 내용이라도 언어와 토크나이저에 따라 토큰 수(곧 AI 서비스의 계산량과 요금)가 얼마나 달라지는지 직접 확인할 수 있습니다. 스크립트는 짧은 문장이 실제로 어떻게 잘리는지도 출력합니다.

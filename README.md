# AI는 무엇으로 움직이는가: 칩에서 AI까지 (from chip to AI)

권석준 저, 한빛미디어 (2026, 집필 중)

이 저장소는 책의 각 장에 쓰인 그림, 그림을 만든 코드, 수식 이미지, 독자가 직접 해 볼 수 있는 실습을 장별로 모아 둔 저장소입니다. 원고 본문은 아직 들어 있지 않습니다.

## 폴더 구성

| 폴더 | 내용 |
|---|---|
| [`ch01/`](ch01/) | 1장. AI 모델은 학습이 다 되었다면서, 왜 대답할 때마다 돈이 든다는 것일까? |
| [`ch02/`](ch02/) | 2장. '3나노' 칩 안에는 왜 3나노짜리가 없을까? |
| [`ch03/`](ch03/) | 3장. 모래는 흔한데, 왜 반도체 소재 때문에 나라가 흔들릴까? |
| [`ch04/`](ch04/) | 4장. 빛보다 가는 선을 어떻게 빛으로 그릴까? |
| [`tools/`](tools/) | 원고를 Word 파일로 조립하는 도구 (저자용) |

각 장 폴더는 같은 구조를 따릅니다.

```
chNN/
  figures/     책에 실린 그림 (PNG 600 dpi, PDF 벡터)
  scripts/     그림을 다시 만드는 Python 코드
  equations/   본문 수식 이미지를 만드는 코드와 결과 PNG
  (실습 폴더)   독자가 직접 실행해 볼 수 있는 코드
```

그림 파일 이름의 번호는 책의 그림 번호와 같습니다. 예를 들어 `ch02/figures/fig2_4_tunnel.png`는 책의 Figure 2.4입니다.

## 그림 다시 만들기

```bash
pip install -r requirements.txt
cd ch02/scripts
python3 make_sims.py      # 결과가 현재 폴더에 PNG와 PDF로 저장됩니다
```

- 그림은 최종 인쇄 폭(120 mm)으로 그립니다. 코드에 적힌 글자 크기(pt)가 책에서 보이는 크기와 같습니다.
- 글꼴은 Arial Narrow를 씁니다. 없으면 글자 폭이 같은 Liberation Sans Narrow를 쓰고, 한글은 Noto Sans CJK KR로 대체됩니다. Linux에서 Liberation Sans Narrow를 설치하는 방법은 아래와 같습니다.

```bash
sudo apt-get install -y fontforge fonts-noto-cjk
git clone --depth 1 https://github.com/liberationfonts/liberation-sans-narrow.git /tmp/lsn
mkdir -p ~/.fonts
for f in /tmp/lsn/src/*.sfd; do
  fontforge -lang=ff -c 'Open($1); Generate($2)' "$f" ~/.fonts/"$(basename "${f%.sfd}").ttf"
done
fc-cache -f && rm -rf ~/.cache/matplotlib
```

- 그림은 흑백 인쇄를 기준으로 회색조로 그렸습니다.
- `sjfig.py`는 그림 크기, 글꼴, 패널 라벨(a, b, c)과 자동 점검(`audit`)을 맡는 공용 모듈입니다. 각 장의 `scripts/`에 같은 파일이 들어 있습니다.

## 모형 계산과 가정에 대해

몇몇 그림은 실측 자료가 아니라 본문 수식으로 계산한 모형 그림입니다. 어떤 값이 가정값인지는 각 장 README와 코드 주석에 적어 두었습니다. 책의 캡션에도 같은 내용이 들어 있습니다.

## 검증 환경

Python 3.11, matplotlib 3.11.2, numpy 2.5.3, Node.js 22 (2026-11-23 기준). 이 환경에서 다시 그린 그림은 책에 들어간 그림과 픽셀 단위로 같습니다.

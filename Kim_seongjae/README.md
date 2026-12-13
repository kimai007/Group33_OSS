# Image-based Pac-Man

## 1. 프로젝트 개요

이 프로젝트는 **이미지에서 미로의 벽을 추출하고, 추출한 미로를 게임 맵으로 활용하는 Python 기반 팩맨 게임**입니다.

일반적인 게임 맵을 코드로 직접 설계하는 대신, 흑백 미로 이미지를 입력으로 사용합니다. OpenCV로 이미지의 어두운 영역을 벽으로 판별하고, 그 결과를 Pygame에 전달하여 게임 화면과 충돌 판정에 활용합니다.

### 주요 기능

- **이미지 기반 맵 생성**: 입력한 미로 이미지에서 벽 영역을 추출합니다.
- **팩맨 이동**: 방향키로 팩맨을 상하좌우로 움직일 수 있습니다.
- **벽 충돌 판정**: 팩맨과 적 캐릭터가 벽을 통과하지 못하도록 검사합니다.
- **적 캐릭터 이동**: 여러 적 캐릭터가 각자의 방향으로 이동하며, 벽을 만나면 오른쪽으로 방향을 전환합니다.
- **먹이 및 점수**: 맵에 배치된 먹이를 획득하면 점수가 1점씩 증가합니다.
- **제한 시간 및 등급**: 2분 동안 생존하면 게임에서 승리하며, 최종 점수에 따라 등급을 부여합니다.
  - S: 20점 이상
  - A: 10점 이상
  - B: 5점 이상
  - C: 5점 미만
- **게임 종료 조건**: 적 캐릭터와 충돌하면 게임이 종료됩니다.

### 프로그램 구성

```text
project/
├── main.py           # 프로그램 실행 및 모듈 연결
├── detect_lines.py   # OpenCV를 이용한 이미지 처리 및 벽 영역 추출
├── make_game.py      # Pygame 게임 화면, 캐릭터, 이동 및 충돌 처리
├── image/            # 게임 맵으로 사용할 미로 이미지
├──Demo_images/       # Demo README.md에 사용된 데모 이미지
└── README.md
```

### 동작 과정

1. `main.py`가 입력 이미지 경로를 전달합니다.
2. `detect_lines.py`가 이미지를 읽고 벽 영역을 추출하여 mask를 생성합니다.
3. `main.py`가 생성된 mask를 게임 모듈에 전달합니다.
4. `make_game.py`가 mask를 바탕으로 미로를 표시하고 게임을 실행합니다.
5. 플레이어는 방향키로 팩맨을 조작하고, 먹이를 획득하며 적을 피합니다.

---

## 2. 데모 및 실행 예시

### 입력 미로 이미지

게임 맵으로 사용하는 원본 미로 이미지의 예시입니다.

![Input maze](Demo_images/demo.png)

### 게임 실행 화면

미로 이미지에서 추출한 벽을 파란색으로 표시하고, 팩맨·적 캐릭터·먹이·점수·타이머를 배치한 실행 화면입니다.

![Gameplay screenshot](Demo_images/demo_result.png)

---

## 3. 사용 패키지 및 버전

| 패키지 | 용도 | 제작 버전 |
|---|---|---|
| Python | 프로그램 실행 | 3.13.0 |
| OpenCV (`opencv-python`) | 미로 이미지 읽기 및 이미지 처리 | 5.1.0.95 |
| NumPy | 이미지 배열 및 mask 처리 | 2.5.5 |
| Pygame | 게임 화면, 캐릭터 렌더링, 키보드 입력 및 게임 루프 | 2.6.1 |

이 프로젝트의 코드에는 `match/case` 문법이 사용되므로 **Python 3.10 이상**이 필요합니다.

### 설치된 패키지 버전 확인

프로젝트의 가상환경을 활성화한 터미널에서 다음 명령어를 실행합니다.

```bash
python --version
python -m pip show opencv-python numpy pygame
```

### 패키지 설치

가상환경을 활성화한 뒤 다음 명령어를 실행합니다.

```bash
python -m pip install opencv-python numpy pygame
```

---

## 4. 실행 방법

### 1) 저장소 복제

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2) 가상환경 생성 및 활성화 (권장)

Windows 기준입니다.

```bash
python -m venv pjt_venv
pjt_venv\Scripts\activate
```

### 3) 패키지 설치

```bash
python -m pip install opencv-python numpy pygame
```

### 4) 게임 실행

```bash
python main.py
```

프로그램이 실행되면 터미널에 사용하고 싶은 image 폴더 속 이미지의 이름을 입력합니다.
예를 들어 image\sample.png를 사용하고 싶으면, 터미널에 sample.png를 입력해주십시오.

### 조작 방법

| 키 | 기능 |
|---|---|
| ↑ | 위쪽 이동 |
| ↓ | 아래쪽 이동 |
| ← | 왼쪽 이동 |
| → | 오른쪽 이동 |

---

## 5. 참고 자료

프로젝트에서 사용한 라이브러리의 설치 및 기능을 확인할 수 있는 공식 자료입니다.

- [가천대학교 OSS 13주차 openCV 1] - openCV 관련 기초
- [Pygame 공식 문서](https://www.pygame.org/docs/) — 게임 화면, 키보드 입력, 도형 그리기 및 게임 루프
- [Pygame 설치 안내](https://www.pygame.org/wiki/GettingStarted) — Pygame 설치 방법
- [OpenCV 공식 문서](https://docs.opencv.org/) — 이미지 읽기 및 이미지 처리 기능
- [opencv-python 패키지](https://pypi.org/project/opencv-python/) — Python용 OpenCV 패키지 설치 정보
- [NumPy 공식 문서](https://numpy.org/doc/) — 배열 및 이미지 데이터 처리

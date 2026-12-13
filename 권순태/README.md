# Auto Face Mosaic Processor (얼굴 자동 모자이크 처리기)

## 1. 프로젝트 소개
SNS 업로드, 브이로그 제작, 개인정보 보호가 필요한 문서 작업 시 사진 속 인물의 얼굴을 일일이 수동으로 가리는 번거로움을 줄이기 위해 개발한 **OpenCV 기반 자동 얼굴 모자이크 프로그램**입니다.

## 2. 동작 원리
1. **이미지 로드 및 그레이스케일 변환**: 입력 이미지(`examples/sample.jpg`)를 불러온 뒤 얼굴 검출 정확도와 연산 속도를 높이기 위해 흑백(Grayscale)으로 변환합니다.
2. **Haar Cascade 얼굴 탐지**: OpenCV의 사전학습 모델(`haarcascade_frontalface_default.xml`)을 이용해 사진 내 모든 인물의 얼굴 좌표 `(x, y, w, h)`를 자동으로 추출합니다.
3. **픽셀화(Pixelation) 모자이크 적용**: 검출된 얼굴 영역(ROI)을 `ratio` 비율(기본값 `0.05`)로 극단적으로 축소(`INTER_LINEAR`)한 뒤, 다시 원래 크기로 최근접 이웃 보간법(`INTER_NEAREST`) 확대하여 모자이크 효과를 생성합니다.

## 3. 실행 결과 비교
| 원본 이미지 (`sample.jpg`) | 모자이크 처리 결과 (`result.jpg`) |
| :---: | :---: |
| ![원본](examples/sample.jpg) | ![결과](examples/result.jpg) |

## 4. 디렉토리 구조
```text
권순태/
├── main.py              # 프로그램 실행 진입점
├── mosaic.py            # 얼굴 탐지 및 모자이크 처리 핵심 모듈
├── face.xml             # OpenCV Haar Cascade 얼굴 인식 모델
├── requirements.txt     # 필수 패키지 목록 (opencv-python, numpy)
├── run.cmd              # Windows 원클릭 실행 배치 파일
└── examples/
    ├── sample.jpg       # 테스트용 원본 이미지
    └── result.jpg       # 모자이크 변환 결과 이미지

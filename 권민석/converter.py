from pathlib import Path
import cv2
import numpy as np


def convert(path, width, chars):
    # 파일을 바이트로 읽으면 Windows의 한글 경로도 처리할 수 있다.
    data = Path(path).read_bytes()
    if not data:
        raise ValueError("빈 파일입니다.")
    img = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError("읽을 수 없는 이미지입니다.")

    # 글자 한 칸은 가로보다 세로가 길어서 줄 수를 절반으로 줄인다.
    h, w = img.shape
    height = max(1, round(width * h / w * 0.5))
    if height > 1000:
        raise ValueError("이미지가 너무 깁니다. 가로 글자 수를 줄여 주세요.")
    small = cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)

    lines = []
    for y in range(height):
        line = ""
        for x in range(width):
            # 밝기 0~255를 문자열의 인덱스 0~(길이-1)로 나눈다.
            brightness = int(small[y, x])
            index = brightness * len(chars) // 256
            line += chars[index]
        lines.append(line)
    return "\n".join(lines)

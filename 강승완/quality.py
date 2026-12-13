"""같은 장면을 찍은 여러 사진의 선명도와 밝기 비교."""
import cv2
import numpy as np


def measure(path):
    # Windows의 한글 폴더에서도 읽을 수 있도록 바이트로 불러온다.
    image = cv2.imdecode(np.frombuffer(path.read_bytes(), np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("사진을 읽을 수 없습니다.")
    h, w = image.shape[:2]
    scale = 1000 / max(h, w)
    size = (max(1, round(w * scale)), max(1, round(h * scale)))
    image = cv2.resize(image, size, interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    detail = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    mean = float(gray.mean())
    light = 100 * (1 - abs(mean - 127.5) / 127.5)
    thumb = cv2.resize(image, (max(1, round(size[0] * 0.36)),
                              max(1, round(size[1] * 0.36))), interpolation=cv2.INTER_AREA)
    return dict(path=path, detail=detail, mean=mean, light=light, thumb=thumb)


def rank_photos(rows, weight):
    # 최고 분산을 기준으로 비교한다. 전부 단색이면 선명도는 0이다.
    peak = max(row['detail'] for row in rows)
    for row in rows:
        sharp = 100 * row['detail'] / peak if peak else 0.0
        row['sharp'] = sharp
        row['score'] = weight * sharp + (1 - weight) * row['light']
    return sorted(rows, key=lambda r: (-r['score'], r['path'].name))

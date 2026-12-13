"""상위 6장의 사진과 점수를 한 장으로 보여 준다."""
import cv2
import numpy as np

INK = (53, 40, 23)       # OpenCV 색상 순서: B, G, R
TEAL = (111, 108, 0)
GRAY = (109, 98, 81)


def save_preview(rows, weight, path):
    count = min(6, len(rows))
    cols = min(3, count)
    width = 48 + cols * 420
    height = 154 + ((count + 2) // 3) * 526
    board = np.full((height, width, 3), (247, 246, 241), np.uint8)

    def text(s, x, y, size=0.65, color=INK, thick=1):
        cv2.putText(board, s, (x, y), cv2.FONT_HERSHEY_SIMPLEX,
                    size, color, thick, cv2.LINE_AA)

    text("Best Shot Selector", 40, 59, 1.34, INK, 3)
    text(f"TOP {count} OF {len(rows)}    /    Sharpness {weight:.0%}    /    Brightness {1-weight:.0%}",
         42, 100, 0.7, GRAY, 2)
    for i, row in enumerate(rows[:count]):
        x, y = 34 + 420 * (i % 3), 126 + 526 * (i // 3)
        board[y:y+506, x:x+400] = 255
        accent = TEAL if i < 3 else GRAY
        board[y:y+5, x:x+400] = accent
        text(f"#{i+1:02}", x+20, y+43, 0.79, accent, 2)
        name = row["path"].name
        label = name if name.isascii() and len(name) <= 21 else "See ranking.csv"
        text(label, x+95, y+42, 0.63)
        thumb = row["thumb"]
        h, w = thumb.shape[:2]
        a, b = x + (400-w)//2, y+58+(360-h)//2
        board[y+58:y+418, x+20:x+380] = (243, 242, 238)
        board[b:b+h, a:a+w] = thumb
        text(f"{row['score']:.1f}", x+20, y+475, 1.12, accent, 2)
        text(f"Sharp   {row['sharp']:5.1f}", x+180, y+452, 0.61)
        text(f"Light     {row['light']:5.1f}", x+180, y+482, 0.61)
    ok, data = cv2.imencode(".jpg", board, [cv2.IMWRITE_JPEG_QUALITY, 92])
    if not ok:
        raise OSError("비교표를 저장하지 못했습니다.")
    path.write_bytes(data.tobytes())

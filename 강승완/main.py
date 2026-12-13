"""사진을 분석하고 순위표, CSV, 상위 3장 사본을 저장한다."""
import argparse
import csv
from datetime import datetime
from pathlib import Path
import shutil

import cv2
from quality import measure, rank_photos
from report import save_preview

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="같은 장면에서 잘 나온 사진 찾기")
    parser.add_argument("--sharp-weight", type=float, default=0.7, help="선명도 비중 (0~1)")
    weight = parser.parse_args().sharp_weight
    if not 0 <= weight <= 1:
        parser.error("선명도 비중은 0에서 1 사이로 입력하세요.")

    photos = ROOT / "photos"
    photos.mkdir(exist_ok=True)
    rows = []
    for path in sorted(photos.iterdir()):
        if path.is_file() and path.suffix.lower() in {".jpg", ".jpeg", ".png"}:
            try:
                rows.append(measure(path))
            except (ValueError, OSError, cv2.error):
                print("건너뜀:", path.name)
    if len(rows) < 2:
        raise SystemExit("photos 폴더에 읽을 수 있는 JPG 또는 PNG 사진을 2장 이상 넣으세요.")

    ranked = rank_photos(rows, weight)
    run = ROOT / "results" / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    top = run / "top3"
    top.mkdir(parents=True)
    with (run / "ranking.csv").open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["rank", "file", "lap_var", "mean_gray", "sharp", "light", "score", "sharp_weight"])
        for i, row in enumerate(ranked, start=1):
            path = row["path"]
            values = [round(row[k], 2) for k in ("detail", "mean", "sharp", "light", "score")]
            writer.writerow([i, path.name, *values, weight])
            print(f"{i}. {path.name}   {row['score']:.1f} pts")
            if i <= 3:
                shutil.copyfile(path, top / f"{i}_{path.name}")

    save_preview(ranked, weight, run / "ranking.jpg")
    demo = ROOT / "demo" / "ranking.jpg"
    demo.parent.mkdir(exist_ok=True)
    shutil.copyfile(run / "ranking.jpg", demo)
    print("CSV / TOP 3:", run)
    print("Preview:", demo)


if __name__ == "__main__":
    main()

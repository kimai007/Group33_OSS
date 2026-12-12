from pathlib import Path
from html import escape
import cv2
from converter import convert

BASE = Path(__file__).resolve().parent


def choose_chars():
    print("1. 기본   2. 숫자   3. 직접 입력")
    while True:
        mode = input("문자 스타일 [1] > ").strip()
        if mode in ("", "1"):
            return "@%#*+=-:. "
        if mode == "2":
            return "864210. "
        if mode == "3":
            chars = input("진한 문자부터 연한 문자까지 입력 (예: #+. ) > ")
            if chars.isascii() and chars.isprintable() and len(set(chars)) >= 2:
                return chars
            print("서로 다른 영문, 숫자, 기호, 공백을 두 종류 이상 넣어 주세요.")
        else:
            print("1, 2, 3 중에서 선택하세요.")


def main():
    print("=== ASCII Art Converter ===")
    name = input("이미지 경로 [Enter: 예시 고양이] > ").strip().strip('"')
    path = BASE / (name or "examples/cat.png")
    while True:
        width = input("한 줄의 글자 수 20~200 [80] > ").strip() or "80"
        if width.isascii() and width.isdigit() and len(width) <= 3 and 20 <= int(width) <= 200:
            break
        print("20부터 200 사이의 정수를 입력하세요.")

    chars = choose_chars()
    reverse = input("어두운 배경에 맞게 명암을 반전할까요? (y/N) > ").lower().strip() == "y"
    if reverse:
        chars = chars[::-1]

    try:
        art = convert(path, int(width), chars)
        folder = BASE / "results"
        folder.mkdir(exist_ok=True)
        colors = "background:#121820;color:white" if reverse else "background:white;color:#121820"
        page = ('<!doctype html><meta charset="utf-8"><title>ASCII Art</title>'
                '<style>body{' + colors + '}pre{font:16px/1.2 Consolas,monospace;width:max-content;margin:32px auto}</style>'
                '<pre>' + escape(art) + '</pre>')
        (folder / "art.txt").write_text(art, encoding="utf-8")
        (folder / "art.html").write_text(page, encoding="utf-8")
        print(art)
        print("저장 위치:", folder)
        print("브라우저에서 art.html을 열면 줄바꿈 없이 볼 수 있어요.")
    except (OSError, ValueError, cv2.error) as error:
        print("변환 실패:", error)


if __name__ == "__main__":
    main()

import os
from mosaic import apply_face_mosaic

def main():
    input_path = os.path.join("examples", "sample.jpg")
    output_path = os.path.join("examples", "result.jpg")
    print("=== Auto Face Mosaic Processor ===")
    try:
        count = apply_face_mosaic(input_path, output_path, ratio=0.05)
        print(f"[Done] {count} face(s) detected and mosaicked.")
        print(f"[Saved] {output_path}")
    except Exception as e:
        print(f"[Error] {e}")

if __name__ == "__main__":
    main()

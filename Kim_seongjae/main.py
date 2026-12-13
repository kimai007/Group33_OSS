import detect_lines
import make_game

print("===========================================================\n[Title]: CONVERT image to Pacman Map\n[Maker]: kimai007\n[Version]: 1.0.0\n===========================================================")
print("[Description]\nIf you insert your own image in image folder and type the image name, you can make a your own Pacman Map\n[Victory condition]\nIf you can survive for the 2 minutes, you win\n[Defeat condition]\nIf you touch the enemies, you defeat\n===========================================================")

height, width, mask = detect_lines.dtc_lines()
make_game.mk_game(height, width, mask)

print("Program finished, Thank you for playing!")
import cv2
import math

def dtc_lines():
    #coordinate = []
    input_image = ".\\image\\sample.png"
    src = cv2.imread(input_image)
    height, width = src.shape[:2]
    cpy = src.copy()
    gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    #canny = cv2.Canny(gray, 4700, 5000, apertureSize=5, L2gradient=True)
    #lines = cv2.HoughLinesP(canny, 0.8, math.pi / 180, 90, minLineLength=1, maxLineGap=40)

    '''for i in lines:
        #print(i)
        x1 = int(i[0])
        x2 = int(i[1])
        y1 = int(i[2])
        y2 = int(i[3])
        cv2.line(cpy, (int(i[0]), int(i[1])), (int(i[2]), int(i[3])), (0, 0, 255), 2)

        coordinate.append((x1, x2, y1, y2))

    return coordinate, cpy
    '''
    
    mask = cv2.inRange(gray, 0, 80)
    #print(mask)
    return height, width, mask

'''''
dtc_lines()

object, cpy = dtc_lines()
print(object)

cpy, color = dtc_lines()
mask = cv2.inRange(color, 0, 80)



cpy[mask>0] = (0, 0, 255)
print(cpy)

cv2.namedWindow("abc", cv2.WINDOW_NORMAL)
cv2.imshow("abc", cpy)
cv2.waitKey(0)
cv2.destroyAllWindows()
'''



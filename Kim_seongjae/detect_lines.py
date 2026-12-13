import cv2
import math

def dtc_lines():
    image_name = input("Please, type the image name (ex. sample.png):")
    path_frame = ".\\image\\"
    input_image= path_frame + image_name
    src = cv2.imread(input_image)
    height, width = src.shape[:2]
    cpy = src.copy()
    gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)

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



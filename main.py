import cv2


def goruntu_yukle(yol):
    img = cv2.imread(yol)
    if img is None:
        raise FileNotFoundError(yol)
    return img


def gri_ve_esikle(img):
    gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
    _, ikili = cv2.threshold(bulanik, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return ikili

import sys
import cv2
from on_isleme import goruntu_yukle, gri_ve_esikle

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: python main.py <görüntü_yolu>")
        sys.exit(1)

    img = goruntu_yukle(sys.argv[1])
    ikili = gri_ve_esikle(img)
    cv2.imwrite("cikti_ikili.png", ikili)

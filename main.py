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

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

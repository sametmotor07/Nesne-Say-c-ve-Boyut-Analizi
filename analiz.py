import cv2

MIN_ALAN = 150


def temizle(ikili):
    cekirdek = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    acik = cv2.morphologyEx(ikili, cv2.MORPH_OPEN, cekirdek, iterations=2)
    return cv2.morphologyEx(acik, cv2.MORPH_CLOSE, cekirdek, iterations=2)


def konturlari_bul(temiz):
    konturlar, _ = cv2.findContours(temiz, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    toplam = temiz.shape[0] * temiz.shape[1]
    return [k for k in konturlar if MIN_ALAN <= cv2.contourArea(k) <= 0.5 * toplam]


def alanlari_hesapla(konturlar):
    return [int(cv2.contourArea(k)) for k in konturlar]

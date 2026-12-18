import sys
import cv2
from on_isleme import goruntu_yukle, gri_ve_esikle
from analiz import temizle, konturlari_bul, alanlari_hesapla


def isaretle(img, konturlar):
    sonuc = img.copy()
    for i, k in enumerate(konturlar, start=1):
        alan = int(cv2.contourArea(k))
        x, y, w, h = cv2.boundingRect(k)
        cv2.drawContours(sonuc, [k], -1, (0, 255, 0), 2)
        cv2.putText(sonuc, f"{i}: {alan}px", (x, max(y - 8, 15)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    cv2.putText(sonuc, f"Toplam: {len(konturlar)}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    return sonuc


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: python main.py <görüntü_yolu>")
        sys.exit(1)

    img = goruntu_yukle(sys.argv[1])
    temiz = temizle(gri_ve_esikle(img))
    konturlar = konturlari_bul(temiz)
    alanlar = alanlari_hesapla(konturlar)
    print("Nesne sayısı:", len(konturlar))
    for i, alan in enumerate(alanlar, start=1):
        print(f"Nesne {i}: alan = {alan} piksel")
    cv2.imwrite("sonuc.png", isaretle(img, konturlar))

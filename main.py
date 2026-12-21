import sys
import cv2
from on_isleme import goruntu_yukle, gri_ve_esikle
from analiz import temizle, konturlari_bul, alanlari_hesapla
from gorsellestirme import isaretle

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
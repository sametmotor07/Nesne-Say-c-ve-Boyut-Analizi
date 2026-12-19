import sys
import cv2
from on_isleme import goruntu_yukle, gri_ve_esikle
from analiz import temizle, konturlari_bul, alanlari_hesapla

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: python main.py <görüntü_yolu>")
        sys.exit(1)

    img = goruntu_yukle(sys.argv[1])
    temiz = temizle(gri_ve_esikle(img))
    konturlar = konturlari_bul(temiz)
    print("Nesne sayısı:", len(konturlar))
    for i, alan in enumerate(alanlari_hesapla(konturlar), start=1):
        print(f"Nesne {i}: alan = {alan} piksel")
    cv2.imwrite("cikti_temiz.png", temiz)    

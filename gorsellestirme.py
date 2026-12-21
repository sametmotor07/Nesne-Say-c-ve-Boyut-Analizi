import cv2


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
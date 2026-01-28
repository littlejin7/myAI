# QRcode.py

import qrcode
import time
import cv2 #이미지 처리

url = 'https://www.google.com'
qr_img = qrcode.make(url)
qr_img.save(stream ='./images/gg_QR.png')
print('QR testing..., 저장성공')
time.sleep(1)

image = cv2.imread('./images/gg_QR.png')
cv2.imshow('QR', image)
cv2.waitKey(0) #키 입력까지 대기
cv2.destroyAllWindows()  #메모리상에 남아있는 cv2창 close()

#터미널에 pip install qrcode
#pip install cv2 에러나면,
#pip install opencv-python
print('QR 열기 성공')





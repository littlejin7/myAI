#testfaker.py

import qrcode
import cv2
from faker import Faker

my = Faker()
for k in range(5):
    print(my.ipv4_private()) #랜덤 ip주소

data = Faker('ko_KR')
for k in range(5):
    print(data.name())

data = Faker('ko_KR')
for k in range(5):
    print(data.address())



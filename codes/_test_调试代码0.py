"""
需要学学的库：copy、partial、threading
"""

import tkinter as tk
import customtkinter as ctk
import threading
from datetime import datetime
import cv2
import numpy as np

from core import interaction as adb
from core import recognition as cv


device = adb.device_link()
shot = adb.device_screenshot(device)
shot = cv.pngArray_to_numpyArray(shot)
# print(type(shot))
p0 = cv.picture_read("codes/core/pictures/others/locate_main.png")
# print(type(p0))
place = cv.match_feature(
    p0, shot,
    15, 0.5,
    "BGR", "BGR"
)
if place == None:
    print("没找到")
else:
    print(place["center"])
    
    


# p0 = cv.picture_read("codes/core/pictures/others/locate_main.png")
# shot = cv.picture_read("codes/core/pictures/screenshots/000.jpg")

# # 调试检查
# if p0 is None:
#     print("❌ p0 读取失败，请检查路径：codes/core/pictures/others/locate_main.png")
# if shot is None:
#     print("❌ shot 读取失败，请检查路径：codes/core/pictures/screenshots/000.jpg")
    
    
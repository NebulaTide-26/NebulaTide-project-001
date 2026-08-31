"""
截屏，保存在“_test_调试数据暂存”文件夹内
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
f = open("codes/_test_调试数据暂存/screenshot.png", "wb")  # png 最好，无损
f.write(shot)


# import os
# print(os.getcwd())
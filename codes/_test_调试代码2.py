"""
生成全新的“模版图特征点、描述符”的 .pkl（python 对象序列化）文件
不同图片分属在不同键下，每个图片用一个元组描述
注：只存储描述符 des 和坐标 pts（纯 NumPy 数组）而抛弃 kp，无需序列化 cv2.KeyPoint 对象
"""


from datetime import datetime
import cv2
import numpy as np
import pickle
import pathlib

from core import interaction as adb
from core import recognition as cv



def get_feature(file):
    """返回图像文件 file 的 (kp, des, pts, w, h) 元组"""
    picture = cv2.imread(file, cv2.IMREAD_GRAYSCALE)
    sift = cv2.SIFT_create()
    
    kp, des = sift.detectAndCompute(picture, None)
    h, w = picture.shape[:2]  # 切片，仅保留元组的前两位
    pts = np.float32([k.pt for k in kp])  # 提取关键点坐标数组
    return (des, pts, w, h)



x = {
    "time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "factories":{},
    "fields":{},
    "others":{},
    "warehouse":{}
}

# 遍历 others
for path in pathlib.Path("codes/core/pictures/others").glob("*.png"):
    print(str(path))
    des, pts, w, h = get_feature(str(path))
    x["others"][path.stem] = (des, pts, w, h, 1.0)

# 遍历 warehouse
for path in pathlib.Path("codes/core/pictures/warehouse").glob("*.png"):
    print(str(path))
    des, pts, w, h = get_feature(str(path))
    x["warehouse"][path.stem] = (des, pts, w, h, 1.0)



with open("codes/core/pictures/pictures_all.pkl", "wb") as f:
    pickle.dump(x, f)
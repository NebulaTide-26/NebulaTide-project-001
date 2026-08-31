"""
生成全新的“模版图特征点、描述符”的 .pkl（python 对象序列化）文件
不同图片分属在不同键下，每个图片用一个元组描述
注：由于 cv2.KeyPoint 对象无法序列化，将其手动拆成 7 元元组进行储存
"""


from datetime import datetime
import cv2
import numpy as np
import pickle
import pathlib

from core import interaction as adb
from core import recognition as cv



def get_feature(file):
    """返回图像文件 file 的 (kp, des) 元组"""
    picture = cv2.imread(file, cv2.IMREAD_GRAYSCALE)
    
    sift = cv2.SIFT_create()
    return sift.detectAndCompute(picture, None)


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
    kp, des = get_feature(str(path))
    
    # 手动拆解出每个 cv2.KeyPoint 的 7 个属性，组成元组，重构 kp 列表
    kp_new = []
    for p in kp:
        kp_new.append(
            [
                p.pt,
                p.size,
                p.angle,
                p.response,
                p.octave,
                p.class_id
            ]
        )
    
    x["others"][path.stem] = (kp_new, des)





with open("codes/_test_调试数据暂存/pictures_all.pkl", "wb") as f:
    pickle.dump(x, f)



"""
基于 cv2 库的图像识别函数库
采用 SIFT（尺度不变特征变换）算法，以良好兼容不同设备图像的分辨率差异
"""

import cv2
import numpy as np


def picture_read(file):
    """
    从给定文件夹读取图片文件，返回三通道图片（numpy 数组）（失败返回 None）\n
    注：图片为 [B, G, R] 图
    """
    return cv2.imread(file, flags=cv2.IMREAD_COLOR)



def match_feature(
        p1: np.ndarray, p2: np.ndarray,
        min_match_count: int,
        scale: float,
        p1_kind: str = "BGR", p2_kind: str = "BGR"
    ) -> dict | None:
    """
    采用特征匹配算法（SIFT）进行图片匹配识别\n
    输入两张三通道图片（numpy 数组），返回模板图 p1 在大图 p2 中的坐标等信息（dict）（匹配失败返回 None）\n
    p1：模板图\n
    p2：大图\n
    min_match_count：最少匹配点数阈值，匹配点 < 该值判定为匹配失败（建议为 15）\n
    scale：对大图的缩放系数，越小计算越快但精度越低（建议为 0.5）\n
    p1_kind、p2_kind："BGR"（默认）/"RGB"/"GRAY"，分别对应两张图的解析方式\n
    返回值：dict\n
        "center"：中心点坐标\n
        "bbox"：最小水平包围矩形
        "corners"：真实四边形角坐标
        "scale_used"：计算使用的缩放倍率
    注：映射后的位置会是“任意四边形”！
    """
    # 所有图片转灰度图
    if p1_kind == "RGB":
        p1 = cv2.cvtColor(p1, cv2.COLOR_RGB2GRAY)
    elif p1_kind == "BGR":
        p1 = cv2.cvtColor(p1, cv2.COLOR_BGR2GRAY)
    elif p1_kind != "GRAY":
        raise TypeError(f"不支持的图片格式: {p1_kind}。请传入 'BGR', 'RGB' 或 'GRAY'。")
    if p2_kind == "RGB":
        p2 = cv2.cvtColor(p2, cv2.COLOR_RGB2GRAY)
    elif p2_kind == "BGR":
        p2 = cv2.cvtColor(p2, cv2.COLOR_BGR2GRAY)
    elif p2_kind != "GRAY":
        raise TypeError(f"不支持的图片格式: {p2_kind}。请传入 'BGR', 'RGB' 或 'GRAY'。")
    
    # 大图进行压缩
    p2 = cv2.resize(p2, (0, 0), fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    
    # 提取两张图特征点列表、描述符矩阵
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(p1, None)
    kp2, des2 = sift.detectAndCompute(p2, None)
    
    # 创建匹配器并计算特征点映射列表
    bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)
    matches = bf.knnMatch(des1, des2, k=2)
    good_matches = []
    for m, n in matches:
        if m.distance / n.distance < 0.7:
            good_matches.append(m)
    if len(good_matches) < min_match_count: return None
    
    # 计算坐标映射规则
    src_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    dst_pts = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    rule, _ = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)
    if rule is None:  # 这里写 == 会炸！！！
        return None
    
    # 计算映射后坐标
    h, w = p1.shape[:2]  # 切片，仅保留元组的前两位
    pts = np.float32(
        [
            [0, 0],     # 左上
            [w-1, 0],   # 右上
            [0, h-1],   # 左下
            [w-1, h-1]  # 右下
        ]
    ).reshape(-1, 1, 2)
    pts = cv2.perspectiveTransform(pts, rule)
    
    # 输出
    x1 = pts[0][0][0] / scale
    y1 = pts[0][0][1] / scale
    x2 = pts[1][0][0] / scale
    y2 = pts[1][0][1] / scale
    x3 = pts[2][0][0] / scale
    y3 = pts[2][0][1] / scale
    x4 = pts[3][0][0] / scale
    y4 = pts[3][0][1] / scale
    xc = (x1 + x2 + x3 + x4) / 4
    yc = (y1 + y2 + y3 + y4) / 4
    x_min = min(x1, x2, x3, x4)
    y_min = min(y1, y2, y3, y4)
    x_max = max(x1, x2, x3, x4) 
    y_max = max(y1, y2, y3, y4)
    
    x1 = round(float(x1))
    y1 = round(float(y1))
    x2 = round(float(x2))
    y2 = round(float(y2))
    x3 = round(float(x3))
    y3 = round(float(y3))
    x4 = round(float(x4))
    y4 = round(float(y4))
    xc = round(float(xc))
    yc = round(float(yc))
    x_min = round(float(x_min))
    y_min = round(float(y_min))
    x_max = round(float(x_max))
    y_max = round(float(y_max))
    
    out = {
        "center":(xc, yc),
        "bbox":[(x_min, y_min), (x_max, y_max)],  # 最小水平包围矩形
        "corners":[  # 真实四边形角坐标
            (x1, y1),   # 左上
            (x2, y2),   # 右上
            (x3, y3),   # 左下
            (x4, y4)    # 右下
        ],
        "scale_used":scale  # 计算使用的缩放倍率
    }
    return out



def pngArray_to_numpyArray(png: bytearray) -> np.ndarray:
    """
    将 PNG 字节流转化成 numpy 数组并返回\n
    （主要用于转化 adb.device_screenshot() 的截图）
    注：图片为 [B, G, R] 图
    """
    nparray = np.frombuffer(png, dtype=np.uint8)
    img = cv2.imdecode(nparray, cv2.IMREAD_COLOR)  # 其实直接传 png 也行，既然学了就用用吧
    return img
    
"""
图片匹配识别库
"""

import cv2


"""
笔记：（本库由函数组成）
0. cv2 库结构：
    1. core：核心功能，定义图像、视频的基础数据结构
    2. imgproc：图像处理、像素级匹配等
    3. features2d：2D 特征框架，进行特征匹配
    4. video：视频分析
    5. calib3d：相机标定与3D重建
    6. highgui：高级 GUI
    7. imgcodecs：图像读写
    等等
    
0. 图像匹配算法：
    1. matchTemplate：像素级模板匹配
    2. SIFT：尺度不变特征变换
    
    
    
1. core：核心功能
    1. cv2.rectangle(img, pt1, pt2, color, thickness)：绘制矩形（用于调试）
        img：【NumPy 数组】
            输入/输出图像（会被原地修改）
        pt1：【tuple】(x, y)
            矩形左上角坐标（int）
        pt2：【tuple】(x, y)
            矩形右下角坐标（int）
        color：【tuple】(B, G, R)
            矩形框颜色值（BGR 顺序）
        thickness：【int】
            线条粗细（像素），默认为 1（-1 代表填充矩形）
    
    2. cv2.minMaxLoc(src)：提取矩阵极值及其位置
        src：【NumPy 数组】
            输入矩阵（通常为 matchTemplate 的返回值）
        返回值：【4 元 tuple】（以下按顺序）
            【float】矩阵中的最小值
            【float】矩阵中的最大值（匹配度）
            【tuple】(x, y) 最小值坐标（相对于大图左上角）
            【tuple】(x, y) 最大值坐标（相对于大图左上角）
            注：坐标点取模版图位置左上角
    
    
2. imgcodecs：图像读写
    1. cv2.imread(file, flags)：从文件加载图像
        file：【str】
            .png 文件路径，不能含中文
        flags：【int】（OpenCV 常量）
            加载方式：
                cv2.IMREAD_COLOR：保持彩色
                cv2.IMREAD_GRAYSCALE：直接转灰度
                cv2.IMREAD_UNCHANGED：原图（保留可能的透明度通道）
        返回值：【NumPy 数组】（失败返回 None）
            图像矩阵
                彩色图：矩阵（H, W），底层元素是 [B, G, R]
                灰度图：矩阵（H, W），底层元素是灰度值（0~255）
                原图：矩阵（H, W），底层元素是 [B, G, R, 透明度]
        
    2. cv2.imwrite(filename, img)：保存图像到文件
        filename：【str】
            保存路径（强烈建议不含中文）
        img：【NumPy 数组】
            待保存的图像矩阵
        返回值：【bool】
            True/False，对应成功/不成功
            True：保存成功
    
    3. cv2.imdecode(buf, flags)：从内存缓冲区解码图像
        buf：【NumPy 数组/bytes/bytearray】
            png/jpeg/bmp 等格式的图像
        flags：【int】
            输出的图像格式：
                cv2.IMREAD_COLOR：保持彩色
                cv2.IMREAD_GRAYSCALE：直接转灰度
                cv2.IMREAD_UNCHANGED：原图（保留可能的透明度通道）
        返回值：【NumPy 数组】（失败返回 None）
            图像矩阵
                彩色图：矩阵（H, W），底层元素是 [B, G, R]
                灰度图：矩阵（H, W），底层元素是灰度值（0~255）
                原图：矩阵（H, W），底层元素是 [B, G, R, 透明度]
    
3. imgproc：图像处理：
    1. cv2.matchTemplate(image, templ, method)：像素级模板匹配
        image：【NumPy 数组】
            被搜索的大图（通常为灰度图，尺寸较大）
        templ：【NumPy 数组】
            模板小图（通常为灰度图，尺寸必须 ≤ image）
        method：【int】
            匹配算法：
                cv2.TM_CCOEFF_NORMED：归一化相关系数（最推荐，返回 0~1，1=完美匹配）
                cv2.TM_CCORR_NORMED：归一化互相关（速度略快，精度稍低）
            cv2.TM_SQDIFF：平方差法（值越小越匹配，不推荐用于阈值判断）
        返回值：【NumPy 二维数组】
            结果矩阵，尺寸为（H - h + 1, W - w + 1）
            每个元素为浮点数，代表该位置的匹配度
            
    2. cv2.cvtColor(src, code)：图像矩阵转换
        src：【NumPy 数组】
            输入图像（三通道彩色图 或 灰度图）
        code：【int】（OpenCV 常量）
            转换方式：
                cv2.COLOR_BGR2GRAY：BGR → 灰度图
                cv2.COLOR_RGB2GRAY：RGB → 灰度图
                cv2.COLOR_BGR2RGB：BGR → RGB（cv2 转其他库）
                cv2.COLOR_RGB2BGR：RGB → BGR（其他库转 cv2）
                cv2.COLOR_GRAY2BGR：灰度 → 伪彩色（极少使用）
        返回值：【NumPy 数组】
            转换后的图像矩阵
                灰度图：矩阵（H, W），底层元素是灰度值（0~255）
                彩色图：矩阵（H, W），底层元素是 [R, G, B]
    3. cv2.resize(src, dsize, ...)：图像尺寸缩放
        src：【NumPy 数组】
            图片（建议灰度图，便于进行插值算法）
        dsize：【tuple】
            (width, height)，缩放完后的宽高；也可写 (0, 0)，此时将启用 fx、fy
            注：和 图片数组.shape 得到的顺序相反！！！
        fx、fy：【float】
            缩放倍数（新宽高 = 旧宽高 * 倍数）
        interpolation：
            缩放算法：
                cv2.INTER_AREA：区域插值（适合缩小图片）
                cv2.INTER_LINEAR：双线性插值（默认，适合放大图片）
        返回值：【NumPy 数组】
            缩放后的图像矩阵

4. features2d：2D 特征框架
    1. SIFT（尺度不变特征变换）：
        0. 使用步骤：
            实例化 SIFT 得 sift -> 调用 sift.detectAndCompute 计算两张图的 kp、des ->
            实例化 匹配器 得 bf -> 调用 bf.knnMatch 得 maches（特征点映射列表） ->
            遍历 maches 中所有元组的前两个 DMatch（记为 m、n），挑出 m.distance/n.distance < 0.7 的可靠点 m，组成 good_maches 列表
            若 len(good_maches) ≥ 10（经验值），则匹配成功
        
        1. cv2.SIFT：尺度不变特征变换
            1. 实例化：sift = cv2.SIFT_create()
            2. sift.detectAndCompute(image, mask)：提取图片特征点及其描述符
                image：单通道灰度图（H, W）
                mask：匹配区域，一般写None
                返回值：【tuple】(kp, des)
                    kp：特征点列表（底层元素为 cv2.KeyPoint 对象）
                    des：描述符矩阵（N, 128），底层元素构成数学指纹
        
        2. cv2.BFMatcher：匹配器
            1. 实例化：bf = cv2.BFMatcher(normType, crossCheck=)
                normType：距离计算方式（SIFT 用 cv2.NORM_L2 欧氏距离）
                crossCheck：True/False（默认），对应 是/否仅保留可双向匹配结果
            2. bf.knnMatch(des1, des2, k=)：为每个模板特征点，在目标图中找到 k 个最近邻特征点
                des1、des2：【NumPy 数组】
                    模板、大图的描述符矩阵（N, 128）
                k：【int】
                    常设为 2（第二个仅用来判断第一个好不好）
                返回值：【list】
                    特征点映射列表，元素为元组（列表长度 = 模板特征点数）
                    每个元组含 k 个 DMatch 对象
                    每个 DMatch 包含：
                        queryIdx：模板特征点索引
                        trainIdx：目标图特征点索引
                        distance：距离值
        
        3. cv2.findHomography(src_pts, dst_pts, method, ransacReprojThreshold)：
            根据两张图的一一对应的特征点坐标，得到一个坐标映射规则
            src_pts、dst_pts：【NumPy 数组】（底层元素为 np.float32，形状为(N, 1, 2)）
                一一对应的特征点坐标，通过 特征点映射列表 去 两个kp 里手动提取，如：
                    src_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
            method：
                筛选算法，常用 cv2.RANSAC（“随机抽样一致性”，筛除离谱的点对）
            ransacReprojThreshold：【float】
                筛选限度，超过改制的点将被忽略（如 5.0）
            返回值：【tuple】
                元素0：【NumPy 数组】（(3, 3)，底层元素为 np.float64）
                    坐标映射规则矩阵
                元素1：【numpy.ndarray】(N, 1)
                    掩码，记录 good_matches 里哪些点被采纳（1），哪些被忽略（0）
                
        4. cv2.perspectiveTransform(pts, M)：根据 坐标映射规则矩阵 对点列 pts 进行映射
            pts：【NumPy 数组】（底层元素为 np.float32，形状为(N, 1, 2)）
                模版图输入点列（比如模板图的几个角）
            返回值：【NumPy 数组】（同上）
                对应的在大图中的坐标
                
                
""" 

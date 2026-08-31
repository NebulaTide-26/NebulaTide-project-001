"""
用于创建向量、矩阵等并进行处理、运算的数学库
"""

import numpy as np


"""
笔记：
1. np.ndarray：多维数组
    1. 实例化：arr = np.array(list1, list2, ...)（≥3 维时进行方括号嵌套）
        生成 n 维数组
        dtype：【np.float32 等实例】
            强行指定 arr 的底层元素类型（默认为 np.int64/np.float64/np.bool/np.complex128）
        
    2. 特殊实例化：快速生成特殊数组
        1. np.aeros((m, n))：返回一个 m*n 的全 0 矩阵
        2. np.ones((m, n))：返回一个 m*n 的全 1 矩阵
        3. np.eye(n)：返回一个 n*n 的单位矩阵
        4. np.arange(start, end, step)：返回一个从 start 到 end，步长为 step 的等差数列，左闭右开
        5. np.linspace(start, end, n)：返回一个从 start 到 end，含 n 个元素的等差数列，闭区间！！！

    3. 核心属性：
        arr.shape：数组形状（(r, c)）
        arr.ndim：维度数（2）
        arr.size：底层元素总数
        arr.dtype：底层元素类型
        
    4. 访问：
        （以 arr = np.array([[1, 2, 3], [4, 5, 6]]) 为例）
        arr[0, 1]：第 0 行第 1 列的元素（2）
        arr[1]：第 1 行（[4, 5, 6]）
        arr[:, 2]：取所有行的第 2 列组成列表（[3, 6]）
        
        （以 arr = np.array([1, 2, 3, 4, 5]) 为例）
        arr[[0, 2, 3]]：取特定位置（[1, 3, 4]）
        arr[arr > 3]：按逻辑取值（[4, 5]）

    5. 改变形状：
        1. arr.reshape((a, b, ...))：返回 arr 的 a 行 b 列...形式（底层元素数相等就行）
            注：某一个维度可以写-1，程序会自行反推
        2. arr.T：转置（这个是属性，不是方法！！！）
        3. 维度扩张：
            1. 利用 np.newaxis：arr_1 = arr[np.newaxis, :, :]
                在所需位置填上 np.newaxis 即可（arr_1 比 arr 多一个值为 1 的维）
            2. np.expand_dims(arr, axis=)：
                axis：扩增位置，将新维度放到此处

    6. 数学运算：（记 a = np.array([1, 2, 3]) b = np.array([4, 5, 6])）
        1. 逐个元素运算：a +-*/ b
        2. 矩阵乘法：np.matmul(a, b) 或 a @ b（python 3.5+）
    
    7. 一维数组统计：（以 arr = np.array([1, 2, 3, 4, 5]) 为例）
        np.sum(arr)     15
        np.mean(arr)    3.0
        np.max(arr)     5
        np.std(arr)     标准差



2. np.float32：4 字节浮点数
    1. 实例化：x = np.float32(num)：
        num：一个 python 中的 float 或 int
        注：np.float32 也可用来把 list 变成 np.ndarray 实例，并指定底层元素类型为 np.float32



3. np.frombuffer(buffer, ...)：将指定内存对象解释成 numpy 数组
    buffer：
        实现了“缓冲区协议”的对象（bytes, bytearray 等）
    dtype：
        生成数组中每个元素的数据类型（np.uint8/np.int16/np.float32/np.float64（默认））
    其他参数：count、offset、like
"""

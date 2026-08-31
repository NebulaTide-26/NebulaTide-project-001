"""
用于序列化存储（.pkl文件）任意对象、反序列化读取的库
（相当于 json 的扩展包，但 .pkl 文件无法直接打开查看）
"""

import pickle


"""
笔记：
1. pickle.dump(x, file)：将对象 x 序列化并写入文件对象 file
    （file 必须是二进制写入模式）
2. pickle.load(file)：反序列化读取，返回读取结果对象
    （file 必须是二进制读取模式）
"""

"""
面向对象的文件系统路径相关库
"""

import pathlib


"""
笔记：
1. pickle.Path：Path 对象类
    1. 实例化：x = pickle.Path(file)：（以 x = pickle.Path("aa/bb/name.txt") 为例）
        file：【str】
            文件路径
    2. 特殊实例化：
        1. 自动拼接：x = pickle.Path("aa") / "bb" / "name.txt"
        2. pickle.Path.cwd()：当前“工作目录”的绝对路径
        3. pickle.Path.home()：当前用户的“家目录”（如 C:/Users/LiHua）
    
    2. 常用属性：
        x.name："name.txt"
        x.stem："name"
        x.suffix：".txt"
        x.parent：pickle.Path("aa/bb")
        x.anchor："D:\\"或"/"（盘符）
        
    3. 状态检查：
        x.exists()：路径 x 是否存在
        等等
    
    4. 遍历：
        x.glob(pattern)：遍历当前目录下匹配模式的文件（例：for path in x.glob(pattern):）
            pattern：【str】
                遍历筛选规则，有以下四种符号规则（类似 C 的占位符）：
                    *：匹配除 /和\ 的任意 ≥0 个字符
                    ?：匹配单个字符
                    [abc]：匹配 [] 内字符的任意一个；特殊写法如下：
                        1. 支持部分范围写法：[0-9]/[a-z]/[A-Z]/[a-zA-Z0-9]（任意字母、数字）
                        2. [!...]/[^...]：排除相应字符
                    **：匹配任意个层级的子目录
            
        x.rglob(pattern)：递归遍历所有子目录下匹配模式的文件
        x.iterdir()：遍历当前目录下所有文件、文件夹
    
    5. 目录、文件的创建、修改（暂略）
    6. 路径转换与拼接：
        1. str(x)：返回路径字符串
            （自动识别环境，Windows 用 \\，Linux 用 /）
        2. p / ...：路径拼接，重载了“/”运算符（... 为 pickle.Path 或 str）
    
    7. 快捷读写：
        1. x.read_text(encoding=)：一次性读出整个文本文件
            encoding：【str】
                解码方式，一般写 "utf-8"
            返回值：【str】
        2. x.write_text(data, ...)：将字符串写入文件
            data：【str】
            encoding：【str】
                解码方式，一般写 "utf-8"
        3. p.read_bytes()：一次性读出整个二进制文件
            返回值：【bytes】
        4. p.write_bytes(data)：将二进制数据写入文件
            data：【bytes】
"""

"""
执行自动化事件循环
实时读取 main.py 中的 config 参数
启动 _mainloop 时，先读取预先写好的 pictures_all.pkl 文件
"""

import threading
import time
import pickle
import cv2
from . import interaction as adb    # 安卓手机控制库
from . import recognition as cv     # 图像识别库

class Engine:
    def __init__(self, config: dict, resolution: tuple, callback: function):
        """
        config：参数字典
        callback：定义于上级接口类中的函数（方法），让 Engine 实例用来向主进程通讯
        """
        self.config = config
        self.callback = callback
        self.running = False  # 引擎实时状态，供 _mainloop 方法读取
    
    def start(self):
        """创建并启动子线程"""
        self.thread = threading.Thread(
            target=self._mainloop,
            daemon=False
        )
        self.thread.start()
        self.running = True  # 设置保持进程运行信号
        self.callback("control", 1)

    def _mainloop(self):
        """
        子线程主循环\n
        依赖 self.running 这一标志位控制是否继续循环与中途退出，因而在循环中需频繁检查其值\n
        单次循环中任务大纲（按顺序）：
            1. 定位到“出生岛”
            2. 打开仓库，更新储备情况
            . 装填蒲公英小队
            3. 交付飞鸟订单（最多完成当天的前 20 次）
            4. 启动2级作坊生产
            5. 启动1级作坊生产
            6. 启动“其他”的生产（林木、水田）
            7. 再读取一遍仓库状态（？？？）
            8. 种植作物
            9. 烹饪
            10. 其他任务（收集统计、古镇、桃源等）
        模板图字典结构：
            {
                "time":"Y-m-d H:M:S",   # 该版模板特征生成时间戳
                "factories":{
                    "name_1":(kp, des),
                    ...
                    },
                "fields":{...},
                "others":{...},
                "warehouse":{...},
            }
        """
        # 先读取 pictures_all.pkl，并转换为正常格式（codes/core/pictures/pictures_all.pkl）
        with open("codes/core/pictures/pictures_all.pkl", "wb") as f:
            temp = pickle.load(f)
            for kind, pictures in temp.items():
                if kind == "time": continue
                for subname, strategy in pictures.items():
                    kp, des = strategy
                    # 还原 kp
                    kp = cv2.KeyPoint()
                    
                
        while self.running == True:
            pass
        
        
        # 结束循环，关闭引擎
        
        
        time.sleep(3)  # 仅用作测试
        self.callback("control", 0)  # 添加日志，变更按钮颜色
            
            
        
        
    
    def stop(self):
        """结束子线程"""
        self.running = False  # 设置进程结束信号
        self.callback("control", -1)  # 变更按钮颜色
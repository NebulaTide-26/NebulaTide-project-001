"""
执行自动化事件循环
实时读取 main.py 中的 config 参数
"""

import threading




class Engine:
    def __init__(self, config: dict, callback: function):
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
        self.running = True
        self.callback("control", True)

    def _mainloop(self):
        """子线程主循环"""
        while self.running == True:
            pass
            
            
            
            
            
            
            
            
            
            
        # 子线程终止程序
        
    
    def stop(self):
        """结束子线程"""
        self.running = False
        self.callback("control", False)
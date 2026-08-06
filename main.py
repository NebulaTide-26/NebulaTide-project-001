"""
项目架构：
├── main.py                     # 程序入口，启动GUI
├── codes/
│   ├── core/
│   │   ├── 
│   ├── gui/
│   │   ├── window_main.py      # 主窗口布局
│   │   ├── place_selector.py   # 手机投屏范围框选
│   │   ├── instructions.py     # 程序使用说明书窗口
│   │   └── instructions.txt    # 程序使用说明书窗口文本（自定义编码）
│   ├── config.json             # 全部配置数据
├── requirements.txt            # 依赖包列表
├── README.md                   # 项目说明



├── config.json          # 存储框选坐标、用户设置
├── requirements.txt     # 依赖包列表
├── core/
│   ├── engine.py        # 调度引擎（循环、计时、停止）
│   ├── vision.py        # 视觉类（截图、模板匹配）
│   └── action.py        # 操作类（坐标转换、模拟点击）
├── gui/
│   ├── main_window.py   # 主界面布局
│   └── region_selector.py # 全屏框选遮罩实现
└── assets/
    └── templates/       # 存放各种按钮、作物的截图模板
        ├── ripe_wheat.png
        ├── harvest_btn.png
        └── seed_btn.png

"""

"""
依赖说明：
pyautogui       
opencv-python
pillow
customtkinter：配置GUI交互窗口
pynput（用于监听鼠标画框）
"""



# 点击运行此程序后，即可开启操控面板

"""
功能大纲：
程序从一个主窗口开始
UI：框选手机屏幕范围

"""

"""
可优化空间：
框选屏幕范围的ui效果
sb ctk 库，CTkTextbox 的标签居然不能设字体字号
"""

import tkinter as tk
import customtkinter as ctk
import codes.gui.window_main as w0
import json

def config_load():
    file = open("codes/config.json", "r", encoding="utf-8")
    return json.load(file)

def config_save(config):
    file = open("codes/config.json", "w", encoding="utf-8")
    json.dump(config, file, indent=4)

def main():
    
    config = config_load()
    print(config)
    
    window = w0.MainWindow(config)
    try:
        window.mainloop()
    finally:  # 确保无论如何，更改的配置参数都能被保存
        config = window.config
        config_save(config)
        
        
        
        
    
def tempfunction():
    """测试专用，手动配置初始的config.json文件"""
    config = {"version":[1, 0, 0], 
              "place0":{"x0":0, "y0":0, "x1":0, "y1":0}
              }
    file = open("codes/config.json", "w", encoding="utf-8")
    json.dump(config, file, indent=4)






if __name__ == "__main__":
        main()
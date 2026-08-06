"""
继承 ctk.CTkButton 类，并设定主窗口控件
主窗口关闭时，需要将所有参数同步到 self.config 中
"""

import tkinter as tk
import customtkinter as ctk
from . import place_selector as selector
from . import instructions as inst

def cm_to_px(cm, dpi):
    """
    利用dpi，实现从实际厘米数到像素数的换算
    """
    return round(cm / 2.54 * dpi)

"""
字体："Roboto"
蓝色按钮颜色：#007AFF
蓝色按钮悬停颜色：#0062CA
透明按钮悬停颜色：#DDDDDD
绿色按钮颜色：#06C964
绿色按钮悬停颜色：#06B65C
红色按钮颜色：
红色按钮悬停颜色：
"""

class MainWindow(ctk.CTk):
    def __init__(self, config, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        
        self.config = config
        self.version = config["version"]
        self.place0 = config["place0"]
        self.state_rect = False
        self.font_button_1 = ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=15
        )
        self.font_button_2 = ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=12
        )
        self.font_button_2_hover = ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=12,
            underline=True
        )
        self.font_label_1 =  ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=15
        )
        self.font_label_2 =  ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=15
        )
        
        self.title(f"自动化脚本 v{self.version[0]}.{self.version[1]}.{self.version[2]}")
        DPI = self.winfo_fpixels("1i")
        len0_x = cm_to_px(16.9, DPI)
        len0_y = cm_to_px(10.445, DPI)
        self.geometry(f"{len0_x}x{len0_y}")
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.set_ui()
        
        
        
    def set_ui(self):
        """摆放主窗口的各种控件"""
        self.grid_rowconfigure(0, minsize=20)
        self.grid_columnconfigure(0, minsize=20)
        
        # Label：“科技助力生产，打开桃源新世纪！启动自动化系统三步走：”
# region
        self.label_title = ctk.CTkLabel(
            self,
            text = "科技助力生产，打开桃源新世纪！\n启动自动化系统三步走：",
            justify="left"
        )
        self.label_title.grid(
            row=1, column=1,
            sticky="w"
        )
# endregion

        # Button：“开始前请点击此处详细阅读程序说明”
# region
        self.button_instructions = ctk.CTkButton(
            self,
            text="⭐开始前请点击此处详细阅读程序说明",
            fg_color="transparent",
            hover_color="#DDDDDD",
            font=self.font_button_2,
            text_color="blue"
        )
        self.button_instructions.grid(
            row=2, column=1,
            sticky="w"
        )
        self.button_instructions.bind(
            "<Enter>",
            self.button_instructions_hover,
            "+"
        )
        self.button_instructions.bind(
            "<Leave>",
            self.button_instructions_dehover,
            "+"
        )
        self.button_instructions.bind(
            "<Button-1>",
            self.button_instructions_window,
            "+"
        )
# endregion

        # step1文本、按钮“截取投屏区域”、参数显示
# region
        self.frame_step1 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.label_step1 = ctk.CTkLabel(
            self.frame_step1,
            text="Step 1：确认手机投屏区域位置"
        )
        self.label_step1.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.button_getplace = ctk.CTkButton(
            self.frame_step1,
            width=1, height=30,
            text="点击截取投屏区域",
            fg_color="#007AFF",
            hover_color="#0062CA",
            font=self.font_button_1
        )
        self.button_getplace.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        self.button_getplace.bind("<Button-1>", self.getplace, "+")
        
        self.label_place_str = tk.StringVar(
            value=f"左上角：({self.place0["x0"]},{self.place0["y0"]}) 右下角：({self.place0["x1"]},{self.place0["y1"]})"
        )
        self.label_place = ctk.CTkLabel(
            self.frame_step1,
            textvariable=self.label_place_str
        )
        self.label_place.grid(
            row=0, column=2,
            sticky="w"
        )
        
        self.frame_step1.grid(
            row=3, column=1,
            sticky="w"
        )
# endregion

        # step2文本、按钮“点击查看/更改运行参数”
# region
        self.frame_step2 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.label_step2 = ctk.CTkLabel(
            self.frame_step2,
            text="Step 2：设定运行参数"
        )
        self.label_step2.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.button_settings = ctk.CTkButton(
            self.frame_step2,
            width=1, height=30,
            text="点击查看/更改运行参数",
            fg_color="#007AFF",
            hover_color="#0062CA",
            font=self.font_button_1
        )
        self.button_settings.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        
        self.frame_step2.grid(
            row=4, column=1,
            sticky="w"
        )
# endregion

        # step3文本、按钮“开始/停止运行”
# region
        self.frame_step3 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.label_step3 = ctk.CTkLabel(
            self.frame_step3,
            text="Step 3：开始运行！"
        )
        self.label_step3.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.button_start_state = tk.StringVar(
            value="点击开始运行"
        )
        self.button_start = ctk.CTkButton(
            self.frame_step3,
            width=1, height=30,
            textvariable=self.button_start_state,
            fg_color="#06C964",  # 微信图标同款绿！
            hover_color="#06B65C",
            font=self.font_button_1
        )
        self.button_start.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        
        self.frame_step3.grid(
            row=5, column=1,
            sticky="w"
        )
# endregion

        # 实时运行状态
        
        # 运行日志
        

    
    
    def getplace(self, event):
        """框选手机投屏位置，修改place0"""
        # 创建框选遮罩，不隐藏主窗口
        self.window_mask = selector.NewWindow(self.place0)
        
        # 等遮罩窗口关闭后，尝试读取其属性
        self.wait_window(self.window_mask)
        if self.window_mask.return_x0 != -1:
            self.place0 = {"x0":self.window_mask.return_x0,
                           "y0":self.window_mask.return_y0,
                           "x1":self.window_mask.return_x1,
                           "y1":self.window_mask.return_y1
                           }
        self.label_place_str.set(f"左上角：({self.place0["x0"]},{self.place0["y0"]}) 右下角：({self.place0["x1"]},{self.place0["y1"]})")
        print("当前投屏坐标为：", self.place0)
    
    def close(self):
        self.config["version"] = self.version
        self.config["place0"] = self.place0
        self.destroy()
    
    def log_add(self):
        """在日志区显示指定内容"""
        pass

    def button_instructions_hover(self, event):
        self.button_instructions.configure(font=self.font_button_2_hover)
    
    def button_instructions_dehover(self, event):
        self.button_instructions.configure(font=self.font_button_2)
    
    def button_instructions_window(self, event):
        self.window_instructions = inst.NewWindow(self)
    
"""
------------------------------------------------------------------
| 科技助理生产三步走：
| ⭐️开始前请点击此处详细阅读程序说明
|
| step1：选取区域 [按钮“截取投屏区域”]  当前识别范围：左上坐标：(x,y)；右上坐标：(x,y)
| 
| step2：设定运行参数：[按钮“点击进行参数设定”]
| 
| step3：开始运行！[按钮“开始运行”]
|           实时状态检测：（这下面到时候会显示当前的运行状态，比如各种作物、产物的实时储量等等）
|
| ----------------------------------------------
| 运行日志：
|
|
------------------------------------------------------------------------------
"""

import tkinter as tk
import customtkinter as ctk
import place_selector as selector

def cm_to_px(cm, dpi):
    """
    利用dpi，实现从实际厘米数到像素数的换算
    """
    return round(cm / 2.54 * dpi)

class MainWindow(ctk.CTk):
    def __init__(self, config, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        self.config = config
        self.version = config["version"]
        self.place0 = config["place0"]
        self.state_rect = False

        self.title(f"自动化脚本 v{self.version[0]}.{self.version[1]}.{self.version[2]}")
        DPI = self.winfo_fpixels("1i")
        len0_x = cm_to_px(16.9, DPI)
        len0_y = cm_to_px(10.445, DPI)
        self.geometry(f"{len0_x}x{len0_y}")
        
        self.set_ui()       
        
        
        
    def set_ui(self):
        """摆放主窗口的各种控件"""
        button1 = ctk.CTkButton(self, text="截取投屏区域")
        button1.grid(row=1, column=4)
        button1.bind("<Button-1>", self.getplace, "+")

    def getplace(self, event):
        """框选手机投屏位置，修改place0"""
        # 创建框选遮罩，不隐藏主窗口
        window1 = selector.NewWindow()
        







    

def window1_close(event):
    event.widget.destroy()

def window1_press(event):
    # 若已有，销毁矩形
    if STATE["window1_rectangle"]:
        STATE["window1_rectangle"].destroy()
    
    rect = event.widget.create_rectangle(
        event.x, event.y, event.x, event.y,
        outline="green"
    )

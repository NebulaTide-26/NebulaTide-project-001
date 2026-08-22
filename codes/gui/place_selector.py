"""
继承 ctk.CTkToplevel 类，
仅在点击"截取投屏区域"时被调用
"""

import tkinter as tk
import customtkinter as ctk

class NewWindow(ctk.CTkToplevel):
    # self 代表 新建窗口
    def __init__(self, master, p0, *args, fg_color = "black", **kwargs):
        super().__init__(master, *args, fg_color=fg_color, **kwargs)
        
        # 属性
        self.have_rectangle = False
        self.have_TFwindow = False
        self.return_x0 = p0["x0"]
        self.return_y0 = p0["y0"]
        self.return_x1 = p0["x1"]
        self.return_y1 = p0["y1"]
        
        # 窗口动作
        self.attributes('-topmost', True)
        self.attributes('-alpha', 0.535)  # 刚好和wx截屏的遮罩率相同！
        self.overrideredirect(True)  # 移除标题栏和边框
        self.state("zoomed")
        self.grab_set()
        self.after(10, lambda: self.focus_set())
        self.set_ui()
        
        # 设定ESC退出
        self.bind("<Escape>", self.close, "+")
        
    
    def set_ui(self):
        """配置截取投屏区域窗口的各种控件"""
        # 创建画布
        self.Canvas = tk.Canvas(self, bg="#000000")
        self.Canvas.bind("<ButtonPress-1>", self.press, "+")
        self.Canvas.bind("<B1-Motion>", self.move, "+")
        self.Canvas.bind("<ButtonRelease-1>", self.release, "+")
        self.Canvas.pack(fill="both", expand=True)
        
        # 创建初始区域
        if self.return_x0 + self.return_y0 + \
            self.return_x1 + self.return_y1 != 0:
            self.id_rectangle = self.Canvas.create_rectangle(
                self.return_x0, self.return_y0, self.return_x1, self.return_y1,
                outline="#00C374",
                width=3,
            )
            self.have_rectangle = True
            self.id_text_place = self.Canvas.create_text(
                self.return_x0, self.return_y0,
                fill = "white",
                font = ("Roboto", 11),
                text=f"{self.return_x1 - self.return_x0} x {self.return_y1 - self.return_y0}",
                anchor="nw"
            )
            self.T_F = ctk.CTkSegmentedButton(
                self,
                command=self.finish,
                values=["重选", "确认"],
                width=200,
                height=30,
                text_color="white",
                fg_color="#FF0000",
                unselected_color="#FF0000",
                unselected_hover_color="black",
                font=ctk.CTkFont(
                    family="Roboto",
                    weight="bold",
                    size=17
                )
            )
            self.have_TFwindow = True
            self.id_TFwindow = self.Canvas.create_window(
                (self.return_x0 + self.return_x1) / 2,
                (self.return_y0 + self.return_y1) / 2,
                anchor="center",
                window=self.T_F
            )
        
    def close(self, event):
        self.destroy()
    
    def press(self, event):
        """
        按下左键，删除现有矩形，记录初始坐标
        """
        if self.have_rectangle:  # 移除现有矩形+文本
            self.Canvas.delete(self.id_rectangle)
            self.Canvas.delete(self.id_text_place)
            self.Canvas.delete(self.id_TFwindow)
        self.x0 = event.x
        self.y0 = event.y
        self.have_rectangle = False
        
    def move(self, event):
        if event.x >= self.x0:
            if event.y >= self.y0:
                temp = (self.x0, self.y0, event.x, event.y)
            else:
                temp = (self.x0, event.y, event.x, self.y0)
        else:
            if event.y >= self.y0:
                temp = (event.x, self.y0, self.x0, event.y)
            else:
                temp = (event.x, event.y, self.x0, self.y0)
        
        if self.have_rectangle == False:
            self.id_rectangle = self.Canvas.create_rectangle(
                temp[0], temp[1], temp[2], temp[3],
                outline="#00C374",
                width=3,
            )
            self.have_rectangle = True
            self.id_text_place = self.Canvas.create_text(
                temp[0], temp[1],
                fill = "white",
                font = ("Roboto", 11),
                text=f"{temp[2] - temp[0]} x {temp[3] - temp[1]}",
                anchor="nw"
            )
        else:
            self.Canvas.coords(self.id_rectangle, temp)
            self.Canvas.itemconfig(self.id_text_place, text=f"{temp[2] - temp[0]} x {temp[3] - temp[1]}")
            self.Canvas.coords(self.id_text_place, temp[0], temp[1])
            
    def release(self, event):
        if self.have_TFwindow == False:
            self.T_F = ctk.CTkSegmentedButton(
                self,
                command=self.finish,
                values=["重选", "确认"],
                width=200,
                height=30,
                text_color="white",
                fg_color="#FF0000",
                unselected_color="#FF0000",
                unselected_hover_color="black",
                font=ctk.CTkFont(
                    family="Roboto",
                    weight="bold",
                    size=17
                )
            )
            self.have_TFwindow = True
        temp = self.Canvas.coords(self.id_rectangle)
        if temp:  # 排除 press 后直接 release 的情况
            self.id_TFwindow = self.Canvas.create_window(
                (temp[0] + temp[2]) / 2,
                (temp[1] + temp[3]) / 2,
                anchor="center",
                window=self.T_F
            )
    
    def finish(self, value):
        """删除绿色框 or 结束框选模式"""
        self.Canvas.delete(self.id_TFwindow)
        self.T_F.set(None)
        if value == "重选":
            self.Canvas.delete(self.id_rectangle)
            self.Canvas.delete(self.id_text_place)
        else:
            temp = self.Canvas.coords(self.id_rectangle)
            self.destroy()
            self.return_x0 = int(temp[0])
            self.return_y0 = int(temp[1])
            self.return_x1 = int(temp[2])
            self.return_y1 = int(temp[3])

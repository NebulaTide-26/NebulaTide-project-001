import tkinter as tk
import customtkinter as ctk

class NewWindow(ctk.CTkToplevel):
    def __init__(self, *args, fg_color = "black", **kwargs):
        super().__init__(*args, fg_color=fg_color, **kwargs)
        
        
        window1 = ctk.CTkToplevel(event.widget, fg_color="black")
        self.attributes('-topmost', True)
        self.attributes('-alpha', 0.535)  # 刚好和wx截屏的遮罩率相同！
        self.overrideredirect(True)  # 移除标题栏和边框
        self.state("zoomed")
        self.after(10, lambda: window1.focus_set())
        
        # 设定ESC退出
        self.bind("<Escape>", self.close, "+")
        
        # 创建画布
        canvas = tk.Canvas(self, bg="#000000")
        canvas.bind("<ButtonPress-1>", self.press, "+")
        canvas.bind("<B1-Motion>", self.move, "+")
        canvas.bind("<ButtonRelease-1>", self.release, "+")
        canvas.pack(fill="both", expand=True)
    
    def close(self):
        pass
    
    def press(self):
        pass
    
    def move(self):
        pass
    
    def release(self):
        pass
    
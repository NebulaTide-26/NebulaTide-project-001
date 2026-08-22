"""
继承 ctk.CTkToplevel 类，
仅在点击"开始前请点击此处详细阅读程序说明"时被调用
"""

import tkinter as tk
import customtkinter as ctk

file = open("codes/gui/instructions.txt", "r", encoding="utf-8")

class NewWindow(ctk.CTkToplevel):
    # self 代表 新建窗口
    def __init__(self, *args, fg_color = "#EFE9D3", **kwargs):
        super().__init__(*args, fg_color = fg_color, **kwargs)
        
        # 属性
        self.Font_Button_1 = ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=15
        )
        
        # 窗口动作
        self.title("程序说明书")
        self.state("zoomed")
        self.after(10, lambda: self.focus_set())
        self.set_ui()
        self.Textbox_instructions.configure(state="disabled")  # 禁止用户修改文本内容
        
        # 设定ESC退出
        self.bind("<Escape>", self.close, "+")
        
    def set_ui(self):
        """配置程序说明窗口的各种控件"""
        # 布局
        self.grid_rowconfigure(0, minsize=20)
        self.grid_columnconfigure(0, minsize=20)
        self.grid_columnconfigure(2, minsize=20)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # CTkTextbox：instructions
        self.Textbox_instructions = ctk.CTkTextbox(
            self
        )
        self.file_insert(self.Textbox_instructions, file)
        self.Textbox_instructions.grid(
            row=1, column=1,
            sticky="nsew"
        )
        
        # Button：“确认”
        self.Button_yes = ctk.CTkButton(
            self,
            text="确认",
            font=self.Font_Button_1,
            fg_color="#007AFF",
            hover_color="#0062CA",
            height=35
        )
        self.Button_yes.bind(
            "<ButtonRelease-1>",
            self.close,
            "+"
        )
        self.Button_yes.grid(
            row=2, column=1,
            sticky="s",
            pady = 30
        )
    
    def close(self, event):
        self.destroy()
    
    @staticmethod
    def file_insert(object, file):
        """
        由 file 解析文本及对应格式，
        并显示到 ctk.CTkTextbox 实例 bject 中
        file 遵循以下格式：
        1. 前 n 行：定义 n 种 tags
            标签名:background,font,foreground,justify,
            lmargin1,lmargin2,offset,overstrike,underline,wrap
            （不设定的参数用 - 占位）
        2. 分隔符：---$$$---$$$---
        3. 其余：每行开头先以 [tags_name] 注明该行的格式
            之后再写实际文本
        4. 第一个标签类型必须叫"default"，是默认样式
            如果某行未定义样式标签，就用它
        """
        file.seek(0, 0)
        filetext = file.readlines()
        setting = ["background", "foreground", "justify", "lmargin1",
                "lmargin2", "offset", "overstrike", "underline", "wrap"]
    
        # 找到分隔符位置
        wall = filetext.index("___$$$___$$$___\n")

        # 解析定义区
        for x in filetext[:wall]:  # 遍历分隔线前每一行
            kwargs = {}
            name, _, y = x.partition(":")
            y = [t.strip() for t in y.split("|")]
            count = 0
            for item, num in zip(setting, y):
                if num != "-":
                    num = NewWindow.file_insert_typeTranslate(item, num)
                    kwargs[item] = num
            object.tag_config(
                name,
                **kwargs
            )

        # 解析文本区
        for x in filetext[wall + 1:]:  # 遍历分隔线后每一行
            if x[0] != "[":
                name = "default"
                text = x
            else:
                name, _, text = x.partition(" ")
                name = name.strip("[]")  # 此时 name 是标签名
            object.insert(tk.END, text, name)
    
    @staticmethod
    def file_insert_typeTranslate(item, args):
        """
        根据参数 args 的关键词 item，将其转化成对应数据类型
        仅限 file_insert函数 中使用
        """
        if item in ["justify", "wrap"]:  # str
            return args
        elif item in ["lmargin1", "lmargin2", "offset"]:  # int
            return int(args)
        elif item in ["overstrike", "underline"]:  # bool
            if args == "True": return True
            else: return False
        elif item in ["background", "foreground"]:  # str/tuple
            if args[0] == "(":  # 是tuple
                args = args.strip("()")
                x = [t.strip() for t in args.split(",")]
                return (x[0], x[1])
            else:  # 是str
                return args


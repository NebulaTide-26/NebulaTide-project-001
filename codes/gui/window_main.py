"""
继承 ctk.CTkButton 类，并设定主窗口控件
主窗口关闭时，需要将所有参数同步到 self.config 中
"""

import tkinter as tk
import customtkinter as ctk
from datetime import datetime

# from . import place_selector as selector
from . import instructions as inst
from . import parameter_settings as pst
from ..core import engine as eng
from ..core import interaction as adb
from ..core import recognition as cv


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
绿色按钮颜色：#06C964（微信同款配色）
绿色按钮悬停颜色：#06B65C
红色按钮颜色：
红色按钮悬停颜色：

浅蓝标签颜色：#EDF3FE（deepseek同款配色）
浅蓝标签边框颜色：#3964FE（deepseek同款配色）
《
新窗口游戏同款底色：#EFE9D3

日志图标：🚀 ⚙️
"""


LABEL_live_status_text = "等待开始运行"  # Label实时运行状态 的核心文本


class MainWindow(ctk.CTk):
    def __init__(self, config, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        
        # 属性
        self.config = config
        self.version = config["version"]    # list
        self.state_rect = False
        self.font_Button_1 = ctk.CTkFont(  # 程序说明按钮
            family="Roboto",
            weight="bold",
            size=15
        )
        self.font_Button_2 = ctk.CTkFont(  # 普通按钮
            family="Roboto",
            weight="bold",
            size=12
        )
        self.font_Button_2_hover = ctk.CTkFont(
            family="Roboto",
            weight="bold",
            size=12,
            underline=True
        )
        self.font_Label_1 = ctk.CTkFont(  # 实时状态标签
            family="Roboto",
            weight="bold",
            size=15,
        )
        self.state_dict = {  # 状态中枢
            "engine":False,
            "settings":False,
            "device":False
        }
        
        # 窗口动作
        self.title(f"自动化脚本 v{self.version[0]}.{self.version[1]}.{self.version[2]}")
        DPI = self.winfo_fpixels("1i")
        len0_x = cm_to_px(16.9, DPI)
        len0_y = cm_to_px(10.445, DPI)
        self.geometry(f"{len0_x}x{len0_y}")
        self.protocol("WM_DELETE_WINDOW", self.close)  # 将点击X关闭也引导至 close 函数
        self.set_ui()
        
        
        
    def set_ui(self):
        """摆放主窗口的各种控件"""
        # 布局
        self.grid_rowconfigure(0, minsize=20)
        self.grid_rowconfigure(7, minsize=10)
        self.grid_rowconfigure(8, weight=1)
        self.grid_rowconfigure(9, minsize=20)
        self.grid_columnconfigure(0, minsize=20)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, minsize=20)
        
        # Label：“科技助力生产，打开桃源新世纪！启动自动化系统三步走：”
# region
        self.Label_title = ctk.CTkLabel(
            self,
            text = "科技助力生产，打开桃源新世纪！\n启动自动化系统三步走：",
            justify="left"
        )
        self.Label_title.grid(
            row=1, column=1,
            sticky="w"
        )
# endregion

        # Button：“开始前请点击此处详细阅读程序说明”
# region
        self.Button_instructions = ctk.CTkButton(
            self,
            text="⭐开始前请点击此处详细阅读程序说明",
            fg_color="transparent",
            hover_color="#DDDDDD",
            font=self.font_Button_2,
            text_color="blue",
            command=self.Button_instructions_window
        )
        self.Button_instructions_state = False  # 未创建窗口
        self.Button_instructions.grid(
            row=2, column=1,
            sticky="w"
        )
        self.Button_instructions.bind(
            "<Enter>",
            self.Button_instructions_hover,
            "+"
        )
        self.Button_instructions.bind(
            "<Leave>",
            self.Button_instructions_dehover,
            "+"
        )
# endregion

        # step1文本、按钮“点击重新检测连接状态”、参数显示
# region
        
        
        self.Frame_step1 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.Frame_step1_Label_1 = ctk.CTkLabel(
            self.Frame_step1,
            text="Step 1：确认手机连接状态"
        )
        self.Frame_step1_Label_1.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.Frame_step1_Button_getDevice = ctk.CTkButton(
            self.Frame_step1,
            width=1, height=30,
            text="点击重新检测连接状态",
            fg_color="#007AFF",
            hover_color="#0062CA",
            font=self.font_Button_1,
            command=self.Frame_step1_Button_getDevice_check
        )
        self.Frame_step1_Button_getDevice.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        
        self.Frame_step1_Label_device_StringVar = tk.StringVar(
            value="未连接到设备!!!"
        )
        self.device = None
        self.Frame_step1_Label_device = ctk.CTkLabel(
            self.Frame_step1,
            textvariable=self.Frame_step1_Label_device_StringVar,
            justify="left"
        )
        self.Frame_step1_Label_device.grid(
            row=0, column=2,
            sticky="w"
        )
        
        self.Frame_step1.grid(
            row=3, column=1,
            sticky="w"
        )
# endregion

        # step2文本、按钮“点击查看/更改运行参数”
# region
        self.Frame_step2 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.Frame_step2_Label = ctk.CTkLabel(
            self.Frame_step2,
            text="Step 2：设定运行参数"
        )
        self.Frame_step2_Label.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.Frame_step2_Button_settings = ctk.CTkButton(
            self.Frame_step2,
            width=1, height=30,
            text="点击查看/更改运行参数",
            fg_color="#007AFF",
            hover_color="#0062CA",
            font=self.font_Button_1,
            command=self.Frame_step2_Button_settings_window
        )
        self.Frame_step2_Button_settings.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        self.Frame_step2.grid(
            row=4, column=1,
            sticky="w"
        )
        
# endregion

        # step3文本、按钮“开始/停止运行”
# region
        self.Frame_step3 = ctk.CTkFrame(
            self,
            fg_color="transparent",
            width=1
        )
        
        self.Frame_step3_Label = ctk.CTkLabel(
            self.Frame_step3,
            text="Step 3：开始运行！"
        )
        self.Frame_step3_Label.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.Frame_step3_Button_start_text = tk.StringVar(
            value="点击开始运行"
        )
        self.Frame_step3_Button_start = ctk.CTkButton(
            self.Frame_step3,
            width=1, height=30,
            textvariable=self.Frame_step3_Button_start_text,
            fg_color="#06C964",  # 微信图标同款绿！
            hover_color="#06B65C",
            font=self.font_Button_1,
            command=self.Frame_step3_Button_start_control  # 会自动根据当前按钮状态判断该开始还是结束
        )
        self.Frame_step3_Button_start.grid(
            row=0, column=1,
            sticky="w",
            padx=10
        )
        
        self.Frame_step3.grid(
            row=5, column=1,
            sticky="w"
        )
# endregion

        # 实时运行状态
# region
        self.Frame_live_status = ctk.CTkFrame(
            self,
            fg_color="#EDF3FE",
            border_color="#3964FE",
            border_width=1.5,
            height=30
        )
        self.Frame_live_status.columnconfigure(1, weight=1)
        
        self.Frame_live_status_Label_1 = ctk.CTkLabel(
            self.Frame_live_status,
            text="实时运行状态：",
            fg_color="transparent",
            text_color="black",
            font=self.font_Label_1
        )
        self.Frame_live_status_Label_1.grid(
            row=0, column=0,
            sticky="w",
            padx=2, pady=5
        )
        
        self.Frame_live_status_Label_2_text = tk.StringVar(
            value=f"{LABEL_live_status_text}"
        )
        self.Frame_live_status_Label_2_text_change = False  # 默认关闭动画
        self.dot_count = 0  # .的数量，用于完成 Label实时运行状态 的动画
        self.Frame_live_status_Label_2 = ctk.CTkLabel(
            self.Frame_live_status,
            width=300, height=1,
            textvariable=self.Frame_live_status_Label_2_text,
            fg_color="transparent",
            text_color="blue",
            font=self.font_Label_1,
            anchor="w"
        )
        self.Frame_live_status_Label_2.grid(
            row=0, column=1,
            sticky="w",
            pady=5
        )

        self.Frame_live_status.grid(
            row=6, column=1,
            sticky="we"
        )
        
        self.Frame_live_status_Label_text_change_set(-1, False)
        self.Frame_live_status_Label_text_change_f()  # 启动动画检测循环
# endregion

        # 运行日志
# region
        self.Frame_log = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=0
        )
        self.Frame_log.rowconfigure(1, weight=1)
        self.Frame_log.columnconfigure(0, weight=1)
        self.Frame_log.columnconfigure(1, minsize=1)  # 修正掉 Textbox 右侧超出 Frame 的白边儿
        
        self.Frame_log_Label_title = ctk.CTkLabel(
            self.Frame_log,
            text="运行日志：",
            width=1, height=1,
            fg_color="#EFE9D3"
        )
        self.Frame_log_Label_title.grid(
            row=0, column=0,
            sticky="w"
        )
        
        self.Frame_log_Textbox = ctk.CTkTextbox(
            self.Frame_log,
            state="disabled",
            fg_color="transparent"
        )
        self.Frame_log_Textbox.grid(
            row=1, column=0,
            sticky="nsew"
        )
        self.Frame_log_Textbox.tag_config("red", foreground="red")
        self.Frame_log_Textbox.tag_config("green", foreground="green")
        self.Frame_log_Textbox.tag_config("blue", foreground="blue")
        
        self.Frame_log_add("🚀 程序启动")
        
        self.Frame_log.grid(
            row=8, column=1,
            sticky="nsew"
        )
        
# endregion
    
    
    
    # 窗口核心方法
    def close(self):
        self.destroy()
    
    
    
    # “开始前请点击此处详细阅读程序说明”
    def Button_instructions_hover(self, event):
        self.Button_instructions.configure(font=self.font_Button_2_hover)
    
    def Button_instructions_dehover(self, event):
        self.Button_instructions.configure(font=self.font_Button_2)
    
    def Button_instructions_window(self):
        """
        创建说明书窗口，
        同时对“窗口关闭前再次试图打开”作出处理
        """
        if self.Button_instructions_state == False:
            self.window_instructions = inst.NewWindow(self)
            self.Button_instructions_state = True
            self.after(10, lambda: self.window_instructions.lift())
            
            self.wait_window(self.window_instructions)
            self.Button_instructions_state = False
        else:
            self.window_instructions.deiconify()  # 逆最小化
            self.window_instructions.lift()  # 一次性置顶


    # step1
    def Frame_step1_Button_getDevice_check(self):
        """重新尝试连接手机"""
        self.device = adb.device_link()
        if self.device == None:
            self.Frame_step1_Label_device_StringVar.set("未连接到设备")
            self.Frame_log_add("❌ 未检测到手机设备，连接失败。请检查 USB 连接是否允许“传输文件”、“调试设备”", "red")
            self.state_dict["device"] = False
        else:
            self.resolution = adb.device_get_resolution(self.device)
            self.Frame_step1_Label_device_StringVar.set(
                f"已连接设备：\n{self.device.serial} ({self.resolution[0]}x{self.resolution[1]})"
            )
            self.Frame_log_add(f"✅ 设备连接成功：{self.device.serial} ({self.resolution[0]}x{self.resolution[1]})", "green")
            self.state_dict["device"] = True
            
        # # 创建框选遮罩，不隐藏主窗口
        # self.window_mask = selector.NewWindow(self, self.config["place0"])
        
        # # 等遮罩窗口关闭后，尝试读取其属性
        # self.wait_window(self.window_mask)
        # if self.window_mask.return_x0 != -1:
        #     self.config["place0"] = {
        #         "x0":self.window_mask.return_x0,
        #         "y0":self.window_mask.return_y0,
        #         "x1":self.window_mask.return_x1,
        #         "y1":self.window_mask.return_y1
        #     }
        # self.Frame_step1_Label_device_StringVar.set(f"左上角：({self.config["place0"]["x0"]},{self.config["place0"]["y0"]}) 右下角：({self.config["place0"]["x1"]},{self.config["place0"]["y1"]})")
        # self.Frame_log_add(f"⚙️ 投屏位置框选成功，当前投屏坐标为：({self.config["place0"]["x0"]},{self.config["place0"]["y0"]}) - ({self.config["place0"]["x1"]},{self.config["place0"]["y1"]})")


    # step2
    def Frame_step2_Button_settings_window(self):
        """
        创建程序参数窗口，
        同时对“窗口关闭前再次试图打开”作出处理
        """
        if self.state_dict["settings"] == False:
            if self.state_dict["engine"] == True:
                self.Frame_log_add("❌️ 程序参数配置失败：请先停止自动化引擎运行", "red")
                return
            self.window_settings = pst.NewWindow(self, self.config["game"])
            self.state_dict["settings"] = True
            self.after(10, lambda: self.window_settings.lift())
            
            # 等参数配置窗口关闭
            self.wait_window(self.window_settings)
            self.Frame_log_add(f"⚙️ 程序参数配置已保存")
            self.state_dict["settings"] = False
        else:
            self.window_settings.deiconify()  # 逆最小化
            self.window_settings.lift()  # 一次性置顶
            

    # step3
    def Frame_step3_Button_start_control(self):
        """相应 step3 按钮，控制引擎启停"""
        if self.state_dict["engine"] == False:
            if self.state_dict["settings"] == True:
                self.Frame_log_add("❌️ 自动化引擎启动失败：请先关闭运行参数配置窗口", "red")
                return
            elif self.state_dict["device"] == False:
                self.Frame_log_add("❌️ 自动化引擎启动失败：未连接到手机设备，请再次检查 Step 1", "red")
                return
            elif self.Frame_step3_Button_start.cget("fg_color") == "black":
                return
            self.state_dict["engine"] = True
            # 启动引擎！
            self.engine = eng.Engine(
                self.engine_callback_transfer,
                self.config,
                self.device,
                self.resolution
            )
            self.engine.start()
        else:
            if self.Frame_step3_Button_start.cget("fg_color") == "black":
                return
            self.engine.stop()
            
    def Frame_step3_Button_start_turn_green(self):
        self.Frame_step3_Button_start.configure(
            fg_color="#06C964",
            hover_color="#06B65C"
        )
        self.Frame_step3_Button_start_text.set("点击开始运行")
        
    def Frame_step3_Button_start_turn_red(self):
        self.Frame_step3_Button_start.configure(
            fg_color="red",
            hover_color="#AD0000"
        )
        self.Frame_step3_Button_start_text.set("点击停止运行")
    
    def Frame_step3_Button_start_turn_grey(self):
        self.Frame_step3_Button_start.configure(
            fg_color="black",
            hover_color="black"
        )
        self.Frame_step3_Button_start_text.set("正在处理中...")
    
    
    # step3-引擎
    def engine_callback_transfer(self, message_type: str, *args):
        """
        供子线程调用的通讯函数（在子线程运行）\n
        message_type：字符串，代表通讯类型\n
            1. "control"：
                根据引擎状况转换来控制按钮样式
                对应args：【int】
                    -1/0/1，代表调整为处理中/未启动/已启动
            2. "log"：
                向控制窗口传递信息，打印在实时日志区
                对应args：【str】
                    信息字符串
            3. "live_status"：
                更改“实时运行状态”
                对应args：【tuple】
                    (状态文本, 是否开启 . 动画)
                    （文本填 -1 时仅更改动画状态；动画填 bool）

        args：参数，与 type 对应进行解释
        """
        # 通过 after 方法，把来自子线程的任务插入主线程的任务链中
        self.after(0, self.engine_callback, message_type, *args)
    
    def engine_callback(self, message_type: str, *args):
        """实际处理来自子线程的请求（在主线程运行）"""
        if message_type == "control":
            args = args[0]
            if args == 1:
                self.Frame_step3_Button_start_turn_red()
                self.Frame_log_add("🚀 自动化引擎启动")
                self.Frame_live_status_Label_text_change_set("自动化引擎运行中", True)
            elif args == 0:
                self.Frame_step3_Button_start_turn_green()
                self.Frame_log_add("🚀 自动化引擎终止")
                self.Frame_live_status_Label_text_change_set("自动化引擎停止运行", False)
                self.state_dict["engine"] = False  # 待引擎全部结算完毕后，再更改状态
            elif args == -1:
                self.Frame_step3_Button_start_turn_grey()
        
        elif message_type == "log":
            self.Frame_log_add(*args)

        elif message_type == "live_status":
            self.Frame_live_status_Label_text_change_set(args[0], args[1])
    
    # 实时运行状态
    def Frame_live_status_Label_text_change_f(self):
        """
        动画检测循环函数，在控件创建后调用一次，一直运行
        """
        dots = "." * self.dot_count
        text = self.Frame_live_status_Label_2_text.get().strip(".")
        if self.Frame_live_status_Label_text_change == True:
            self.Frame_live_status_Label_2_text.set(f"{text}{dots}")
            self.dot_count = self.dot_count % 6 + 1
        else:  # 移除.
            self.dot_count = 0
            self.Frame_live_status_Label_2_text.set(f"{text}")
        self.after(500, self.Frame_live_status_Label_text_change_f)      
    
    def Frame_live_status_Label_text_change_set(self, text, changing):
        """
        修改动画相关属性值，供 self.Frame_live_status_Label_text_change_f 检测\n
        text：文本内容（text=-1 时仅更新动画状态）\n
        changing：是否开启 . 动画\n
        """
        dots = "." * self.dot_count
        self.Frame_live_status_Label_text_change = changing
        if changing == False:
            dots = ""  # 立即清空.
        if text != -1:
            self.Frame_live_status_Label_2_text.set(f"{text}{dots}")
            
    
        
    # 运行日志
    def Frame_log_add(self, str_event: str, tag: str = None):
        """
        在日志区添加事件（会自动读取并添加时间戳）
        参数：
            str_event：日志字符串
            tag：颜色标签（目前有："red"/"green"/"blue"）
        """
        t = datetime.now()
        str_t = t.strftime("[%Y-%m-%d %H:%M:%S.%f] ")
        self.Frame_log_Textbox.configure(state="normal")
        self.Frame_log_Textbox.insert(tk.END, str_t)
        self.Frame_log_Textbox.insert(tk.END, f"{str_event}\n", tag)
        self.Frame_log_Textbox.see("end")
        self.Frame_log_Textbox.configure(state="disabled")


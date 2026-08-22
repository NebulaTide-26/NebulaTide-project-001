"""
继承 ctk.CTkToplevel 类，
仅在点击"点击查看/更改运行参数"时被调用
"""

"""
模块结构说明：
CTkToplevel（新窗口）
    └── CTkTabview（标签页容器）
            ├── 标签页1（作物）
            │       └── CTkScrollableFrame（滚动区域）
            │               └── 各种输入框、开关...
            ├── 标签页2（一级产物）
            │       └── CTkScrollableFrame（滚动区域）
            │               └── 各种输入框、开关...
            └── ...
"""

import tkinter as tk
import customtkinter as ctk

# 颜色常量
COLOR_Tabview_Frame = "#EFEFEF"  # 参数模块底色


# 布局常量
GRID_column = 7  # 每行的物品个数

GRID_lineSpacing_edge = 20
GRID_lineSpacing_big = 10
GRID_lineSpacing_small = 5


# 文字-汉字替换常量
NUM_dict = {  # 数字转汉字
    "1":"一级", "2":"二级", "3":"三级", "4":"四级", "5":"五级", "6":"六级",
    "7":"七级", "8":"八级", "9":"九级", "10":"十级", "season":"节气"
}

TABVIEW_names = {
    1:"作物", 2:"一级产物", 3:"二级产物", 4:"烹饪", 5:"花卉（收集）", 0:"其他"
}


# 各标签页的规则文本
TABVIEW_rules = {
    1:"""说明：
        1. 内容：
                本栏包括 普通作物、水田作物、季节性作物。
        2. 数据规则：（后序标签页同理）
                1. 目标储量下限：
                        必须设定项，1~100 的整数（建议 ≤30），用于保留物品的最低库存。
                2. 目标储量上限：
                        可选设定项，1~100 的整数，库存超过当前值将直接出售换取铜钱以避免爆仓；
                        可输入“-”（去掉引号）以禁用当前物品的上限，该禁用与上限开关独立叠加生效。
                3. 上限开关：
                        批量设定是否启用物品上限（默认开启）。
                        （所有上限数据不会因禁用而丢失，仅暂时失效，后续可重新启用）
                4. 特别提示：
                        1. 储量上限必须 ≥ 下限。
                        2. 若不填写数据，将显示默认值/上次保存的自定义值。
                        3. 如发生爆仓，程序将自动停止执行！！！
        3. 界面操作按钮：（后序标签页同理）
                1. “保存”（或点 X 关闭窗口）：自动检查数据合法性，写入配置文件，关闭当前窗口。
                2. “放弃修改”：本次修改全部作废，关闭当前窗口。
                3. “重置为默认参数”：将所有参数重置为作者推荐的默认值（将丢失个性化配置数据，请谨慎操作！！！）。""",
    2:"""说明：
        1. 内容：
                本栏包括 一级产物（所有原材料均为“作物”）。""",
    3:"""说明：
        1. 内容：
                本栏包括 二级产物（有至少部分原材料为“产物”，价值较高）。""",
    4:"""说明：
        1. 内容：
                本栏包括 家常菜、地方菜。""",
    5:"""说明：
        1. 本栏为收集进度展示界面，展示 花卉 的收集进度。""",
    0:"""说明：
        1. 内容：
                本栏包括 其余所有产物、制造物 等。
                （目前内容：林木类、养殖类）"""
}



def set_object_1(
    master,
    Entry_min_list, Entry_max_list, Label_name_list,
    GRID_column,
    GRID_lineSpacing_edge=20,
    GRID_lineSpacing_inside=10
):
    """
    自动完成物品组件布局和放置，一行7个；不足7个时，在第一行均匀排布，两侧留白\n
    master：父窗口/控件（不需要完成布局）\n
    Entry_min_list：最小值输入框列表\n
    Entry_max_list：最大值输入框列表\n
    name_list：物品名标签列表\n
    GRID_column：每行最多物品个数\n
    GRID_lineSpacing_edge：与父窗口边的间隔宽度（默认为20）\n
    GRID_lineSpacing_inside：物品的行间距（默认为10）
    """
    n = len(Label_name_list)  # 物品个数
    
    # 行布局
    n1 = int(n / GRID_column) + 1  # 总行数
    master.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
    for i in range(2, n1*2, 2):
        master.grid_rowconfigure(i, minsize=GRID_lineSpacing_inside)
    master.grid_rowconfigure(n1*2, minsize=GRID_lineSpacing_edge)
    # 列布局
    master.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
    if n < GRID_column:  # 左右留白
        for i in range(1, n*4 + 2, 4):
            master.grid_columnconfigure(i, weight=1)
        master.grid_columnconfigure(n*4 + 2, minsize=GRID_lineSpacing_edge)
    else:  # 左右占满
        for i in range(4, GRID_column*4, 4):
            master.grid_columnconfigure(i, weight=1)
        master.grid_columnconfigure(GRID_column*4, minsize=GRID_lineSpacing_edge)

    # grid
    if n < GRID_column:
        count_c = 2
        for name_label, entry1, entry2 in zip(
            Label_name_list, Entry_min_list, Entry_max_list
        ):
            entry1.grid(
                row=1, column=count_c,
            )
            count_c += 1
            name_label.grid(
                row=1, column=count_c,
            )
            count_c += 1
            entry2.grid(
                row=1, column=count_c,
            )
            count_c += 2
    else:
        count_c = count_r = 1
        for name_label, entry1, entry2 in zip(
            Label_name_list, Entry_min_list, Entry_max_list
        ):
            entry1.grid(
                row=count_r, column=count_c,
            )
            count_c += 1
            name_label.grid(
                row=count_r, column=count_c,
            )
            count_c += 1
            entry2.grid(
                row=count_r, column=count_c,
            )
            count_c += 2
            if count_c >= GRID_column*4:
                count_c = 1
                count_r += 2

def set_object_2(
    master,
    Label_name_list,
    Frame_parameter_list,
    GRID_lineSpacing_edge=20,
    GRID_lineSpacing_outside=10,
    GRID_lineSpacing_inside=5
):
    """
    自动完成物品类组件布局和放置，一行1个\n
    master：父窗口/控件（不需要完成布局）\n
    Label_name_list：物品类名列表\n
    Frame_parameter_list：物品参数框架列表\n
    GRID_lineSpacing_edge：与父窗口边的间隔宽度（默认为20）\n
    GRID_lineSpacing_outside：不同物品类的行间距（默认为10）\n
    GRID_lineSpacing_inside：同一物品类内部的行间距（默认为5）
    """
    n = len(Label_name_list)  # 物品类个数
    
    # 行布局
    master.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
    for i in range(4, n*4, 4):  # 不同物品类的行间距
        master.grid_rowconfigure(i, minsize=GRID_lineSpacing_outside)
    for i in range(2, n*4, 4):  # 同一物品类内部的行间距
        master.grid_rowconfigure(i, minsize=GRID_lineSpacing_inside)
    master.grid_rowconfigure(n*4, minsize=GRID_lineSpacing_edge)
    # 列布局
    master.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
    master.grid_columnconfigure(1, weight=1)
    master.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
    
    # grid
    count_r = 1
    for name, parameter in zip(
        Label_name_list,
        Frame_parameter_list
    ):
        name.grid(
            row=count_r, column=1,
            sticky="w"
        )
        count_r += 2
        parameter.grid(
            row=count_r, column=1,
            sticky="we"
        )
        count_r += 2
    
def print_error(error_type, Tabview_num, parent):
    """
    错误弹窗\n
    error_type：
        1. 非数字字符
        2. 数值越界
        3. 大小关系错误
    """
    if error_type == 1:
        tk.messagebox.showerror(
            "数据错误（非法字符）",
            f"只可输入正整数！\n错误位置：“{TABVIEW_names[Tabview_num]}”标签页",
            parent=parent
        )
    elif error_type == 2:
        tk.messagebox.showerror(
            "数据错误（数值越界）",
            f"请输入 1~100 范围内的整数！\n错误位置：“{TABVIEW_names[Tabview_num]}”标签页",
            parent=parent
        )
    elif error_type == 3:
        tk.messagebox.showerror(
            "数据错误（大小关系错误）",
            f"下限值必须 ≤ 上限值！\n错误位置：“{TABVIEW_names[Tabview_num]}”标签页",
            parent=parent
        )
    
    

class NewWindow(ctk.CTkToplevel):
    # self 代表 新建窗口
    def __init__(self, master, num, *args, fg_color = "#EFE9D3", **kwargs):
        super().__init__(master, *args, fg_color=fg_color, **kwargs)
        
        # 属性
        self.game = num  # dict，全部游戏配置参数
        self.font_title_1 = ctk.CTkFont(  # 标签页按钮
            family="Roboto",
            weight="bold",
            size=18
        )
        self.font_title_2 = ctk.CTkFont(  # 小标题
            family="Roboto",
            weight="bold",
            size=15
        )
        self.font_title_3 = ctk.CTkFont(  # 说明
            family="Roboto",
            size=12
        )
        
        # 窗口动作
        self.title("程序运行参数设置")
        self.state("zoomed")
        self.set_ui()
        self.protocol("WM_DELETE_WINDOW", self.close)  # 将点击X关闭也引导至 close 函数



    def set_ui(self):
        """配置运行参数窗口的各种控件"""
        # 布局
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, minsize=GRID_lineSpacing_edge)
        
        # CTkTabview：标签页形式的增强版CTkFrame
        self.Tabview = ctk.CTkTabview(
            self,
            # 边框颜色
            # border_color=
            # 底色（也可是透明"transparent"）
            fg_color="white",
            # 标签栏整体底色
            segmented_button_fg_color="#EFE9D3",
            # 被选中的标签按钮背景色
            segmented_button_selected_color="#BAFFB8",
            # 鼠标悬停在被选中标签按钮上时，其背景色
            segmented_button_selected_hover_color="#87FF83",
            # 未被选中的标签按钮背景色
            segmented_button_unselected_color="#AFE6FF",
            # 鼠标悬停在未被选中标签按钮上时，其背景色
            segmented_button_unselected_hover_color="#80D7FF",
            # 文本颜色
            text_color="black",
            command=self.Tabview_change
        )
        self.Tabview._segmented_button.configure(font=self.font_title_1)
        self.Tabview._segmented_button.configure(border_width=7)
        
        self.Tabview_hasBuild = set()  # 集合，记录已经填充控件的标签页名
        self.Tabview_1 = self.Tabview.add(TABVIEW_names[1])
        self.Tabview_1_build()
        self.Tabview_hasBuild.add(TABVIEW_names[1])
        self.Tabview_2 = self.Tabview.add(TABVIEW_names[2])
        # self.Tabview_2_build()  # 为减小运行负担，其余标签页仅在需要时渲染
        self.Tabview_3 = self.Tabview.add(TABVIEW_names[3])
        # self.Tabview_3_build()
        self.Tabview_4 = self.Tabview.add(TABVIEW_names[4])
        # self.Tabview_4_build()
        self.Tabview_5 = self.Tabview.add(TABVIEW_names[5])
        # self.Tabview_5_build()
        self.Tabview_0 = self.Tabview.add(TABVIEW_names[0])
        # self.Tabview_0_build()
        
        self.Tabview.grid(
            row=0, column=1,
            sticky="nsew",
            columnspan=2
        )
        
        # Button：“保存”
        self.Button_yes = ctk.CTkButton(
            self,
            text="保存",
        )
        self.Button_yes.bind(
            "<ButtonRelease-1>",
            self.close,
            "+"
        )
        self.Button_yes.grid(
            row=1, column=2,
            padx=30,
            pady=30,
            sticky="w"
        )
        
        # Button：“取消”
        self.Button_no = ctk.CTkButton(
            self,
            text="取消",
        )
        self.Button_no.bind(
            "<ButtonRelease-1>",
            lambda e: self.destroy(),  # 利用 lambda 和参数 e，来吞掉 event
            "+"
        )
        self.Button_no.grid(
            row=1, column=1,
            padx=30,
            pady=30,
            sticky="e"
        )
        
        
        
    def Tabview_change(self):
        if not self.Tabview.get() in self.Tabview_hasBuild:
            n = self.Tabview.index(self.Tabview.get())  # 标签页序号
            if n == 0: self.Tabview_1_build()
            elif n == 1: self.Tabview_2_build()
            elif n == 2: self.Tabview_3_build()
            elif n == 3: self.Tabview_4_build()
            elif n == 4: self.Tabview_5_build()
            elif n == 5: self.Tabview_0_build()
            self.Tabview_hasBuild.add(self.Tabview.get())
    
    
    
    def check_value(self, min, max, Tabview_num):
        """
        检查读取的数字是否合法，返回元组（不合法将进行弹窗）\n
        min、max：直接从 Entry 中读取的字符串\n
        返回值：
            1. (min, max)（int/- 元组）
            2. 某项数据不合法：("error", "error")
            3. 某项数据为空：("empty", max)
        弹窗类型：
            1. 非数字字符
            2. 数值越界
            3. 大小关系错误
        """
        out_min = out_max = None
        # 处理 min
        try:  # 使用 try-except 结构，减少判断次数
            min = int(min)
        except ValueError:  # 判断具体错误类型，弹窗，终止函数
            if min == "":  # 空字符串
                out_min = "empty"
            else:  # 有非法字符
                print_error(1, Tabview_num, self)
                out_min = "error"
        else:
            if min > 100 or min < 1:
                print_error(2, Tabview_num, self)
                out_min = "error"
            else:
                out_min = min
        
        # 处理 max
        try:  # 使用 try-except 结构，减少判断次数
            max = int(max)
        except ValueError:  # 判断具体错误类型，弹窗，终止函数
            if max == "-":  # 禁用单项最大值
                out_max = max
            elif max == "":  # 空字符串
                out_max = "empty"
            else:  # 有非法字符
                print_error(1, Tabview_num, self)
                out_max = "error"
        else:
            if max > 100 or max < 1:
                print_error(2, Tabview_num, self)
                out_max = "error"
            else:
                out_max = max
        
        # 返回值
        return (out_min, out_max)

    def close(self, event=None):  # event=None 可兼容拦截 X 关闭的调用
        """
        读取、更新所有参数，然后关闭窗口
        """
        error_sign = 0
        # 读取所有已加载标签页的数据（_read 方法：正常返回 1，错误返回 0）
        if TABVIEW_names[1] in self.Tabview_hasBuild:
            error_sign += self.Tabview_1_read() - 1
        if TABVIEW_names[2] in self.Tabview_hasBuild:
            error_sign += self.Tabview_2_read() - 1
        if TABVIEW_names[3] in self.Tabview_hasBuild:
            error_sign += self.Tabview_3_read() - 1
        if TABVIEW_names[4] in self.Tabview_hasBuild:
            error_sign += self.Tabview_4_read() - 1
        if TABVIEW_names[5] in self.Tabview_hasBuild:
            error_sign += self.Tabview_5_read() - 1
        if TABVIEW_names[0] in self.Tabview_hasBuild:
            error_sign += self.Tabview_0_read() - 1
        
        if error_sign == 0:  # 所有读取过程无错误（否则 <0）
            self.destroy()

    def Tabview_1_read(self):
        """读取 Tabview_1 中的所有参数"""
        # 普通作物
        if self.Tabview_1_Frame_ordinary_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["crop"]["ordinary"] = False
        else:
            self.game["_max_state"]["crop"]["ordinary"] = True
        for name, min_0, max_0 in zip(
            self.Tabview_1_Frame_ordinary_Frame_2_Labels,
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_min,
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_max
        ):
            name = name.cget("text").strip("≤")  # str
            min = min_0.get()  # str
            max = max_0.get()  # str
            
            min, max = self.check_value(min, max, 1)
            if min == "error" or max == "error":
                return 0
            if min == "empty":
                min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
            if max == "empty":
                max = max_0.cget("placeholder_text")  # 依旧采用原数据
                if max != "-":
                    max = int(max)
            if max != "-" and max < min:  # 复核大小关系；利用短路求值
                print_error(3, 1, self)
                return 0
            self.game["crop"]["ordinary"][name] = [min, max]  # 修改实际参数
            
        # 水田作物
        if self.Tabview_1_Frame_water_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["crop"]["water"] = False
        else:
            self.game["_max_state"]["crop"]["water"] = True
        for dict0 in self.Tabview_1_Frame_water_Frame_2_Others:
            name = dict0["name"]
            name = name.cget("text").strip("：")  # str
            for dict1 in dict0["subnames"]:
                subname = dict1["subname"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]
                
                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                
                min, max = self.check_value(min, max, 1)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 1, self)
                    return 0
                self.game["crop"]["water"][name][subname] = [min, max]  # 修改实际参数
        
        # 节气作物
        if self.Tabview_1_Frame_season_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["crop"]["season"] = False
        else:
            self.game["_max_state"]["crop"]["season"] = True
        for name, min_0, max_0 in zip(
            self.Tabview_1_Frame_season_Frame_2_Labels,
            self.Tabview_1_Frame_season_Frame_2_Entries_min,
            self.Tabview_1_Frame_season_Frame_2_Entries_max
        ):
            name = name.cget("text").strip("≤")  # str
            min = min_0.get()  # str
            max = max_0.get()  # str
            
            min, max = self.check_value(min, max, 1)
            if min == "error" or max == "error":
                return 0
            if min == "empty":
                min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
            if max == "empty":
                max = max_0.cget("placeholder_text")  # 依旧采用原数据
                if max != "-":
                    max = int(max)
            if max != "-" and max < min:  # 复核大小关系；利用短路求值
                print_error(3, 1, self)
                return 0
            
            self.game["crop"]["season"][name] = [min, max]  # 修改实际参数
            
        return 1
        
    def Tabview_2_read(self):
        """读取 Tabview_2 中的所有参数"""
        if self.Tabview_2_Frame_product_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["product_1"] = False
        else:
            self.game["_max_state"]["product_1"] = True
        for dict0 in self.Tabview_2_Frame_product_Frame_2_all:
            name = dict0["shopName"]
            name = name.cget("text").strip("：")  # str
            for dict1 in dict0["products"]:
                subname = dict1["name"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]
                
                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                
                min, max = self.check_value(min, max, 2)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 2, self)
                    return 0
                self.game["product_1"][name][subname] = [min, max]  # 修改实际参数

        return 1
    
    def Tabview_3_read(self):
        """读取 Tabview_3 中的所有参数"""
        if self.Tabview_3_Frame_product_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["product_2"] = False
        else:
            self.game["_max_state"]["product_2"] = True
        for dict0 in self.Tabview_3_Frame_product_Frame_2_all:
            name = dict0["shopName"]
            name = name.cget("text").strip("：")  # str
            for dict1 in dict0["products"]:
                subname = dict1["name"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]
                
                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                
                min, max = self.check_value(min, max, 3)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 3, self)
                    return 0
                self.game["product_2"][name][subname] = [min, max]  # 修改实际参数

        return 1

    def Tabview_4_read(self):
        """读取 Tabview_4 中的所有参数"""
        # 家常菜
        if self.Tabview_4_Frame_ordinary_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["cooking"]["家常菜"] = False
        else:
            self.game["_max_state"]["cooking"]["家常菜"] = True
        for dict0 in self.Tabview_4_Frame_ordinary_Frame_2_all:
            name = dict0["level"]
            name = name.cget("text").strip("菜谱：")  # str
            
            # 找到第一个值为 name 的键（name 为 int）
            name = next((x for x, y in NUM_dict.items() if y == name), None)
                
            for dict1 in dict0["dishes"]:
                subname = dict1["name"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]
                
                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                
                min, max = self.check_value(min, max, 4)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 4, self)
                    return 0
                self.game["cooking"]["家常菜"][name][subname] = [min, max]  # 修改实际参数

        # 地方菜
        if self.Tabview_4_Frame_local_Frame_1_Switch.get() == 0:
            self.game["_max_state"]["cooking"]["地方菜"] = False
        else:
            self.game["_max_state"]["cooking"]["地方菜"] = True
        for dict0 in self.Tabview_4_Frame_local_Frame_2_all:
            name = dict0["level"]
            name = name.cget("text").strip("菜：")  # str
                
            for dict1 in dict0["dishes"]:
                subname = dict1["name"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]
                
                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                
                min, max = self.check_value(min, max, 4)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 4, self)
                    return 0
                self.game["cooking"]["地方菜"][name][subname] = [min, max]  # 修改实际参数

        return 1

    def Tabview_5_read(self):
        """读取 Tabview_5 中的所有参数"""
        return 1
    
    def Tabview_0_read(self):
        """读取 Tabview_0 中的所有参数"""
        # 林木类
        master = next((x["switch"] for x in self.Tabview_0_others if x["frameName"].cget("text") == "林木类"))
            # 找到林木类的开关
        if master.get() == 0:
            self.game["_max_state"]["others"]["林木类"] = False
        else:
            self.game["_max_state"]["others"]["林木类"] = True        
        for name, min_0, max_0 in zip(
            self.Tabview_0_Frame_others_trees_Frame_2_Labels,
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_min,
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_max
        ):
            name = name.cget("text").strip("≤")  # str
            min = min_0.get()  # str
            max = max_0.get()  # str
            min, max = self.check_value(min, max, 0)
            if min == "error" or max == "error":
                return 0
            if min == "empty":
                min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
            if max == "empty":
                max = max_0.cget("placeholder_text")  # 依旧采用原数据
                if max != "-":
                    max = int(max)
            if max != "-" and max < min:  # 复核大小关系；利用短路求值
                print_error(3, 0, self)
                return 0
            self.game["others"]["林木类"][name] = [min, max]  # 修改实际参数
        
        # 养殖类
        master = next((x["switch"] for x in self.Tabview_0_others if x["frameName"].cget("text") == "养殖类"))
            # 找到养殖类的开关
        if master.get() == 0:
            self.game["_max_state"]["others"]["养殖类"] = False
        else:
            self.game["_max_state"]["others"]["养殖类"] = True        
        for dict0 in self.Tabview_0_Frame_others_breeding_Frame_2_all:
            name = dict0["place"]
            name = name.cget("text").strip("：")  # str
            print(name)
            for dict1 in dict0["products"]:
                subname = dict1["name"]
                min_0 = dict1["Entry_min"]
                max_0 = dict1["Entry_max"]

                subname = subname.cget("text").strip("≤")  # str
                min = min_0.get()  # str
                max = max_0.get()  # str
                print("    ", subname)
                min, max = self.check_value(min, max, 0)
                if min == "error" or max == "error":
                    return 0
                if min == "empty":
                    min = int(min_0.cget("placeholder_text"))  # 依旧采用原数据
                if max == "empty":
                    max = max_0.cget("placeholder_text")  # 依旧采用原数据
                    if max != "-":
                        max = int(max)
                if max != "-" and max < min:  # 复核大小关系；利用短路求值
                    print_error(3, 0, self)
                    return 0
                self.game["others"]["养殖类"][name][subname] = [min, max]  # 修改实际参数

        print(self.game["others"]["养殖类"])
        
        return 1



    def Tabview_1_build(self):
        """配置 self.Tabview_1 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_1.grid_rowconfigure(0, weight=1)
        self.Tabview_1.grid_columnconfigure(0, weight=1)
        self.Tabview_1_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_1,
            fg_color="transparent"
        )
        self.Tabview_1_ScrollabelFrame.pack(
            expand=True, fill="both"
        )
        
        # 布局
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(0, weight=1)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(1, minsize=GRID_lineSpacing_big)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(2, weight=1)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(3, minsize=GRID_lineSpacing_big)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(4, weight=1)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(5, minsize=GRID_lineSpacing_big)
        self.Tabview_1_ScrollabelFrame.grid_rowconfigure(6, weight=1)
        self.Tabview_1_ScrollabelFrame.grid_columnconfigure(0, weight=1)
        
        # Frame：rule
        self.Tabview_1_Frame_rule = ctk.CTkFrame(
            self.Tabview_1_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_1_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_1_Frame_rule_build()
        
        # Frame：普通作物
        self.Tabview_1_Frame_ordinary = ctk.CTkFrame(
            self.Tabview_1_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_1_Frame_ordinary.grid(
            row=2, column=0,
            sticky="nsew"
        )
        self.Tabview_1_Frame_ordinary_build()
        
        # Frame：水田作物
        self.Tabview_1_Frame_water = ctk.CTkFrame(
            self.Tabview_1_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_1_Frame_water.grid(
            row=4, column=0,
            sticky="nsew"
        )
        self.Tabview_1_Frame_water_build()
        
        # Frame：季节性作物
        self.Tabview_1_Frame_season = ctk.CTkFrame(
            self.Tabview_1_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_1_Frame_season.grid(
            row=6, column=0,
            sticky="nsew"
        )
        self.Tabview_1_Frame_season_build()
        
    def Tabview_1_Frame_rule_build(self):
        """配置 self.Tabview_1_Frame_rule 的控件"""
        # 布局
        self.Tabview_1_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_1_Label = ctk.CTkLabel(
            self.Tabview_1_Frame_rule,
            height=1,
            text=TABVIEW_rules[1],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_1_Label.grid(
            row=1, column=1
        )
        
    def Tabview_1_Frame_ordinary_build(self):
        """配置 self.Tabview_1_Frame_ordinary 的控件"""
        # 布局
        self.Tabview_1_Frame_ordinary.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_ordinary.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)  # 这么设好看！
        self.Tabview_1_Frame_ordinary.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_ordinary.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_ordinary.grid_columnconfigure(1, weight=1)
        self.Tabview_1_Frame_ordinary.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“普通作物”、Switch：是否设上限
        self.Tabview_1_Frame_ordinary_Frame_1 = ctk.CTkFrame(
            self.Tabview_1_Frame_ordinary,
            fg_color="transparent"
        )
        self.Tabview_1_Frame_ordinary_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“普通作物”
        self.Tabview_1_Frame_ordinary_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_1_Frame_ordinary_Frame_1,
            height=1,
            text="普通作物（各种基本的田地作物）",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_1_Frame_ordinary_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_1_Frame_ordinary_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_1_Frame_ordinary_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_1_Frame_ordinary_Frame_2_changeState,
        )
        self.Tabview_1_Frame_ordinary_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_1_Frame_ordinary_Frame_2 = ctk.CTkFrame(
            self.Tabview_1_Frame_ordinary,
            fg_color="#AFE6FF"
        )
        self.Tabview_1_Frame_ordinary_Frame_2_build()
        self.Tabview_1_Frame_ordinary_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_1_Frame_ordinary_Frame_2_build(self):
        """
        配置 self.Tabview_1_Frame_ordinary_Frame_2（普通作物参数） 的控件\n
        一行7个
        """
        list0 = self.game["crop"]["ordinary"]
        
        # 参数标签与输入框
        self.Tabview_1_Frame_ordinary_Frame_2_Labels = []
        self.Tabview_1_Frame_ordinary_Frame_2_Entries_min = []
        self.Tabview_1_Frame_ordinary_Frame_2_Entries_max = []
        for name, num in list0.items():
            """遍历所有作物，创建对应控件"""
            if name == "season": continue
            self.Tabview_1_Frame_ordinary_Frame_2_Labels.append(
                ctk.CTkLabel(
                    self.Tabview_1_Frame_ordinary_Frame_2,
                    height=1,
                    text=f"≤{name}≤"
                )
            )
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_min.append(
                ctk.CTkEntry(
                    self.Tabview_1_Frame_ordinary_Frame_2,
                    placeholder_text=str(num[0]),
                    width=40
                )
            )
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_max.append(
                ctk.CTkEntry(
                    self.Tabview_1_Frame_ordinary_Frame_2,
                    placeholder_text=str(num[1]),
                    width=40
                )
            )
        
        set_object_1(
            self.Tabview_1_Frame_ordinary_Frame_2,
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_min,
            self.Tabview_1_Frame_ordinary_Frame_2_Entries_max,
            self.Tabview_1_Frame_ordinary_Frame_2_Labels,
            GRID_column,
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big
        )
        
        # 设定开关状态
        if self.game["_max_state"]["crop"]["ordinary"] == False:
            self.Tabview_1_Frame_ordinary_Frame_1_Switch.toggle()
          
    def Tabview_1_Frame_ordinary_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_1_Frame_ordinary_Frame_1_Switch.get() == 0:
            # 禁用上限
            for entry in self.Tabview_1_Frame_ordinary_Frame_2_Entries_max:
                entry.configure(state="disabled", fg_color="#979DA2")
                
        else:
            # 启用上限
            for entry in self.Tabview_1_Frame_ordinary_Frame_2_Entries_max:
                entry.configure(state="normal", fg_color="#F9F9FA")
        
    def Tabview_1_Frame_water_build(self):
        """配置 self.Tabview_1_Frame_water 的控件"""
        # 布局
        self.Tabview_1_Frame_water.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_water.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_water.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_water.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_water.grid_columnconfigure(1, weight=1)
        self.Tabview_1_Frame_water.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“水田作物”、Switch：是否设上限
        self.Tabview_1_Frame_water_Frame_1 = ctk.CTkFrame(
            self.Tabview_1_Frame_water,
            fg_color="transparent"
        )
        self.Tabview_1_Frame_water_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“水田作物”
        self.Tabview_1_Frame_water_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_1_Frame_water_Frame_1,
            height=1,
            text="水田作物",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_1_Frame_water_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_1_Frame_water_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_1_Frame_water_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_1_Frame_water_Frame_2_changeState,
        )
        self.Tabview_1_Frame_water_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_1_Frame_water_Frame_2 = ctk.CTkFrame(
            self.Tabview_1_Frame_water,
            fg_color="#AFE6FF"
        )
        self.Tabview_1_Frame_water_Frame_2_build()
        self.Tabview_1_Frame_water_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_1_Frame_water_Frame_2_build(self):
        """
        配置 self.Tabview_1_Frame_water_Frame_2（水田作物参数） 的控件\n
        一行1个\n
        控件结构：
            self.Tabview_1_Frame_water_Frame_2_Frames：框架列表
            self.Tabview_1_Frame_water_Frame_2_Others：列表
            [\n
                {
                    "name":水产总名,
                    "subnames":[
                        {
                            "subname":产出物名,
                            "Entry_min":最小值,
                            "Entry_max":最大值
                        },
                        ...
                    ]
                },
                ...
            ]
        """
        list0 = self.game["crop"]["water"]
        
        # 参数标签与输入框
        self.Tabview_1_Frame_water_Frame_2_Frames = []
        self.Tabview_1_Frame_water_Frame_2_Others = []
        
        
        for name, subnames in list0.items():
            # name 是水产总名，subnames 是对应的产出物集合
            """遍历所有作物，创建对应控件"""
            self.Tabview_1_Frame_water_Frame_2_Frames.append(
                ctk.CTkFrame(
                    self.Tabview_1_Frame_water_Frame_2,
                    fg_color="transparent"
                )
            )
            temp_list = []  # 构造“subnames列表”（不和 name 一起写死，以适应可能的多产物水产）
            for subname, num in subnames.items():
                temp_list.append(
                    {
                        "subname":ctk.CTkLabel(  # 对应产出物名
                            self.Tabview_1_Frame_water_Frame_2_Frames[-1],
                            height=1,
                            text=f"≤{subname}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            self.Tabview_1_Frame_water_Frame_2_Frames[-1],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            self.Tabview_1_Frame_water_Frame_2_Frames[-1],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            
            self.Tabview_1_Frame_water_Frame_2_Others.append(
                {
                    "name":ctk.CTkLabel(  # 水产总名
                        self.Tabview_1_Frame_water_Frame_2_Frames[-1],
                        height=1,
                        text=f"{name}：",
                        font=self.font_title_2
                    ),
                    "subnames":temp_list
                }
            )
        
        n = len(self.Tabview_1_Frame_water_Frame_2_Frames)
        # 列布局
        self.Tabview_1_Frame_water_Frame_2.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_water_Frame_2.grid_columnconfigure(1, weight=1)
        self.Tabview_1_Frame_water_Frame_2.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        # 行布局
        self.Tabview_1_Frame_water_Frame_2.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        for i in range(2, n*2, 2):
            self.Tabview_1_Frame_water_Frame_2.grid_rowconfigure(i, minsize=GRID_lineSpacing_big)
        self.Tabview_1_Frame_water_Frame_2.grid_rowconfigure(n*2, minsize=GRID_lineSpacing_edge)
        # grid
        count_r = 1
        for frame, other in zip(
            self.Tabview_1_Frame_water_Frame_2_Frames,
            self.Tabview_1_Frame_water_Frame_2_Others
        ):
            # 摆放 frame
            frame.grid(
                row=count_r, column=1,
            )
            count_r += 2
            
            # frame 内部布局（列）
            temp_n = len(self.Tabview_1_Frame_water_Frame_2_Others)
            if temp_n >= 2:
                for i in range(4, temp_n*4, 4):
                    frame.grid_columnconfigure(i, minsize=GRID_lineSpacing_small)
            
            # 摆放 frame 内部控件
            other["name"].grid(
                row=0, column=0
            )
            count_c = 1
            for x in other["subnames"]:
                x["Entry_min"].grid(
                    row=0, column=count_c
                )
                count_c += 1
                x["subname"].grid(
                    row=0, column=count_c
                )
                count_c += 1
                x["Entry_max"].grid(
                    row=0, column=count_c
                )
                count_c += 2
        
        # 设定开关状态
        if self.game["_max_state"]["crop"]["water"] == False:
            self.Tabview_1_Frame_water_Frame_1_Switch.toggle()
            
    def Tabview_1_Frame_water_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_1_Frame_water_Frame_1_Switch.get() == 0:
            # 禁用上限
            for x in self.Tabview_1_Frame_water_Frame_2_Others:
                for object0 in x["subnames"]:
                    object0["Entry_max"].configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for x in self.Tabview_1_Frame_water_Frame_2_Others:
                for object0 in x["subnames"]:
                    object0["Entry_max"].configure(state="normal", fg_color="#F9F9FA")
        
    def Tabview_1_Frame_season_build(self):
        """配置 self.Tabview_1_Frame_season 的控件"""
        # 布局
        self.Tabview_1_Frame_season.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_season.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_season.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_season.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_1_Frame_season.grid_columnconfigure(1, weight=1)
        self.Tabview_1_Frame_season.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“节气作物”、Switch：是否设上限
        self.Tabview_1_Frame_season_Frame_1 = ctk.CTkFrame(
            self.Tabview_1_Frame_season,
            fg_color="transparent"
        )
        self.Tabview_1_Frame_season_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“节气作物”
        self.Tabview_1_Frame_season_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_1_Frame_season_Frame_1,
            height=1,
            text="节气作物",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_1_Frame_season_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_1_Frame_season_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_1_Frame_season_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_1_Frame_season_Frame_2_changeState,
        )
        self.Tabview_1_Frame_season_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_1_Frame_season_Frame_2 = ctk.CTkFrame(
            self.Tabview_1_Frame_season,
            fg_color="#AFE6FF"
        )
        self.Tabview_1_Frame_season_Frame_2_build()
        self.Tabview_1_Frame_season_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_1_Frame_season_Frame_2_build(self):
        """
        配置 self.Tabview_1_Frame_season_Frame_2（节气作物参数） 的控件\n
        一行7个
        """
        list0 = self.game["crop"]["season"]
        
        # 参数标签与输入框
        self.Tabview_1_Frame_season_Frame_2_Labels = []
        self.Tabview_1_Frame_season_Frame_2_Entries_min = []
        self.Tabview_1_Frame_season_Frame_2_Entries_max = []
        for name, num in list0.items():
            """遍历所有作物，创建对应控件"""
            self.Tabview_1_Frame_season_Frame_2_Labels.append(
                ctk.CTkLabel(
                    self.Tabview_1_Frame_season_Frame_2,
                    height=1,
                    text=f"≤{name}≤"
                )
            )
            self.Tabview_1_Frame_season_Frame_2_Entries_min.append(
                ctk.CTkEntry(
                    self.Tabview_1_Frame_season_Frame_2,
                    placeholder_text=str(num[0]),
                    width=40
                )
            )
            self.Tabview_1_Frame_season_Frame_2_Entries_max.append(
                ctk.CTkEntry(
                    self.Tabview_1_Frame_season_Frame_2,
                    placeholder_text=str(num[1]),
                    width=40
                )
            )
        
        set_object_1(
            self.Tabview_1_Frame_season_Frame_2,
            self.Tabview_1_Frame_season_Frame_2_Entries_min,
            self.Tabview_1_Frame_season_Frame_2_Entries_max,
            self.Tabview_1_Frame_season_Frame_2_Labels,
            GRID_column,
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big
        )
        
        # 设定开关状态
        if self.game["_max_state"]["crop"]["season"] == False:
            self.Tabview_1_Frame_season_Frame_1_Switch.toggle()
        
    def Tabview_1_Frame_season_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_1_Frame_season_Frame_1_Switch.get() == 0:
            # 禁用上限
            for entry in self.Tabview_1_Frame_season_Frame_2_Entries_max:
                entry.configure(state="disabled", fg_color="#979DA2")
                
        else:
            # 启用上限
            for entry in self.Tabview_1_Frame_season_Frame_2_Entries_max:
                entry.configure(state="normal", fg_color="#F9F9FA")
        
        
        
    def Tabview_2_build(self):
        """配置 self.Tabview_2 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_2.grid_rowconfigure(0, weight=1)
        self.Tabview_2.grid_columnconfigure(0, weight=1)
        self.Tabview_2_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_2,
            fg_color="transparent"
        )
        self.Tabview_2_ScrollabelFrame.pack(
            expand=True, fill="both"
        )

        # 布局
        self.Tabview_2_ScrollabelFrame.grid_rowconfigure(0, weight=1)
        self.Tabview_2_ScrollabelFrame.grid_rowconfigure(1, minsize=GRID_lineSpacing_big)
        self.Tabview_2_ScrollabelFrame.grid_rowconfigure(2, weight=1)
        self.Tabview_2_ScrollabelFrame.grid_columnconfigure(0, weight=1)

        # Frame：rule
        self.Tabview_2_Frame_rule = ctk.CTkFrame(
            self.Tabview_2_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_2_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_2_Frame_rule_build()
        
        # Frame：产物
        self.Tabview_2_Frame_product = ctk.CTkFrame(
            self.Tabview_2_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_2_Frame_product.grid(
            row=2, column=0,
            sticky="nsew"
        )
        self.Tabview_2_Frame_product_build()
        
    def Tabview_2_Frame_rule_build(self):
        """配置 self.Tabview_2_Frame_rule 的控件"""
        # 布局
        self.Tabview_2_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_2_Label = ctk.CTkLabel(
            self.Tabview_2_Frame_rule,
            height=1,
            text=TABVIEW_rules[2],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_2_Label.grid(
            row=1, column=1
        )
        
    def Tabview_2_Frame_product_build(self):
        """配置 self.Tabview_2_Frame_product 的控件"""
        # 布局
        self.Tabview_2_Frame_product.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_product.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_product.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_product.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_2_Frame_product.grid_columnconfigure(1, weight=1)
        self.Tabview_2_Frame_product.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“一级产物”、Switch：是否设上限
        self.Tabview_2_Frame_product_Frame_1 = ctk.CTkFrame(
            self.Tabview_2_Frame_product,
            fg_color="transparent"
        )
        self.Tabview_2_Frame_product_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“一级产物”
        self.Tabview_2_Frame_product_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_2_Frame_product_Frame_1,
            height=1,
            text="一级产物",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_2_Frame_product_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_2_Frame_product_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_2_Frame_product_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_2_Frame_product_Frame_2_changeState,
        )
        self.Tabview_2_Frame_product_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_2_Frame_product_Frame_2 = ctk.CTkFrame(
            self.Tabview_2_Frame_product,
            fg_color="#AFE6FF"
        )
        self.Tabview_2_Frame_product_Frame_2_build()
        self.Tabview_2_Frame_product_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_2_Frame_product_Frame_2_build(self):
        """
        配置 self.Tabview_2_Frame_product_Frame_2 的控件\n
        控件结构：
            self.Tabview_2_Frame_product_Frame_2_all：列表
            [\n
                {
                    "shopName":作坊名,
                    "frame":参数区框架
                    "products":[
                        {
                            "name":产物名,
                            "Entry_min":最小值,
                            "Entry_max":最大值
                        },
                        ...
                    ]
                },
                ...
            ]
        """
        list0 = self.game["product_1"]

        # 参数标签与输入框
        self.Tabview_2_Frame_product_Frame_2_all = []
        for place, products in list0.items():
            temp_dict = {}  # 构造本作坊的字典
            temp_dict["shopName"] = ctk.CTkLabel(
                self.Tabview_2_Frame_product_Frame_2,
                height=1,
                text=f"{place}：",
                font=self.font_title_2
            )
            temp_dict["frame"] = ctk.CTkFrame(
                self.Tabview_2_Frame_product_Frame_2,
                fg_color="transparent"
            )
            
            temp_list = []  # 构造 products 列表
            for name, num in products.items():
                temp_list.append(
                    {
                        "name":ctk.CTkLabel(
                            temp_dict["frame"],
                            height=1,
                            text=f"≤{name}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            temp_dict["products"] = temp_list
            
            self.Tabview_2_Frame_product_Frame_2_all.append(temp_dict)
        
        set_object_2(
            self.Tabview_2_Frame_product_Frame_2,
            [x["shopName"] for x in self.Tabview_2_Frame_product_Frame_2_all],
            [x["frame"] for x in self.Tabview_2_Frame_product_Frame_2_all],
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big,
            GRID_lineSpacing_small
        )
        for frame, products in zip(
            [x["frame"] for x in self.Tabview_2_Frame_product_Frame_2_all],
            [x["products"] for x in self.Tabview_2_Frame_product_Frame_2_all]
        ):
            set_object_1(
                frame,
                [x["Entry_min"] for x in products],
                [x["Entry_max"] for x in products],
                [x["name"] for x in products],
                GRID_column,
                0,
                GRID_lineSpacing_big
            )
        
        # 设定开关状态
        if self.game["_max_state"]["product_1"] == False:
            self.Tabview_2_Frame_product_Frame_1_Switch.toggle()
        
    def Tabview_2_Frame_product_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_2_Frame_product_Frame_1_Switch.get() == 0:
            # 禁用上限
            for place in self.Tabview_2_Frame_product_Frame_2_all:
                for product in place["products"]:
                    product["Entry_max"].configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for place in self.Tabview_2_Frame_product_Frame_2_all:
                for product in place["products"]:
                    product["Entry_max"].configure(state="normal", fg_color="#F9F9FA")
        
        
        
    def Tabview_3_build(self):
        """配置 self.Tabview_3 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_3.grid_rowconfigure(0, weight=1)
        self.Tabview_3.grid_columnconfigure(0, weight=1)
        self.Tabview_3_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_3,
            fg_color="transparent"
        )
        self.Tabview_3_ScrollabelFrame.pack(
            expand=True, fill="both"
        )

        # 布局
        self.Tabview_3_ScrollabelFrame.grid_rowconfigure(0, weight=1)
        self.Tabview_3_ScrollabelFrame.grid_rowconfigure(1, minsize=GRID_lineSpacing_big)
        self.Tabview_3_ScrollabelFrame.grid_rowconfigure(2, weight=1)
        self.Tabview_3_ScrollabelFrame.grid_columnconfigure(0, weight=1)

        # Frame：rule
        self.Tabview_3_Frame_rule = ctk.CTkFrame(
            self.Tabview_3_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_3_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_3_Frame_rule_build()
        
        # Frame：产物
        self.Tabview_3_Frame_product = ctk.CTkFrame(
            self.Tabview_3_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_3_Frame_product.grid(
            row=2, column=0,
            sticky="nsew"
        )
        self.Tabview_3_Frame_product_build()
        
    def Tabview_3_Frame_rule_build(self):
        """配置 self.Tabview_3_Frame_rule 的控件"""
        # 布局
        self.Tabview_3_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_3_Label = ctk.CTkLabel(
            self.Tabview_3_Frame_rule,
            height=1,
            text=TABVIEW_rules[3],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_3_Label.grid(
            row=1, column=1
        )
        
    def Tabview_3_Frame_product_build(self):
        """配置 self.Tabview_3_Frame_product 的控件"""
        # 布局
        self.Tabview_3_Frame_product.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_product.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_product.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_product.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_3_Frame_product.grid_columnconfigure(1, weight=1)
        self.Tabview_3_Frame_product.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“二级产物”、Switch：是否设上限
        self.Tabview_3_Frame_product_Frame_1 = ctk.CTkFrame(
            self.Tabview_3_Frame_product,
            fg_color="transparent"
        )
        self.Tabview_3_Frame_product_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“二级产物”
        self.Tabview_3_Frame_product_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_3_Frame_product_Frame_1,
            height=1,
            text="二级产物",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_3_Frame_product_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_3_Frame_product_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_3_Frame_product_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_3_Frame_product_Frame_2_changeState,
        )
        self.Tabview_3_Frame_product_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_3_Frame_product_Frame_2 = ctk.CTkFrame(
            self.Tabview_3_Frame_product,
            fg_color="#AFE6FF"
        )
        self.Tabview_3_Frame_product_Frame_2_build()
        self.Tabview_3_Frame_product_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_3_Frame_product_Frame_2_build(self):
        """
        配置 self.Tabview_3_Frame_product_Frame_2 的控件\n
        控件结构：
            self.Tabview_3_Frame_product_Frame_2_all：列表
            [\n
                {
                    "shopName":作坊名,
                    "frame":参数区框架
                    "products":[
                        {
                            "name":产物名,
                            "Entry_min":最小值,
                            "Entry_max":最大值
                        },
                        ...
                    ]
                },
                ...
            ]
        """
        list0 = self.game["product_2"]

        # 参数标签与输入框
        self.Tabview_3_Frame_product_Frame_2_all = []
        for place, products in list0.items():
            temp_dict = {}  # 构造本作坊的字典
            temp_dict["shopName"] = ctk.CTkLabel(
                self.Tabview_3_Frame_product_Frame_2,
                height=1,
                text=f"{place}：",
                font=self.font_title_2
            )
            temp_dict["frame"] = ctk.CTkFrame(
                self.Tabview_3_Frame_product_Frame_2,
                fg_color="transparent"
            )
            
            temp_list = []  # 构造 products 列表
            for name, num in products.items():
                temp_list.append(
                    {
                        "name":ctk.CTkLabel(
                            temp_dict["frame"],
                            height=1,
                            text=f"≤{name}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            temp_dict["products"] = temp_list
            
            self.Tabview_3_Frame_product_Frame_2_all.append(temp_dict)
        
        set_object_2(
            self.Tabview_3_Frame_product_Frame_2,
            [x["shopName"] for x in self.Tabview_3_Frame_product_Frame_2_all],
            [x["frame"] for x in self.Tabview_3_Frame_product_Frame_2_all],
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big,
            GRID_lineSpacing_small
        )
        for frame, products in zip(
            [x["frame"] for x in self.Tabview_3_Frame_product_Frame_2_all],
            [x["products"] for x in self.Tabview_3_Frame_product_Frame_2_all]
        ):
            set_object_1(
                frame,
                [x["Entry_min"] for x in products],
                [x["Entry_max"] for x in products],
                [x["name"] for x in products],
                GRID_column,
                0,
                GRID_lineSpacing_big
            )
        
        # 设定开关状态
        if self.game["_max_state"]["product_2"] == False:
            self.Tabview_3_Frame_product_Frame_1_Switch.toggle()
        
    def Tabview_3_Frame_product_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_3_Frame_product_Frame_1_Switch.get() == 0:
            # 禁用上限
            for place in self.Tabview_3_Frame_product_Frame_2_all:
                for product in place["products"]:
                    product["Entry_max"].configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for place in self.Tabview_3_Frame_product_Frame_2_all:
                for product in place["products"]:
                    product["Entry_max"].configure(state="normal", fg_color="#F9F9FA")
        

        
    def Tabview_4_build(self):
        """配置 self.Tabview_4 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_4.grid_rowconfigure(0, weight=1)
        self.Tabview_4.grid_columnconfigure(0, weight=1)
        self.Tabview_4_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_4,
            fg_color="transparent"
        )
        self.Tabview_4_ScrollabelFrame.pack(
            expand=True, fill="both"
        )

        # 布局
        self.Tabview_4_ScrollabelFrame.grid_rowconfigure(0, weight=1)
        self.Tabview_4_ScrollabelFrame.grid_rowconfigure(1, minsize=GRID_lineSpacing_big)
        self.Tabview_4_ScrollabelFrame.grid_rowconfigure(2, weight=1)
        self.Tabview_4_ScrollabelFrame.grid_rowconfigure(3, minsize=GRID_lineSpacing_big)
        self.Tabview_4_ScrollabelFrame.grid_rowconfigure(4, weight=1)
        self.Tabview_4_ScrollabelFrame.grid_columnconfigure(0, weight=1)

        # Frame：rule
        self.Tabview_4_Frame_rule = ctk.CTkFrame(
            self.Tabview_4_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_4_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_4_Frame_rule_build()
        
        # Frame：家常菜
        self.Tabview_4_Frame_ordinary = ctk.CTkFrame(
            self.Tabview_4_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_4_Frame_ordinary.grid(
            row=2, column=0,
            sticky="nsew"
        )
        self.Tabview_4_Frame_ordinary_build()
        
        # Frame：地方菜
        self.Tabview_4_Frame_local = ctk.CTkFrame(
            self.Tabview_4_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_4_Frame_local.grid(
            row=4, column=0,
            sticky="nsew"
        )
        self.Tabview_4_Frame_local_build()
        
    def Tabview_4_Frame_rule_build(self):
        """配置 self.Tabview_4_Frame_rule 的控件"""
        # 布局
        self.Tabview_4_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_4_Label = ctk.CTkLabel(
            self.Tabview_4_Frame_rule,
            height=1,
            text=TABVIEW_rules[4],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_4_Label.grid(
            row=1, column=1
        )
        
    def Tabview_4_Frame_ordinary_build(self):
        """配置 self.Tabview_4_Frame_ordinary 的控件"""
        # 布局
        self.Tabview_4_Frame_ordinary.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_ordinary.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_ordinary.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_ordinary.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_ordinary.grid_columnconfigure(1, weight=1)
        self.Tabview_4_Frame_ordinary.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“家常菜”、Switch：是否设上限
        self.Tabview_4_Frame_ordinary_Frame_1 = ctk.CTkFrame(
            self.Tabview_4_Frame_ordinary,
            fg_color="transparent"
        )
        self.Tabview_4_Frame_ordinary_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“家常菜”
        self.Tabview_4_Frame_ordinary_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_4_Frame_ordinary_Frame_1,
            height=1,
            text="家常菜",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_4_Frame_ordinary_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_4_Frame_ordinary_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_4_Frame_ordinary_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_4_Frame_ordinary_Frame_2_changeState,
        )
        self.Tabview_4_Frame_ordinary_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_4_Frame_ordinary_Frame_2 = ctk.CTkFrame(
            self.Tabview_4_Frame_ordinary,
            fg_color="#AFE6FF"
        )
        self.Tabview_4_Frame_ordinary_Frame_2_build()
        self.Tabview_4_Frame_ordinary_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_4_Frame_ordinary_Frame_2_build(self):
        """
        配置 self.Tabview_4_Frame_ordinary_Frame_2 的控件\n
        控件结构：
            self.Tabview_4_Frame_ordinary_Frame_2_all：列表
            [\n
                {（第 n 个字典代表第 n 级，从 1 开始！！！）
                    "level":级别名,
                    "frame":参数区框架,
                    "dishes":[
                        {
                            "name":菜名,
                            "Entry_min":最小值,
                            "Entry_max":最大值
                        }
                        ...
                    ]
                }
                ...
            ]
        """
        list0 = self.game["cooking"]["家常菜"]

        # 参数标签与输入框
        self.Tabview_4_Frame_ordinary_Frame_2_all = []
        for level, dishes in list0.items():  # 遍历所有级别
            temp_dict = {}  # 构造本级别的字典
            temp_dict["level"] = ctk.CTkLabel(
                self.Tabview_4_Frame_ordinary_Frame_2,
                height=1,
                text=f"{NUM_dict[level]}菜谱：",
                font=self.font_title_2
            )
            temp_dict["frame"] = ctk.CTkFrame(
                self.Tabview_4_Frame_ordinary_Frame_2,
                fg_color="transparent"
            )
            
            temp_list = []  # 构建本级别菜品列表
            for name, num in dishes.items():  # 遍历该级别的所有菜品
                temp_list.append(
                    {
                        "name":ctk.CTkLabel(
                            temp_dict["frame"],
                            height=1,
                            text=f"≤{name}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            temp_dict["dishes"] = temp_list
            
            self.Tabview_4_Frame_ordinary_Frame_2_all.append(temp_dict)
        
        set_object_2(
            self.Tabview_4_Frame_ordinary_Frame_2,
            [x["level"] for x in self.Tabview_4_Frame_ordinary_Frame_2_all],
            [x["frame"] for x in self.Tabview_4_Frame_ordinary_Frame_2_all],
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big,
            GRID_lineSpacing_small
        )
        for frame, products in zip(
            [x["frame"] for x in self.Tabview_4_Frame_ordinary_Frame_2_all],
            [x["dishes"] for x in self.Tabview_4_Frame_ordinary_Frame_2_all]
        ):
            set_object_1(
                frame,
                [x["Entry_min"] for x in products],
                [x["Entry_max"] for x in products],
                [x["name"] for x in products],
                GRID_column,
                0,
                GRID_lineSpacing_small
            )
        
        # 设定开关状态
        if self.game["_max_state"]["cooking"]["家常菜"] == False:
            self.Tabview_4_Frame_ordinary_Frame_1_Switch.toggle()
        
    def Tabview_4_Frame_ordinary_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_4_Frame_ordinary_Frame_1_Switch.get() == 0:
            # 禁用上限
            for level in self.Tabview_4_Frame_ordinary_Frame_2_all:
                for dish in level["dishes"]:
                    dish["Entry_max"].configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for level in self.Tabview_4_Frame_ordinary_Frame_2_all:
                for dish in level["dishes"]:
                    dish["Entry_max"].configure(state="normal", fg_color="#F9F9FA")
        
    def Tabview_4_Frame_local_build(self):
        """配置 self.Tabview_4_Frame_local 的控件"""
        # 布局
        self.Tabview_4_Frame_local.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_local.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_local.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_local.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_4_Frame_local.grid_columnconfigure(1, weight=1)
        self.Tabview_4_Frame_local.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Frame：Label：“家常菜”、Switch：是否设上限
        self.Tabview_4_Frame_local_Frame_1 = ctk.CTkFrame(
            self.Tabview_4_Frame_local,
            fg_color="transparent"
        )
        self.Tabview_4_Frame_local_Frame_1.grid(
            row=1, column=1
        )
        
        # Label：“家常菜”
        self.Tabview_4_Frame_local_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_4_Frame_local_Frame_1,
            height=1,
            text="地方菜",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_4_Frame_local_Frame_1_Label.grid(
            row=0, column=0
        )
        
        # Switch：是否设上限
        self.Tabview_4_Frame_local_Frame_1_Switch = ctk.CTkSwitch(
            self.Tabview_4_Frame_local_Frame_1,
            text="设置目标储量上限",
            onvalue=True,
            offvalue=False,
            variable=tk.BooleanVar(
                value=True
            ),
            command=self.Tabview_4_Frame_local_Frame_2_changeState,
        )
        self.Tabview_4_Frame_local_Frame_1_Switch.grid(
            row=0, column=1,
            padx=20
        )
        
        # Frame：参数设置区
        self.Tabview_4_Frame_local_Frame_2 = ctk.CTkFrame(
            self.Tabview_4_Frame_local,
            fg_color="#AFE6FF"
        )
        self.Tabview_4_Frame_local_Frame_2_build()
        self.Tabview_4_Frame_local_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_4_Frame_local_Frame_2_build(self):
        """
        配置 self.Tabview_4_Frame_local_Frame_2 的控件\n
        控件结构：
            self.Tabview_4_Frame_local_Frame_2_all：列表
            [\n
                {（第 n 个字典代表第 n 级，从 1 开始！！！）
                    "level":级别名,
                    "frame":参数区框架,
                    "dishes":[
                        {
                            "name":菜名,
                            "Entry_min":最小值,
                            "Entry_max":最大值
                        }
                        ...
                    ]
                }
                ...
            ]
        """
        list0 = self.game["cooking"]["地方菜"]

        # 参数标签与输入框
        self.Tabview_4_Frame_local_Frame_2_all = []
        for level, dishes in list0.items():  # 遍历所有级别
            temp_dict = {}  # 构造本级别的字典
            temp_dict["level"] = ctk.CTkLabel(
                self.Tabview_4_Frame_local_Frame_2,
                height=1,
                text=f"{level}菜：",
                font=self.font_title_2
            )
            temp_dict["frame"] = ctk.CTkFrame(
                self.Tabview_4_Frame_local_Frame_2,
                fg_color="transparent"
            )
            
            temp_list = []  # 构建本级别菜品列表
            for name, num in dishes.items():  # 遍历该级别的所有菜品
                temp_list.append(
                    {
                        "name":ctk.CTkLabel(
                            temp_dict["frame"],
                            height=1,
                            text=f"≤{name}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            temp_dict["dishes"] = temp_list
            
            self.Tabview_4_Frame_local_Frame_2_all.append(temp_dict)
        
        set_object_2(
            self.Tabview_4_Frame_local_Frame_2,
            [x["level"] for x in self.Tabview_4_Frame_local_Frame_2_all],
            [x["frame"] for x in self.Tabview_4_Frame_local_Frame_2_all],
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big,
            GRID_lineSpacing_small
        )
        for frame, products in zip(
            [x["frame"] for x in self.Tabview_4_Frame_local_Frame_2_all],
            [x["dishes"] for x in self.Tabview_4_Frame_local_Frame_2_all]
        ):
            set_object_1(
                frame,
                [x["Entry_min"] for x in products],
                [x["Entry_max"] for x in products],
                [x["name"] for x in products],
                GRID_column,
                0,
                GRID_lineSpacing_small
            )
        
        # 设定开关状态
        if self.game["_max_state"]["cooking"]["地方菜"] == False:
            self.Tabview_4_Frame_local_Frame_1_Switch.toggle()
        
    def Tabview_4_Frame_local_Frame_2_changeState(self):
        """响应上限开关"""
        if self.Tabview_4_Frame_local_Frame_1_Switch.get() == 0:
            # 禁用上限
            for level in self.Tabview_4_Frame_local_Frame_2_all:
                for dish in level["dishes"]:
                    dish["Entry_max"].configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for level in self.Tabview_4_Frame_local_Frame_2_all:
                for dish in level["dishes"]:
                    dish["Entry_max"].configure(state="normal", fg_color="#F9F9FA")
        
        

    def Tabview_5_build(self):
        """配置 self.Tabview_5 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_5.grid_rowconfigure(0, weight=1)
        self.Tabview_5.grid_columnconfigure(0, weight=1)
        self.Tabview_5_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_5,
            fg_color="transparent"
        )
        self.Tabview_5_ScrollabelFrame.pack(
            expand=True, fill="both"
        )

        # 布局
        self.Tabview_5_ScrollabelFrame.grid_rowconfigure(0, weight=1)
        self.Tabview_5_ScrollabelFrame.grid_rowconfigure(1, minsize=GRID_lineSpacing_big)
        self.Tabview_5_ScrollabelFrame.grid_rowconfigure(2, weight=1)
        self.Tabview_5_ScrollabelFrame.grid_columnconfigure(0, weight=1)

        # Frame：rule
        self.Tabview_5_Frame_rule = ctk.CTkFrame(
            self.Tabview_5_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_5_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_5_Frame_rule_build()
        
        # Frame：产物
        self.Tabview_5_Frame_flower = ctk.CTkFrame(
            self.Tabview_5_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_5_Frame_flower.grid(
            row=2, column=0,
            sticky="nsew"
        )
        self.Tabview_5_Frame_flower_build()
        
    def Tabview_5_Frame_rule_build(self):
        """配置 self.Tabview_5_Frame_rule 的控件"""
        # 布局
        self.Tabview_5_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_5_Label = ctk.CTkLabel(
            self.Tabview_5_Frame_rule,
            height=1,
            text=TABVIEW_rules[5],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_5_Label.grid(
            row=1, column=1
        )
        
    def Tabview_5_Frame_flower_build(self):
        """配置 self.Tabview_5_Frame_flower 的控件"""
        # 布局
        self.Tabview_5_Frame_flower.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_flower.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_flower.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_flower.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_flower.grid_columnconfigure(1, weight=1)
        self.Tabview_5_Frame_flower.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # Label：“花卉（收集情况）”
        self.Tabview_5_Frame_flower_Frame_1_Label = ctk.CTkLabel(
            self.Tabview_5_Frame_flower,
            height=1,
            text="花卉（收集情况）",
            justify="left",
            font=self.font_title_2
        )
        self.Tabview_5_Frame_flower_Frame_1_Label.grid(
            row=1, column=1
        )
        
        # Frame：状态显示区
        self.Tabview_5_Frame_flower_Frame_2 = ctk.CTkFrame(
            self.Tabview_5_Frame_flower,
            fg_color="#AFE6FF"
        )
        self.Tabview_5_Frame_flower_Frame_2_build()
        self.Tabview_5_Frame_flower_Frame_2.grid(
            row=3, column=1,
            sticky="nsew"
        )
        
    def Tabview_5_Frame_flower_Frame_2_build(self):
        """
        配置 self.Tabview_5_Frame_flower_Frame_2 的控件\n
        控件结构：
            self.Tabview_5_Frame_flower_Frame_2_all：列表
            [\n
                {
                    "frame":该种花的整体框架,
                    "name":花名,
                    "states":状态区，一个Label
                },
                ...
            ]
        """
        list0 = self.game["flower"]

        # 参数标签与输入框
        self.Tabview_5_Frame_flower_Frame_2_Label_kind = []
        self.Tabview_5_Frame_flower_Frame_2_Label_have = []
        self.Tabview_5_Frame_flower_Frame_2_Label_nope = []
        
        for kind, colors in list0.items():
            self.Tabview_5_Frame_flower_Frame_2_Label_kind.append(
                ctk.CTkLabel(
                    self.Tabview_5_Frame_flower_Frame_2,
                    height=1,
                    text=f"{kind}：",
                    font=self.font_title_2
                )
            )
            
            temp_color_1 = temp_color_2 = ""
            for color, state in colors.items():
                if state == True:
                    temp_color_1 += f"{color} "
                else:
                    temp_color_2 += f"{color} "
            if temp_color_1 == "": temp_color_1 = "- "
            if temp_color_2 == "": temp_color_2 = "- "
            
            self.Tabview_5_Frame_flower_Frame_2_Label_have.append(
                ctk.CTkLabel(
                    self.Tabview_5_Frame_flower_Frame_2,
                    height=1,
                    text=f"已解锁：{temp_color_1}",
                    text_color="green"
                )
            )
            self.Tabview_5_Frame_flower_Frame_2_Label_nope.append(
                ctk.CTkLabel(
                    self.Tabview_5_Frame_flower_Frame_2,
                    height=1,
                    text=f"未解锁：{temp_color_2}",
                    text_color="red"
                )
            )
        
        n = len(self.Tabview_5_Frame_flower_Frame_2_Label_kind)
        # 列布局
        self.Tabview_5_Frame_flower_Frame_2.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_5_Frame_flower_Frame_2.grid_columnconfigure(3, weight=1)
        self.Tabview_5_Frame_flower_Frame_2.grid_columnconfigure(4, minsize=GRID_lineSpacing_edge)
        # 行布局
        self.Tabview_5_Frame_flower_Frame_2.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        for i in range(4, n*4, 4):  # 不同花种的间隔
            self.Tabview_5_Frame_flower_Frame_2.grid_rowconfigure(i, minsize=GRID_lineSpacing_big)
        for i in range(2, n*4, 4):  # 同一花种内部的间隔
            self.Tabview_5_Frame_flower_Frame_2.grid_rowconfigure(i, minsize=GRID_lineSpacing_small)
        self.Tabview_5_Frame_flower_Frame_2.grid_rowconfigure(n*4, minsize=GRID_lineSpacing_edge)
        
        # grid
        count_r = 1
        for kind, have, nope in zip(
            self.Tabview_5_Frame_flower_Frame_2_Label_kind,
            self.Tabview_5_Frame_flower_Frame_2_Label_have,
            self.Tabview_5_Frame_flower_Frame_2_Label_nope
        ):
            kind.grid(
                row=count_r, column=1,
                sticky="w"
            )
            count_r += 2
            have.grid(
                row=count_r, column=2,
                sticky="w"
            )
            nope.grid(
                row=count_r, column=3,
                sticky="w",
                padx=GRID_lineSpacing_small
            )
            count_r += 2



    def Tabview_0_build(self):
        """配置 self.Tabview_0 的控件（此处隐含一层ScrollabelFrame）"""
        # ScrollabelFrame总的滚动窗口
        self.Tabview_0.grid_rowconfigure(0, weight=1)
        self.Tabview_0.grid_columnconfigure(0, weight=1)
        self.Tabview_0_ScrollabelFrame = ctk.CTkScrollableFrame(
            self.Tabview_0,
            fg_color="transparent"
        )
        self.Tabview_0_ScrollabelFrame.pack(
            expand=True, fill="both"
        )

        # 布局（列）
        self.Tabview_0_ScrollabelFrame.grid_columnconfigure(0, weight=1)

        # Frame：rule
        self.Tabview_0_Frame_rule = ctk.CTkFrame(
            self.Tabview_0_ScrollabelFrame,
            fg_color=COLOR_Tabview_Frame
        )
        self.Tabview_0_Frame_rule.grid(
            row=0, column=0,
            sticky="nsew"
        )
        self.Tabview_0_Frame_rule_build()
        
        # Frames：其他产物（一个动态生成的列表！）
        self.Tabview_0_others = []
        list0 = self.game["others"]
        for kindName in list0:
            self.Tabview_0_others.append(
                {
                    "frame_0":ctk.CTkFrame(
                        self.Tabview_0_ScrollabelFrame,
                        fg_color=COLOR_Tabview_Frame
                    )
                }
            )
        n = len(self.Tabview_0_others) + 1  # 加上 rule 框架
        # 布局（行）
        for i in range(0, n*2, 2):  # 放 Frame 的
            self.Tabview_0_ScrollabelFrame.grid_rowconfigure(i, weight=1)
        for i in range(1, n*2, 2):  # Frame 之间的间隔
            self.Tabview_0_ScrollabelFrame.grid_rowconfigure(i, minsize=GRID_lineSpacing_big)
        # 摆放 Frames
        count_r = 2
        for frame in [x["frame_0"] for x in self.Tabview_0_others]:
            frame.grid(
                row=count_r, column=0,
                sticky="nsew"
            )
            count_r += 2
        self.Tabview_0_Frame_others_build()
        
    def Tabview_0_Frame_rule_build(self):
        """配置 self.Tabview_0_Frame_rule 的控件"""
        # 布局
        self.Tabview_0_Frame_rule.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_0_Frame_rule.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
        self.Tabview_0_Frame_rule.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
        self.Tabview_0_Frame_rule.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)

        # Label:说明
        self.Tabview_0_Label = ctk.CTkLabel(
            self.Tabview_0_Frame_rule,
            height=1,
            text=TABVIEW_rules[0],
            justify="left",
            font=self.font_title_3
        )
        self.Tabview_0_Label.grid(
            row=1, column=1
        )
        
    def Tabview_0_Frame_others_build(self):
        """
        配置 self.Tabview_0_others 里每个大类 frame 的控件\n
        控件结构：
            Tabview_0_others：列表
            [\n
                {（每个字典代表一个大种类）
                    "frame_0"：灰色的模块框架,
                    "frame_1"：大类名和开关 的框架
                    "frameName"：大类名标签,
                    "switch"：上限开关,
                    "frame_2"：参数区框架
                },
                ...
            ]
        """
        # 布局
        for frame in [x["frame_0"] for x in self.Tabview_0_others]:
            frame.grid_rowconfigure(0, minsize=GRID_lineSpacing_edge)
            frame.grid_rowconfigure(2, minsize=GRID_lineSpacing_edge)
            frame.grid_rowconfigure(4, minsize=GRID_lineSpacing_edge)
            frame.grid_columnconfigure(0, minsize=GRID_lineSpacing_edge)
            frame.grid_columnconfigure(1, weight=1)
            frame.grid_columnconfigure(2, minsize=GRID_lineSpacing_edge)
        
        # 控件
        for name, kind in zip(
            self.game["others"],
            self.Tabview_0_others,
        ):
            # Frame：Label：“大类名”、Switch：是否设上限
            kind["frame_1"] = ctk.CTkFrame(
                kind["frame_0"],
                fg_color="transparent"
            )
            kind["frame_1"].grid(
                row=1, column=1
            )
            
            # Label：“大类名”
            kind["frameName"] = ctk.CTkLabel(
                kind["frame_1"],
                height=1,
                text=name,
                justify="left",
                font=self.font_title_2
            )
            kind["frameName"].grid(
                row=0, column=0
            )
            
            # Switch：是否设上限
            kind["switch"] = ctk.CTkSwitch(
                kind["frame_1"],
                text="设置目标储量上限",
                onvalue=True,
                offvalue=False,
                variable=tk.BooleanVar(
                    value=True
                ),
                command=lambda name=kind["frameName"].cget("text"): self.Tabview_0_Frame_others_Frame_2_changeState(name)
                # 利用 lambda 让 command 给回调函数传参（触发状态切换函数的大类名）
                # name=kind["frameName"].cget("text") 是“默认参数”写法，
                #     可以避免触发 command 时 kind 恒为循环结束的值
            )
            kind["switch"].grid(
                row=0, column=1,
                padx=20
            )
            
            # Frame：参数设置区
            kind["frame_2"] = ctk.CTkFrame(
                kind["frame_0"],
                fg_color="#AFE6FF"
            )
            kind["frame_2"].grid(
                row=3, column=1,
                sticky="nsew"
            )
        
        # 调用所有大类的 Frame_2 配置函数（暂时写死，添加新大类时需手动修改）
        self.Tabview_0_Frame_others_trees_Frame_2_build()
        self.Tabview_0_Frame_others_breeding_Frame_2_build()
        
    def Tabview_0_Frame_others_trees_Frame_2_build(self):
        """配置 self.Tabview_0_others 里“林木类”的 Frame_2 的控件"""
        for x in self.Tabview_0_others:
            if x["frameName"].cget("text") == "林木类":
                master = x["frame_2"]
                break

        list0 = self.game["others"]["林木类"]
        
        # 参数标签与输入框
        self.Tabview_0_Frame_others_trees_Frame_2_Labels = []
        self.Tabview_0_Frame_others_trees_Frame_2_Entries_min = []
        self.Tabview_0_Frame_others_trees_Frame_2_Entries_max = []
        for name, num in list0.items():
            """遍历所有物品，创建对应控件"""
            self.Tabview_0_Frame_others_trees_Frame_2_Labels.append(
                ctk.CTkLabel(
                    master,
                    height=1,
                    text=f"≤{name}≤"
                )
            )
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_min.append(
                ctk.CTkEntry(
                    master,
                    placeholder_text=str(num[0]),
                    width=40
                )
            )
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_max.append(
                ctk.CTkEntry(
                    master,
                    placeholder_text=str(num[1]),
                    width=40
                )
            )
        
        set_object_1(
            master,
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_min,
            self.Tabview_0_Frame_others_trees_Frame_2_Entries_max,
            self.Tabview_0_Frame_others_trees_Frame_2_Labels,
            GRID_column,
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big
        )
        
        # 设定开关状态
        if self.game["_max_state"]["others"]["林木类"] == False:
            for x in self.Tabview_0_others:
                if x["frameName"].cget("text") == "林木类":
                    master = x["switch"]
                    break
            master.toggle()
        
    def Tabview_0_Frame_others_breeding_Frame_2_build(self):
        """
        配置 self.Tabview_0_others 里“养殖类”的 Frame_2 的控件\n
        控件结构：
            self.Tabview_0_Frame_others_breeding_Frame_2_all：列表
            [\n
                {
                    "place"：养殖地点名，Label,
                    "frame"：参数区框架,
                    "products":[
                        {
                            "name"：产出物名,
                            "Entry_min"：最小值,
                            "Entry_max"：最大值
                        },
                        ...
                    ]
                },
                ...
            ]
        """
        for x in self.Tabview_0_others:
            if x["frameName"].cget("text") == "养殖类":
                master = x["frame_2"]
                break

        list0 = self.game["others"]["养殖类"]
        
        self.Tabview_0_Frame_others_breeding_Frame_2_all = []
        
        # 参数标签与输入框
        for place, objects in list0.items():
            temp_dict = {}  # 构造养殖地点字典
            temp_dict["place"] = ctk.CTkLabel(
                master,
                height=1,
                text=f"{place}：",
                font=self.font_title_2
            )
            temp_dict["frame"] = ctk.CTkFrame(
                master,
                fg_color="transparent"
            )

            temp_list = []  # 构造该养殖地点产物列表
            for name, num in objects.items():
                temp_list.append(
                    {
                        "name":ctk.CTkLabel(
                            temp_dict["frame"],
                            height=1,
                            text=f"≤{name}≤"
                        ),
                        "Entry_min":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[0]),
                            width=40
                        ),
                        "Entry_max":ctk.CTkEntry(
                            temp_dict["frame"],
                            placeholder_text=str(num[1]),
                            width=40
                        )
                    }
                )
            temp_dict["products"] = temp_list

            self.Tabview_0_Frame_others_breeding_Frame_2_all.append(temp_dict)
            
        set_object_2(
            master,
            [x["place"] for x in self.Tabview_0_Frame_others_breeding_Frame_2_all],
            [x["frame"] for x in self.Tabview_0_Frame_others_breeding_Frame_2_all],
            GRID_lineSpacing_edge,
            GRID_lineSpacing_big,
            GRID_lineSpacing_small
        )
        for frame, products in zip(
            [x["frame"] for x in self.Tabview_0_Frame_others_breeding_Frame_2_all],
            [x["products"] for x in self.Tabview_0_Frame_others_breeding_Frame_2_all]
        ):
            set_object_1(
                frame,
                [x["Entry_min"] for x in products],
                [x["Entry_max"] for x in products],
                [x["name"] for x in products],
                GRID_column,
                0,
                GRID_lineSpacing_big
            )
        
        # 设定开关状态
        if self.game["_max_state"]["others"]["养殖类"] == False:
            for x in self.Tabview_0_others:
                if x["frameName"].cget("text") == "养殖类":
                    master = x["switch"]
                    break
            master.toggle()

    def Tabview_0_Frame_others_Frame_2_changeState(self, name):
        """响应上限开关，调整相应大类的上限状态"""
        kind = next((x for x in self.Tabview_0_others if x["frameName"].cget("text") == name))
            # kind 为相应大类的控件字典
        Entries
        # 找到对应的最大值 entry 列表
        if name == "林木类":
            entries = self.Tabview_0_Frame_others_trees_Frame_2_Entries_max
        elif name == "养殖类":
            temp_list = []
            for place in self.Tabview_0_Frame_others_breeding_Frame_2_all:
                for product in place["products"]:
                    temp_list.append(product["Entry_max"])
            entries = temp_list
        
        if kind["switch"].get() == 0:
            # 禁用上限
            for entry in entries:
                entry.configure(state="disabled", fg_color="#979DA2")
        else:
            # 启用上限
            for entry in entries:
                entry.configure(state="normal", fg_color="#F9F9FA")


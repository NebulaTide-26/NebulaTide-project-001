import tkinter as tk
import customtkinter as ctk

"""
关于库customtkinter：（基于python标准库tkinter的扩展）
功能文档：https://customtkinter.tomschimansky.com/documentation/

基础知识：
像素数 = (实际厘米数 / 2.54) * DPI


1. 基本的类 及 相应方法：
    0. 类目录：
        1. ctk.CTk：用来创建窗口
        2. CTkInputDialog：输入对话框（弹窗）
        3. CTkToplevel：新窗口

        4. ctk.CTkButton：按钮
        5. ctk.CTkCheckBox：复选框，方形按钮，可多选
        6. ctk.CTkComboBox：下拉选择框（也可手动输入）
        7. ctk.CTkEntry：单行输入框
        8. ctk.CTkFrame：容器框架，用来承载其他控件
        9. ctk.CTkLabel：标签
        10. ctk.CTkOptionMenu：选项菜单（只能选）
        11. ctk.CTkProgressBar：进度条
        12. ctk.CTkRadioButton：单选按钮，互斥的圆形按钮，只能选一个
        13. ctk.CTkScrollableFrame：自带滚动条的增强版CTkFrame
        14. ctk.CTkScrollbar：独立的滚动条（很少用）
        15. ctk.CTkSegmentedButton：分段按钮
        16. ctk.CTkSlider：滑块
        17. ctk.CTkSwitch：开关（类似于CTkCheckBox）
        18. ctk.CTkTabview：标签页形式的增强版CTkFrame
        19. ctk.CTkTextbox：多行文本框

    1. 通用的类方法：
        1. x.configure(text="new text")：单独修改某个属性
        2. x.cget("text")：返回某个属性的当前值
        3. x.destroy()：销毁当前窗口/控件（同时销毁附属于当前实例上的其他控件）
        4. x.wait_window(dialog)：等待窗口/控件 dialog 被销毁后，再继续执行代码
        5. x.winfo_exists()：返回True/False，代表窗口/控件是/否还没被销毁
        6. （窗口）x.overrideredirect(True)：是否去除所有“装饰”（标题栏、按钮等）
        7. x.bind(sequence, command, add)：绑定事件
            sequence：【str】
                鼠标事件或键盘事件，默认为None
                    鼠标：<Button-1>左键单击、<Button-3>右键单击、<Double-Button-1>左键双击、<Enter>指针进入控件、<Leave>指针离开控件、...
                    键盘：<Key>按下任意键、<KeyRelease>释放任意键、<Control-c> Ctrl+C组合键、<Key-n>小写n、<Key-N>大写N、...
            command：【function】
                检测到事件后，执行这个函数，同时会向command传递一个参数event：
                    event.x、event.y：【int】鼠标相对于当前对象的x、y坐标
                    event.x_root、event.y_root：【int】鼠标相对于整个屏幕的x、y坐标
                    event.widget：【object】触发事件的实例对象
                    event.num：【int】鼠标按键编号（1=左键，2=中键，3=右键）
                    event.keysym：【str】键盘按键符号名称
                    event.char：【str】键盘按键对应的实际字符
                    event.keycode：【int】按键的底层扫描码
                    event.state：【int】修饰键状态
            add：【str】
                绑定方式（None（默认）/"+"，对应替换掉所有之前的/追加）
            注：
                1. 需先采用x.focus_set()，让该控件获取键盘焦点，键盘事件方能生效
                    （若抢夺焦点失败，可先加个 10ms 延迟，有奇效）
                2. 发生（键盘）事件时，事件信息会沿 焦点控件-...-窗口 树向上传播，直到被绑定了事件的对象截胡
           x.unbind(sequence, funcid=None)：解除事件绑定
            funcid：.bind方法的返回值，不写则默认解绑所有事件
        
    2. ctk.CTk：用来创建窗口（应只有一个实例）
        1. 实例化：x = CTK(fg_color)
            fg_color：【str/tuple】
                窗口背景色（颜色名称/16进制字符串/元组(浅模式, 深模式)）
        2. x.title("标题内容")：改标题
        3. x.geometry("axb")：【str】设定 宽*高
        4. x.minsize（宽度，高度）：【int】设定最小窗口大小
           x.maxsize（宽度，高度）：【int】设定最大窗口大小
           x.resizable（False, False）：【bool】可否进行缩放（宽、高）
        5. x.after(milliseconds, function)：将在...毫秒后执行函数function
        6. x.withdraw()：隐藏窗口
        7. x.iconify()：最小化
           x.deiconify()：逆最小化
        8. x.state(new_state)：【str】
            设定“窗口状态”（"normal"/"iconic"/"withdrawn"/"zoomed"，不传参数则返回当前状态（字符串））
                "normal"：正常
                "iconic"：最小化
                "withdrawn"：隐藏
                "zoomed"：最大化
        9. x.attributes("模式", 值)：设置/获取窗口底层属性
            "-alpha"：设置窗口透明度（0~1）
            "-topmost"：是否置顶显示（True/False）
            "-fullscreen"：窗口是否全屏（True/False，按ESC可退出）
            "-disabled"：窗口是否被禁用，无法交互（True/False）
            "-transparentcolor"：窗口内所有的该颜色将设为透明
            注：不传值，则返回当前对应属性值
        10. x.protocol("WM_DELETE_WINDOW", function)：替换手动关闭窗口
            点击X后，将关闭窗口替换为执行函数function
        11. x.mainloop()：让窗口保持显示（包括其他窗口、控件等）
        12. x.winfo_fpixels('1i')：获取当前系统DPI
        
    3. CTkInputDialog：输入对话框（弹窗）
        暂略
    
    4. CTkToplevel：新窗口
        1. 实例化：x = CTKToplevel(master, ...)
            fg_color：【str/tuple】
                窗口背景色（颜色名称/16进制字符串/元组(浅模式, 深模式)）
            master：【容器对象】
                父容器（CTk、CTkFrame、CTkScrollableFrame、CTkToplevel、CTkTabview 的实例）
        2. CTk的所有方法
        3. x.transient(root)：【容器对象】为新窗口设定上级窗口root
            （此时：此窗口和上级窗口共用任务栏图标，同时显示/最小化）
            注：子窗口不会随上机窗口关闭而自动关闭
        4. x.grab_set()：设定该新窗口未关闭时，其上级窗口无法被点击（必须提前调用x.transient）
           x.grab_release()：解除上述设定
        5. x.protocol("WM_DELETE_WINDOW", function)：替换手动关闭窗口
            点击X后，将关闭窗口替换为执行函数function
    
    5. ctk.CTkButton：按钮
        1. 实例化：x = ctk.CTkButton(master, ...)
            anchor：【str】
                图像、文本的对齐方式（"n"/"ne"/"e"/"se"/"s"/"sw"/"w"/"nw"/"center"（居中，默认））
            border_spacing：【int】
                文本、图片、边框的间距（默认=2）
            border_width：【int】
                边框宽度
            command：【function】
                回调函数，点击按钮后调用
            compound：【str】
                图片相对于文字的位置("top"/"left"/"bottom"/"right")
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            image：【ctk.CTkImage】
                图片（必须传入CTkImage的实例）
            master：【容器对象】
                父容器
            state：【str】
                状态（"normal"/"disabled"）
            text：【str】
                文本
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                fg_color：底色（也可是透明"transparent"）
                hover_color：悬停底色
                text_color：文本颜色
                text_color_disabled：禁用时的文本颜色
        2. x._clicked()：模拟被点击
        
    6. ctk.CTkCheckBox：复选框，方形按钮，可多选
        1. 实例化：x = ctk.CTkCheckBox(master, ...)
            border_width：【int】
                边框宽度
            checkbox_width、checkbox_height：【int】
                复选框宽、高
            command：【function】
                回调函数，用户手动改变复选框状态时调用
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            master：【容器对象】
                父容器
            offvalue：【str/int/float/bool】（要和variable类型匹配）
                被取消选中时，variable的值
            onvalue：【str/int/float/bool】（要和variable类型匹配）
                被选中时，variable的值
            state：【str】
                状态（"normal"/"disabled"）
            text：【str】
                文本
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            variable：【tk.StringVar/tk.IntVar/tk.DoubleVar/tk.BooleanVar】
                存储复选框的当前值
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                hover_color：悬停底色
                select_color：被选中时，√的颜色
                text_color：文本颜色
                text_color_disabled：禁用时的文本颜色
                
        2. x.get()：返回复选框是否被勾选（1/0）
        3. x.select()：将复选框设为选中状态
           x.deselect()：将复选框设为未选中状态
           注：均不触发回调函数
        4. x.toggle()：改变复选框状态
            注：这个函数会触发回调函数！！！
        
    7. ctk.CTkComboBox：下拉选择框（也可手动输入）
        1. 实例化：x = ctk.CTkComboBox(master, ...)
            border_width：【int】
                边框宽度
            command：【function】
                回调函数，用户手动从下拉列表中选择一项时调用
            corner_radius：【int】
                角半径
            dropdown_font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述下拉菜单选项列表字体字号等
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            justify：【str】
                控制多行文本时的对齐方式（"left"（默认）/"center"/"right"）
            master：【容器对象】
                父容器
            state：【str】
                状态（"normal"/"disabled"/"readonly"（只读））
                （此处，只读状态=只能从下拉菜单里选/复制输入框内容）
            values：【list]（字符串列表）
                下拉菜单的所有选项
            variable：【tk.StringVar】（其余三种不行！！！）
                存储选择框的当前值
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：输入框边框颜色
                button_color：右侧下拉按钮底色
                    （下拉按钮箭头颜色和 text_color 相同）
                button_hover_color：鼠标悬停时，右侧下拉按钮颜色
                dropdown_fg_color：下拉菜单底色
                dropdown_hover_color：鼠标悬停时，（单个选项的）底色
                dropdown_text_color：下拉菜单文本颜色
                fg_color：输入框底色（也可是透明"transparent"）
                text_color：输入框文本颜色
                text_color_disabled：禁用时的输入框文本颜色
        2. x.set(string)：修改输入框里的文本（不必须是下拉菜单的某一条）
        3. x.get()：返回输入框里的字符串
    
    8. ctk.CTkEntry：单行输入框
        1. 实例化：x = ctk.CTkEntry(master, ...)
            border_width：【int】
                边框宽度
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            master：【容器对象】
                父容器
            placeholder_text：【str】
                输入框为空时的默认文本
            show：【str】
                密码模式（"*" 输入的字符会显示为*）
            state：【str】
                状态（"normal"/"disabled"/"readonly"（只读））
                （只读状态下可以选中复制，不可编辑）
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                text_color：文本颜色
                placeholder_text_color：输入框为空时的默认文本的颜色
        2. x.get()：返回输入框里的字符串
        3. x.insert(index, string)：在 index 位置之前插入字符串 string
        4. x.delete(first, last=None)：删除从 first 到 last 之前（不包括 last）的字符
            （不写last，默认为None，仅删除first位置字符）
        5. x.focus()：让这个输入框获得键盘焦点（闪烁光标）
        6. x.icursor(index)：【int】将光标移到 index 位置之前
        7. x.select_range(start_index, end_index)：选中从 start 到 end 之间的文本（不包含 end）
           x.select_clear()：取消选中
        8. 暂缓学习：x.index(index)、x.xview_scroll(number, what)
        注：常用 index 参数：tk.END（末尾）、tk.INSERT（当前光标位置）、tk.SEL_FIRST和tk.SEL_LAST（当前选中文本的起点和终点）
                            "insert-1c"（光标前一个字符）

    9. ctk.CTkFrame：容器框架，用来承载其他控件
        1. 实例化：x = ctk.CTkFrame(master, ...)
            border_width：【int】
                边框线条宽度
            master：【容器对象】
                父容器
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                fg_color：底色（也可是透明"transparent"）
                border_color：边框颜色

    10. ctk.CTkLabel：标签
        1. 实例化：x = ctk.CTkButton(master, ...)
            anchor：【str】
                图像、文本的对齐方式（"n"/"ne"/"e"/"se"/"s"/"sw"/"w"/"nw"/"center"（居中，默认））
            compound：【str】
                图片相对于文字的位置("top"/"left"/"bottom"/"right")
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            justify：【str】
                控制多行文本时的对齐方式（"left"/"center"（默认）/"right"）
            master：【容器对象】
                父容器
            padx/pady：【int】
                文字与边框的内边距（默认为1）
            text：【str】
                文本
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                fg_color：底色（也可是透明"transparent"）
                text_color：文本颜色

    11. ctk.CTkOptionMenu：选项菜单（只能选）
        暂略
        
    12. ctk.CTkProgressBar：进度条
        1. 实例化：x = ctk.CTkProgressBar(master, ...)
            border_width：【int】
                边框线条宽度
            corner_radius：【int】
                角半径
            determinate_speed：【float】
                确定模式下，进度条从0到1增长的速度（默认为1）
            indeterminate_speed：【float】
                不确定模式下，进度条来回摆动的速度（默认为1）
            master：【容器对象】
                父容器
            mode：【str】
                进度条的工作模式
                "determinate"（默认）：确定模式，从0~1扫描
                "indeterminate"：不确定模式，进度条会来回震荡，代表“正在工作中”
            orientation：【str】
                进度条方向（"horizontal"（默认）/"vertical"，对应水平/垂直）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                progress_color：进度条颜色
        2. x.set(value)：设定精确进度值（0~1）
        3. x.get()：返回当前进度值
        4. x.start()：启动自动动画
            （确定模式下为反复扫描，不确定模式下为来回振荡）
        5. x.stop()：停止自动动画
        6. x.step()：在确定模式下，往前进行一个步长
            （步长为 determinate_speed 的值；indeterminate 模式下x.step无效）


    13. ctk.CTkRadioButton：单选按钮，互斥的圆形按钮，只能选一个
        1. 实例化：x = ctk.CTkRadioButton(master, ...)
            border_width_checked：【int】
                按钮被选中时按钮的边框宽度
            border_width_unchecked：【int】
                按钮未被选中时按钮的边框宽度
            command：【function】
                回调函数，用户手动改变选中项时调用
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            master：【容器对象】
                父容器
            radiobutton_width、radiobutton_height：【int】
                按键的宽、高
            state：【str】
                状态（"normal"/"disabled"）
            text：【str】
                文本
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            value：【str/int/float/bool】（要和variable类型匹配）
                当前按钮被选中时，将variable设为此值
            variable：【tk.StringVar/tk.IntVar/tk.DoubleVar/tk.BooleanVar】
                存储当前选中的单选按钮的值
            注：通过多个CTkRadioButton实例共用一个variable变量，方可构成一组“选项”
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                hover_color：悬停底色
                text_color：文本颜色
                text_color_disabled：禁用时的文本颜色
        2. x.select()：选中按钮
            （触发选项联动）
           x.deselect()：将按钮设为未选中状态
            （不修改variable，即不触发联动，会破坏显示与数据的统一性！！！
                若想清空所有选项，建议手动把variable的变量置空）
            注：均不触发回调函数
        3. x.invoke()：模拟用户点击（当然会触发回调函数和选项联动）

    14. ctk.CTkScrollableFrame：自带滚动条的增强版CTkFrame（还自带一个标题标签）
        1. 实例化：x = ctk.CTkScrollableFrame(master, ...)
            border_width：【int】
                边框线条宽度
            corner_radius：【int】
                角半径
            label_anchor：【str】
                标题标签文本的对齐方式（"n"/"ne"/"e"/"se"/"s"/"sw"/"w"/"nw"/"center"（居中，默认））
            label_font：【tuple/ctk.CTkFont】
                标题标签的字体字号
            label_text：【str】
                标题标签的内容
            master：【容器对象】
                父容器
            orientation：【str】
                框架的滚动方向（"vertical"（默认）/"horizontal"/"both"，对应垂直/水平/双向）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                label_fg_color：标题标签的背景色
                label_text_color：标签文本颜色
                scrollbar_button_color：滚动条滑块颜色
                scrollbar_button_hover_color：鼠标悬停时，滚动条滑块颜色
                scrollbar_fg_color：滚动条滑轨颜色

    15. ctk.CTkScrollbar：独立的滚动条（很少用）
        1. 实例化：x = ctk.CTkScrollbar(master, ...)
            border_spacing：
                滚动条滑块与滑槽的间距
            command：【function】
                回调函数，用户拖拽滚动条时调用
            corner_radius：【int】
                角半径
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            master：【容器对象】
                父容器
            minimum_pixel_length：
                滚动条滑块最小长度
            orientation：【str】
                滚动条方向（"horizontal"/"vertical"（默认），对应水平/垂直）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                button_color：滚动条滑块颜色
                button_hover_color：鼠标悬停时，滚动条滑块颜色
                fg_color：底色（也可是透明"transparent"）
        2. x.get()：返回元组 (start_value, end_value)
            start_value：滑块顶部/左侧位置占整个滑槽的比例
            end_value：滑块底部/右侧位置占整个滑槽的比例
        3. x.set(start_value, end_value)：编程移动滚动条滑块
    
    16. ctk.CTkSegmentedButton：分段按钮（水平的）
        1. 实例化：x = ctk.CTkSegmentedButton(master, ...)
            border_width：【int】
                边框线条宽度
            command：【function】
                回调函数，用户手动改变选中项时调用（将当前选中的按钮的值作为参数传递）
            corner_radius：【int】
                角半径
            dynamic_resizing：【bool】
                是否自动调整每个按钮的宽度（若False的，将通过 width 自动分配每个按钮的宽度，文本过长将显示不全）
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            master：【容器对象】
                父容器
            state：【str】
                状态（"normal"/"disabled"）
            values：【list】（字符串列表）
                按钮文本；当前按钮被选中时，将variable设为此值
            variable：【tk.StringVar】
                存储当前选中的按钮的值
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                fg_color：底色（也可是透明"transparent"）
                selected_color：被选中的按钮背景色
                selected_hover_color：鼠标悬停时，被选中的按钮背景色
                text_color：文本颜色
                text_color_disabled：禁用时的文本颜色
                unselected_color：未被选中的按钮背景色
                unselected_hover_color：鼠标悬停时，未被选中的按钮背景色
        2. x.set(value)：编程选中某个按钮（value必须是values的一项）
        3. x.get()：返回当前选中按钮的字符串
        4. x.insert(index, value)：在索引 index 位置插入新按钮（不要与现有按钮重名）
        5. x.move(new_index, value)：将值为 value 的按钮移动到 new_index 处
        6. x.delete(value)：删除值为 value 的按钮
            （若被选的按钮被删除，会把 variable 置为空串）
        
    17. ctk.CTkSlider：滑块
        1. 实例化：x = ctk.CTkSlider(master, ...)
            border_width：【int】
                边框线条宽度
            button_length：【int】
                滑块按钮圆点的直径
            command：【function】
                回调函数，用户手动改变滑块位置时调用
            from_：【float】
                滑块的最小值
            hover：【bool】
                True（默认）/False，启用/禁用悬停效果
            master：【容器对象】
                父容器
            number_of_steps：【int】（>=0）
                滑块可以停靠的位置数
                （=0 代表连续滑动，>0 代表“停靠点把滑动条分成 number_of_steps 段）
            orientation：【str】
                滑块的方向（"horizontal"（默认）/"vertical"，对应水平/垂直）
            state：【str】
                状态（"normal"/"disabled"）
            to：【float】
                滑块的最大值
            variable：【tk.IntVar/tk.DoubleVar】
                存储当前滑块值
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                button_color：滑块按钮底色
                button_hover_color：鼠标悬停时，滑块按钮底色
                fg_color：底色（也可是透明"transparent"）
                progress_color：滑动条颜色
        2. x.set(value)：编程设定滑块值（value∈[from_, to]）
            （若value不是有效停靠点，会自动挪到最近的有效位置）
        3. x.get()：返回滑块当前值
    
    18. ctk.CTkSwitch：开关（类似于CTkCheckBox）
        1. 实例化：x = ctk.CTkSwitch(master, ...)
            border_width：【int】
                边框线条宽度
            command：【function】
                回调函数，用户手动改变开关状态时调用
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            master：【容器对象】
                父容器
            offvalue：【str/int/float/bool】（与variable对应）
                开关“关”时，存入 variable 的值
            onvalue：【str/int/float/bool】（与variable对应）
                开关“开”时，存入 variable 的值
            state：【str】
                状态（"normal"/"disabled"）
            switch_width、switch_height：【int】
                开关滑块的宽、高
            text：【str】
                文本
            textvariable：【tk.StringVar】
                自动变更文本（必须传入tk.StringVar的实例）
            variable：【tk.StringVar/tk.IntVar/tk.DoubleVar/tk.BooleanVar】
                存储当前开关状态值
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                button_color：开关按钮颜色
                button_hover_color：鼠标悬停时，开关按钮颜色
                fg_color：底色（也可是透明"transparent"）
                hover_color：悬停底色
                progress_color：开启时的开关槽颜色
                text_color：文本颜色
        2. x.get()：返回当前开关状态（0或1）
        3. x.select()：编程打开开关
        4. x.deselect()：编程关闭开关
        5. x.toggle()：模拟手动拨动开关
    
    19. ctk.CTkTabview：标签页形式的增强版CTkFrame（标签栏本质上是一个 CTkSegmentedButton 分段按钮）
        1. 实例化：x = ctk.CTkTabview(master, ...)
            anchor：【str】
                标签按钮上文本的对齐方式（"n"/"ne"/"e"/"se"/"s"/"sw"/"w"/"nw"/"center"（居中，默认））
            border_width：【int】
                边框线条宽度
            command：【function】
                回调函数，用户手动切换标签页时调用（函数需要接受一个字符串参数（新被选中标签页的名称））
            corner_radius：【int】
                角半径
            master：【容器对象】
                父容器
            state：【str】
                状态（"normal"/"disabled"）
            width、height：【int】
                宽、高
            颜色：【str/tuple】颜色名称/16进制字符串/元组(浅模式, 深模式)
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                segmented_button_fg_color：标签栏整体底色
                segmented_button_selected_color：被选中的标签按钮背景色
                segmented_button_selected_hover_color：鼠标悬停在被选中标签按钮上时，其背景色
                segmented_button_unselected_color：：未被选中的标签按钮背景色
                segmented_button_unselected_hover_color：鼠标悬停在未被选中标签按钮上时，其背景色
                text_color：文本颜色
                text_color_disabled：禁用时的文本颜色
        2. x.add("新标签页名")：添加一个新标签页，返回对应的 CTkFrame 实例
            （标签页名必须唯一）
        3. x.set("标签页名")：切换到指定标签页
        4. x.tab("标签页名")：返回标签页名对应的 CTkFrame 实例
        5. x.get()：获取当前正在显示的标签页名
        6. x.delete("标签页名")：删除标签页（其内部所有控件将被销毁）
        7. x.rename(old_name, new_name)：重命名标签页
        8. x.insert(index, "新标签页名")：在指定位置插入新标签页
        9. x.index("标签页名")：获取标签页的序号
        10. x.move(new_index, "标签页名")：移动标签页到 new_index 处
        注：index：从0开始，对应从左到右的标签页
    
    20. ctk.CTkTextbox：多行文本框
        1. 实例化：x = ctk.CTkTextbox(master, ...)
            activate_scrollbars：【bool】
                滚动条是否在需要时自动显示（True/False，设为False相当于滚动条永远不可见）
            border_spacing：【int】
                文本、边框的间距（默认=3）
            border_width：【int】
                边框宽度
            corner_radius：【int】
                角半径
            font：【tuple/ctk.CTkFont】
                元组 (font_name, size) 或 ctk.CTkFont 实例，描述字体字号等
            master：【容器对象】
                父容器
            state：【str】
                状态（"normal"/"disabled"）
            width、height：【int】
                宽、高
            wrap：【str】
                显示时的换行方式
                "word"：在单词的边界处换行
                "char"（默认）：可以截断单词
                "none"：不换行
            颜色：【颜色名称/16进制字符串/元组(浅模式, 深模式)】
                border_color：边框颜色
                fg_color：底色（也可是透明"transparent"）
                scrollbar_button_color：滚动条滑块颜色
                scrollbar_button_hover_color：鼠标悬停时，滑动条颜色
                text_color：文本颜色
        2. x.insert(index, text, tags=None)：在 index 位置之前插入字符串 string
            index：【str】
                这里不是数字，而是"x.y"的形式，代表第x行第y索引之前
                注：常用index参数：tk.END（末尾）、tk.INSERT（当前光标位置）、tk.SEL_FIRST和tk.SEL_LAST（当前选中文本的起点和终点）
                    "insert-1c"（光标前一个字符）
            tags：【tuple】
                标签，如("red_text",)
                （每个 str 是一个标签，多个标签的样式叠加生效）
        3. x.tag_config(tags, ...)：配置标签样式
            bgstipple：【str】
                背景位图（很少用）
            foreground、background：【str/tuple】
                文字、背景的颜色
            justify：【str】
                对齐方式（"left"（默认）/"center"/"right"）
            lmargin1：【int】
                首行缩进值
            lmargin2：【int】
                其余行缩进值
            offset：【int】
                向上/下偏移（对应正/负数）
            overstrike：【bool】
                删除线
            underline：【bool】
                下划线
            wrap：
                换行方式，同CTkTextbox
           x.tag_bind(tags, sequence, function)：给标签绑定事件
        4. x.delete(index1, index2)：删除从 first 到 last（不含）之前的字符
            （若不写last，默认为None，仅删除first位置字符）
        5. x.get(index1, index2=None)：【str】返回从 index1 到 index2（不含）之前的文本内容
        6. x.focus_set()：让这个输入框获得键盘焦点（闪烁光标）
    
    21. ctk.CTkFont：文本格式
        1. 实例化：x = ctk.CTkFont(...)
            family：【str】
                字体名称
            size：【int】
                字体大小
            weight：【str】
                字体粗细（"normal"/"bold"，对应常规/加粗）
            slant：【str】
                字体倾斜（"roman"/"italic"，对应常规/斜体）
                    ：【bool】
                有无下划线
            overstrike：【bool】
                有无删除线
        2. x.measure(text)：
                返回当前字体格式下，字符串text将占多少像素长度
        3. x.metrics(option)：返回当前字体的性能数据
            "ascent"：从基线到字符可能最高点的像素数
            "descent"：从基线到字符可能最低点的像素数
            "linespace"：行高，通常等于 "ascent""descent" 之和
            "fixed"：是否为等宽字体（对应 1/0）

2. 全局设定：
    1. 外观模式：system（默认）、light、dark
        ctk.set_appearance_mode("system")
    2. 颜色主题：blue（默认）、dark-blue、green 或 导入json文件
        ctk.set_default_color_theme("blue")
        customtkinter.set_default_color_theme("path/DIY_theme.json")

3. 布局管理器：
    1. x0.pack(...)：按添加顺序排列
        expand：【bool】
            是否抢占多余空间（True/False）
        fill：【str】
            控件是否拉伸占满其空间
            （"none"（默认）/"x"/"y"/"both"，对应不拉伸/横向/纵向/双向填满）
        padx、pady：【int】
            x、y轴方向上距离边框和其他控件的空白大小
        side：【str】
            相对于原有控件的位置（"top"（默认）/"bottom"/"left"/"right"，对应上/下/左/右）
    2. x0.grid(...)：网格排列
        ipadx、ipady：【int】
            x、y轴方向上控件内部内容与边框的距离（可撑大控件本身）
        padx、pady：【int】
            x、y轴方向上与单元格边界的距离
        rowspan、columnspan：【int】
            横跨多行/多列（n，对应让控件向右/向下跨越 n 行/列）
        row、column：【int】
            行列索引，从0开始
        sticky：【str】
            对齐方式（空串（默认）/"n"/"s"/"w"/"e"/"ns"/"we"/"nsew"，对应在网格里居中/上/下/左/右/上下填满/左右填满/填满）
        注：
            1. 若要某一行/列随窗口拉伸，需要配置父容器的“权重”：（root 为控件所在窗口）
                root.grid_rowconfigure(t, weight=1, minsize=50)：
                    第 t 行，weight>0 时参与空间分配，minsize 为最小大小
                root.grid_columnconfigure(t, weight=1)：同上
                注：有多段空白时，按照权重成比例分配
            2. 在同一父容器中，pack和grid不可同时混用
    3. x0.place(...)：绝对定位
        anchor：【str】
            定位锚点，决定坐标是控件的哪个点
            （"center"/"n"/"nw"（默认）/"w"/"sw"/"s"/"se"/"e"/"ne"，对应中心/上/左上/左/左下/下/右下/右/右上）
        relx、rely：
            相对于父容器尺寸的比例位置
        x、y：【int】
            绝对坐标，相对于父容器左上角的像素差（正方向：x向右，y向下）
    
4. tkinter的部分类：
    1. tk.StringVar：一种字符串变量类，可与ctk控件联动
        1. 实例化：x = tk.StringVar(value="初始文字")
        2. 修改内容：x.set("新的文本")
        3. 读取内容：x.get()
        4. 监控变量：
            1. （旧版本）x.trace(mode, function)：添加监控
                mode："w"/"r"/"u"，对应修改/读取/删除变量
                function：回调函数。监控会给回调函数传三个位置参数，依次为：变量名、索引、操作模式
                    变量名：解释器自动生成的唯一标识符（字符串），不是代码变量名
                    索引：基本为空字符串
                    （不用参数的话，回调函数可以直接写function(*args)，把参数打包收走）
            2. x.trace_add(mode, function)：添加监控
                mode："write"/"read"/"unset" 或 这三者组成的字符串元组
                    对应修改/读取/删除变量
                function：回调函数
            3. x.trace_remove(mode, function)：移除监控
                同上
    2. tk.IntVar：一种整数变量类，可与ctk控件联动
    3. tk.DoubleVar：一种浮点变量类，可与ctk控件联动
    4. tk.BooleanVar：一种布尔变量类，可与ctk控件联动（默认为False）
    
    5. tk.Canvas：画布
        1. 实例化：x = tk.Canvas(master, ...)
            master：【容器对象】
                父容器
            width、height：【int】
                宽、高
            颜色：【str】颜色名称/16进制字符串
                bg：背景颜色
            borderwidth：【int】
                边框宽度
            relief：【str】
                边框样式（"flat"（默认）/"raised"/"sunken"/"groove"/"solid"，对应正常/凸起/凹陷/凹槽/山脊）
            scrollregion：【tuple】
                可滚动的实际绘图区域大小（4元int元组，代表左上角、右下角的坐标，默认和可见区域相同）
                注：需结合滚动条（Scrollbar）
        2. 绘制图形：（返回一个唯一整数ID）
            1. x.create_line(x0, y0, x1, y1, ..., ...)：线段/折线（/曲线）
                fill：【str】
                    颜色
                width：【int】
                    宽度
                其他：arrow、arrowshape、capstyle、joinstyle、smooth、splinesteps、...
            2. x.create_rectangle(x0, y0, x1, y1, ...)：矩形（坐标为左上角、右下角）
                dash：【tuple】
                    边框样式（None实线、(a, b)画a空b、(a, b, c, d)画a空b画c空d、...）
                fill：【str】
                    填充颜色
                outline：【str】
                    边框颜色
                width：【int】
                    边框宽度
            3. x.create_oval(x0, y0, x1, y1, ...)：圆/椭圆
                参数同矩形，绘制内切于这个矩形的圆/椭圆
            4. x.create_polygon(x0, y0, x1, y1, ..., ...)：多边形
                fill：【str】
                    填充颜色
                joinstyle：【str】
                    顶点形状（"miter"/"bevel"/"round"，对应尖角/削平角/圆角）
                outline：【str】
                    边框颜色
                smooth：【bool】
                    是否用平滑曲线链接端点
                width：【int】
                    边框宽度
        3. x.create_text(x, y, ...)：在指定位置显示文本（返回一个唯一整数ID）
            anchor：【str】
                定位锚点，决定坐标 (x,y) 代表文字的哪个位置
                （"center"/"n"/"nw"（默认）/"w"/"sw"/"s"/"se"/"e"/"ne"，对应中心/上/左上/左/左下/下/右下/右/右上）
            fill：【str】颜色名称/16进制字符串
                颜色
            font：【tuple】
                元组(font_name, size)，字体字号
            justify：【str】
                控制多行文本时的对齐方式（"left"（默认）/"center"/"right"）
            text：【str】
                文本
            width：【int】
                文本宽度限制，超出自动换行
        4. x.create_image(x, y, ...)：在指定位置显示图片（返回一个唯一整数ID）
            image：【tk.PhotoImage/tk.BitmapImage】
                图片（tk 不支持的图片类型可以通过PIL库的 Image、ImageTk 方法转成 tk.PhotoImage）
        5. x.create_window(x, y, ...)：在指定位置插入控件
            window：控件，必须和画布在同一个窗口中
            anchor：【str】
                定位锚点，决定坐标 (x,y) 代表文字的哪个位置
                （"center"/"n"/"nw"（默认）/"w"/"sw"/"s"/"se"/"e"/"ne"，对应中心/上/左上/左/左下/下/右下/右/右上）
            state：【str】
                控件状态（tk.NORMAL/tk.DISABLED/tk.HIDDEN，对应正常/禁用/隐藏）
            其他：width, height, tags, ...
        5. 操作画布对象：
            1. x.move(id, delta_x, delta_y)：对象位移
            2. x.coords(id, new_coords)：获取位置/移到新位置
                new_coords：
                    空：返回位置元组
                    坐标元组：移动位置（元组形式与对象的位置参数对应）
            3. x.itemconfig(id, ...)：修改对象样式
            4. x.delete(id)：删除指定对象
        6. 事件绑定：
            1. x.bind(sequence, func, add=None)：绑定到整个画布
                sequence：【str】
                    鼠标事件或键盘事件，默认为None
                        鼠标：<Button-1>左键单击、<Button-3>右键单击、<Double-Button-1>左键双击、<Enter>指针进入控件、<Leave>指针离开控件、...
                        键盘：<Key>按下任意键、<KeyRelease>释放任意键、<Control-c> Ctrl+C组合键、<Key-n>小写n、<Key-N>大写N、...
                func：【function】
                    检测到事件后，执行这个函数
                add：【str】
                    绑定方式（None（默认）/"+"，对应替换掉所有之前的/追加）
                注：需先采用x.focus_set()，让该控件获取键盘焦点，键盘事件方能生效
            2. x.tag_bind(id, sequence, func, add=None)：
                同上
"""

# 设置外观模式和颜色主题    
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")


# 创建主窗口
root = ctk.CTk()
root.title("这将是窗口最上面的名字")
root.geometry("500x300")  # 设定窗口大小 宽x高


# 放一个简单的标签
label = ctk.CTkLabel(root, text="Hello! 窗口成功弹出来了", font=("Arial", 20))


label.pack(padx=20.5, pady=50)
# label.grid(row=1, column=2, sticky="nsew")


# 启动主循环（这行让窗口保持显示）
root.mainloop()
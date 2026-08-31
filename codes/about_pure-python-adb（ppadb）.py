"""
用于和 adb.exe 端口通信以控制安装手机的库
"""

import subprocess

from ppadb.client import Client as AdbClient


"""
（需先在 cmd 运行 adb.exe 或借用 subprocess 库启动 adb.exe）
笔记：
1. Client 类：（位于 ppadb.client 内，此处称作 AdbClient）
    1. 实例化：client（客户端） = AdbClient(host=, port=)
        连接本机的 ADB 服务端（默认端口为 5037）：
        host：【str】
            ADB 服务端所监听的 ip 地址（默认 "127.0.0.1"）
        port：【int】
            ADB 服务端所监听的 端口（默认5037）
    2. client.devices()：获取已连接的设备列表（所有的 device对象）
        返回值：无设备时返回空列表
    3. device.shell(command)：执行 shell 命令
        返回值：命令的输出（str）
        command：【str】
            ADB shell 命令：
                "wm size"：
                    返回屏幕分辨率（如 "Physical size: 1080x2340"）
                "dumpsys window | grep mCurrentFocus"：
                    返回当前活动的 应用包名 和 Activity
                "getprop ro.build.version.release"：
                    返回设备 Android 版本

                "input rap x y"：
                    模拟点击坐标位置（手机屏幕绝对像素）
                "input swipe x1 y1 x2 y2 [duration_ms]"：
                    模拟滑动（从(x1, y1)到(x2, y2)，持续 duration_ms 毫秒）
                    注：[] 代表“可选”，实际不用加方括号
                "input text "字符串""：
                    输入文本（空格用 %s 替代）
                "input keyevent KEYCODE"：
                    模拟点击手机系统按键
                    KEYCODE：键码
                        常用键码：
                            3   Home 键
                            4   返回键
                            24  音量加
                            25  音量减
                            26  电源键
                            82  菜单键
    4. device.screencap()：截屏
        返回值：PNG 字节流（可直接保存为 .png 文件，注意以 "wb" 方式打开文件）
    5. device.serial：属性，设备的序列号
    
2. subprocess 部分函数：
    1. subprocess.run(t, ...)：启动 adb 服务端
        t：【list】
            ["路径", "操作"]（如 ["D:\\adb\\adb.exe", "start-server"]）
        capture_output：【bool】
            是否让 python 抓走启动时的输出（黑窗口）（True/False，对应 不显示/显示）
        check：【bool】
            出错时是否让 python 抛出异常 CalledProcessError
        返回值：一个对象（记为 x ）
            x.returncode：是否启动成功（0 代表成功！）
"""

# 利用 subprocess，启动 adb.exe
subprocess.run(
    ["D:\\wsy github仓库\\NebulaTide-project-001\\codes\\core\\adb\\adb.exe", "start-server"],
    capture_output=False,
    check=True
)


# 实验代码区

client = AdbClient(host="127.0.0.1", port=5037)
device = client.devices()[0]  # 取第一个设备

# 1. 测试截屏
print("正在截屏...")
image_data = device.screencap()
with open("test_screen.png", "wb") as f:
    f.write(image_data)
print("截图已保存为 test_screen.png，请打开查看是否正确")

# 2. 测试点击（点击屏幕中央，注意别点到危险按钮！）
# 先获取分辨率
size_output = device.shell("wm size")
w, h = map(int, size_output.split(":")[-1].strip().split("x"))
center_x, center_y = w // 2, h // 2
print(f"屏幕分辨率: {w}x{h}，将点击中央 ({center_x}, {center_y})")

# 执行点击（小心！）
device.shell(f"input tap {center_x} {center_y}")
print("点击完成，查看手机是否有反应")
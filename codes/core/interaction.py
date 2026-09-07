"""
基于 adb 的安卓手机操控函数库
subprocess库 和 pure-python-adb库（ppadb） 都可行，在此我们采用后者，性能更佳
注：
    1. 为了方便上手，我们将 adb.exe 直接放在项目文件夹里，并通过代码启动（此处需稍微借用 subprocess库 的功能）
    2. ppadb 库无法实现多指同时触控，此处借用了 uiautomator2 库
"""

import subprocess
import uiautomator2 as u2
from ppadb.client import Client as AdbClient



_PPADB_client = None  # ppadb 库的核心实例
_PPADB_client_ready = False
_PPADB_to_u2 = {}  # 从设备序列化到 u2.Device 实例的映射关系
_TEST_SHOW = True  # 是否向控制台打印调试信息

def device_link():
    """
    链接安卓手机，返回第一个设备对象
    若未连接任何设备，将返回 None
    """
    global _PPADB_client
    global _PPADB_client_ready
    if _PPADB_client_ready == False:
        subprocess.run(
            ["codes\\core\\adb\\adb.exe", "start-server"],
            capture_output=True,
            check=True  # 若启动失败，python 程序将报错退出
        )
        _PPADB_client = AdbClient(host="127.0.0.1", port=5037)
        _PPADB_client_ready = True
        
    devices = _PPADB_client.devices()
    if not devices:  # 空列表
        return None
    else:
        device = devices[0]
        try:
            _PPADB_to_u2[device.serial] = u2.connect(device.serial)
        except Exception as e:
            raise RuntimeError(f"设备{device.serial}连接成功，但 uiautomator2 初始化失败：{e}")
        return device

def device_tap(device, p: tuple) -> None:
    """点击设备 device 的 (x, y) 处"""
    if _TEST_SHOW:
        print(f"点击坐标 {p} 处")
    device.shell(f"input tap {p[0]} {p[1]}")
    
def device_swipe(
    device,
    p_start: tuple,
    p_end: tuple,
    duration_ms: int = None
) -> None:
    """从设备 device 的 (x1, y1) 滑动到 (x2, y2)"""
    if _TEST_SHOW:
        print(f"从 {p_start} 滑动到 {p_end}")
    if duration_ms == None:
        device.shell(f"input swipe {p_start[0]} {p_start[1]} {p_end[0]} {p_end[1]}")
    else:
        device.shell(f"input swipe {p_start[0]} {p_start[1]} {p_end[0]} {p_end[1]} {duration_ms}")



def _u2_get_device(device):
    """
    根据 ppadb 的 device，去 _PPADB_to_u2 查找u2 的 device
    """
    return _PPADB_to_u2.get(device.serial)

# def _u2_swipe_multi(
#     u2_device: u2.Device,
#     start_list: list[tuple[int | float, int | float]],
#     end_list: list[tuple[int | float, int | float]],
#     duration_ms: int
# ):
#     """
#     多指同时滑动，分别从 start 到 end\n
#     固定分 50 步滑动，每步间隔根据“总用时”推定\n
#     参数：
#         u2_device：u2.Device 的实例
#         start_list：起始点列表，元素是二元元组 (x, y)
#         end_list：终止点列表，元素同上，且个数相同
#         duration_ms：用时（ms）
#     注：所有的坐标元组既可以用绝对坐标 (int, int)，也可以用相对坐标 (float, float)
#     """
#     assert len(start_list) == len(end_list), "start_list 和 end_list 长度不一致"
#     t = u2_device.minitouch()
#     # 按下
#     n = len(start_list)  # 手指个数
#     for i, (x, y) in enumerate(start_list):
#         t.down(x, y, finger=i)
    
#     # 移动
#     move_list = []  # 每个手指的移动点列表
#     stage = 50
#     sleep_time = duration_ms / 50 / 1000
#     for (x0, y0), (x1, y1) in zip(start_list, end_list):  # 计算 move_list
#         temp_list = [
#             (
#                 x0 + (x1 - x0) / stage * step,
#                 y0 + (y1 - y0) / stage * step
#             )
#             for step in range(1, stage + 1)
#         ]
#         move_list.append(temp_list)
#     for i in range(stage):  # 循环执行移动，i 代表段数
#         for j in range(n):  # 遍历每个手指编号，进行单段移动
#             t.move(move_list[j][i][0], move_list[j][i][1], finger=j)
#         t.sleep(sleep_time)
    
#     # 抬起
#     for i, (x, y) in enumerate(end_list):
#         t.up(x, y, finger=i)

# def device_swipe_dual(
#     device,
#     p1_start: tuple, p2_start: tuple,
#     p1_end: tuple, p2_end: tuple,
#     duration_ms: int
# ):
#     """
#     双指同时滑动，分别从 start 到 end\n
#     注：所有的坐标元组既可以用绝对坐标 (int, int)，也可以用相对坐标 (float, float)
#     """
#     device = _u2_get_device(device)
#     _u2_swipe_multi(
#         device,
#         [p1_start, p2_start],
#         [p1_end, p2_end],
#         duration_ms
#     )

# def device_swipe_pinch(
#     device,
#     percent: float,
#     toward: str,
#     duration_ms: int
# ):
#     """
#     针对“双指缩放”功能特制的 device_swipe_dual 应用形式\n
#     参数：
#         device：ppadb 的设备实例
#         percent：滑动区域占手机长、宽的比例
#         toward："in"/"out"，对应 捏合/张开
#         duration_ms：用时（单位 ms）
#     注：同时兼容横屏、竖屏！！！
#     """
#     t = device.shell("settings get system user_rotation")
#     device = _u2_get_device(device)
    
#     if t == 1 or t == 3:  # 横屏
#         pl = ((1 - percent) / 2, 0.5)
#         pr = ((1 + percent) / 2, 0.5)
#         pc = (0.5, 0.5)
#         if toward == "in":
#             _u2_swipe_multi(
#                 device,
#                 [pl, pr], [pc, pc],
#                 duration_ms
#             )
#         else:
#             _u2_swipe_multi(
#                 device,
#                 [pc, pc], [pl, pr],
#                 duration_ms
#             )
#     else:  # 竖屏
#         pu = (0.5, (1 - percent) / 2)
#         pd = (0.5, (1 + percent) / 2)
#         pc = (0.5, 0.5)
#         if toward == "in":
#             _u2_swipe_multi(
#                 device,
#                 [pu, pd], [pc, pc],
#                 duration_ms
#             )
#         else:
#             _u2_swipe_multi(
#                 device,
#                 [pc, pc], [pu, pd],
#                 duration_ms
#             )



def device_get_resolution(device) -> tuple[int, int]:
    """返回设备 device 的屏幕分辨率（二元元组(短, 长)）"""
    x = device.shell("wm size").strip("Physical size: \n")  # "axb" 形式
    x = x.split("x")  # [a, b] 形式
    return (int(x[0]), int(x[1]))

def device_screenshot(device):
    """截屏，并返回 PNG 字节流（可直接保存为 .png 文件）"""
    return device.screencap()

def device_input_text(device, text: str) -> None:
    """向设备输入字符串（仅支持 ASCII 字符！！！）"""
    device.shell(f"input text '{text}'")



# 测试区
def main():
    device = device_link()
    png = device.screencap()
    file = open("临时文件.png", "wb")
    file.write(png)
    
    
    
    print(
        device_get_resolution(device)
    )
    device_input_text(device, "shit")



if __name__ == "__main__":
    main()
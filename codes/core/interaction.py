"""
基于 adb 的安卓手机操控函数库
subprocess库 和 pure-python-adb库（ppadb） 都可行，在此我们采用后者，性能更佳
为了方便上手，我们将 adb.exe 直接放在项目文件夹里，并通过代码启动（此处需稍微借用 subprocess库 的功能）
"""

import subprocess
from ppadb.client import Client as AdbClient

# 导入该模块时自动启动 adb.exe
subprocess.run(
    ["codes\\core\\adb\\adb.exe", "start-server"],
    capture_output=False,
    check=True  # 若启动失败，python 程序将报错退出
)

def device_link() -> AdbClient:
    """链接安卓手机，返回第一个设备对象"""
    client = AdbClient(host="127.0.0.1", port=5037)
    return client.devices()[0]

def device_tap(device, x:int, y:int) -> None:
    """点击设备 device 的 (x, y) 处"""
    device.shell(f"input tap {x} {y}")
    
def device_swipe(
    device,
    x1:int, y1:int, x2:int, y2:int,
    duration_ms: int = None
    ) -> None:
    """从设备 device 的 (x1, y1) 滑动到 (x2, y2)"""
    if duration_ms == None:
        device.shell(f"input swipe {x1} {y1} {x2} {y2}")
    else:
        device.shell(f"input swipe {x1} {y1} {x2} {y2} {duration_ms}")

def device_get_resolution(device) -> tuple[int, int]:
    """返回设备 device 的屏幕分辨率（二元元组）"""
    x = device.shell("wm size").strip("Physical size: \n")  # "axb" 形式
    x = x.split("x")  # [a, b] 形式
    return (int(x[0]), int(x[1]))




# 测试区
def main():
    device = device_link()
    png = device.screencap()
    file = open("临时文件.png", "wb")
    file.write(png)
    
    
    
    print(
        device_get_resolution(device)
    )
    device_tap(device, 500, 1200)



if __name__ == "__main__":
    main()
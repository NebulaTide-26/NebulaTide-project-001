"""
执行自动化事件循环
实时读取 main.py 中的 config 参数
启动 _mainloop 时，先读取预先写好的 pictures_all.pkl 文件
"""

import threading
import time
import pickle
import cv2
from . import interaction as adb    # 安卓手机控制库
from . import recognition as cv     # 图像识别库
from typing import Callable


_SCALE = 0.7  # 大图（截屏）缩放系数
_MIN_MATCH_COUNT = 7  # 最少匹配点数量
_test_shot_count = 0  # 测试专业参数，对输出的截屏进行编号
_TEST_SHOW = True  # 是否向控制台打印调试信息
_ERROR_TEXT_DICT = {
    1:"💥 引擎运行故障：无法找到小地图开启按钮",
    2:"💥 引擎运行故障：无法找到小地图中的林木类图标",
    3:"💥 定位到主岛标准视角后，找不到仓库图标"
}



class Engine:
    def __init__(
        self,
        callback: Callable,
        config: dict,
        device, resolution: tuple,
        
    ):
        """
        callback：定义于上级接口类中的函数（方法），让 Engine 实例用来向主进程通讯
        config：参数字典
        device：手机设备实例
        resolution：手机屏幕分辨率（二元元组(短, 长)）
        """
        self.config = config
        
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
                对应args：【str】,【bool】
                    1. 状态文本
                    2. 是否开启 . 动画
                    （文本填 -1 时仅更改动画状态；动画填 bool）

        args：参数，与 type 对应进行解释
        """
        self.callback = callback
        
        self.running = False  # 引擎实时状态，供 _mainloop 方法读取
        self.xmax = resolution[1]
        self.ymax = resolution[0]
        self.device = device
        
    def start(self):
        """创建并启动子线程"""
        self.thread = threading.Thread(
            target=self._mainloop,
            daemon=False
        )
        self.thread.start()
        self.running = True  # 设置保持进程运行信号
        self.callback("control", 1)

    def _x_count(self, scale: float) -> int:
        """根据长度系数 scale，计算实际 x 坐标"""
        return round(self.xmax * scale)
        
    def _y_count(self, scale: float) -> int:
        """根据长度系数 scale，计算实际 y 坐标"""
        return round(self.ymax * scale)
    
    def _xy_count(self, scale_x: float, scale_y: float) -> tuple[int]:
        """根据长度系数 scale_x、scale_y，计算实际坐标元组"""
        return (
            round(self.xmax * scale_x),
            round(self.ymax * scale_y)
        )
    
    def _match_screenshot(
        self,
        p: tuple,
        scale: float,
        min_match_count: int,
        bf: cv2.BFMatcher
    ) -> dict | None:
        """
        传入模板图 p 的“图片特征元组”，自动截屏并返回当前的匹配坐标信息 dict\n
        参数：
            p：模板图的“图片特征元组”
            scale：截屏图片的缩放系数
            min_match_count：最少匹配点数阈值，匹配点 < 该值判定为匹配失败（建议为 15）
            bf：匹配器，可以考虑统一创建后传入函数以提升性能
        返回值：位置信息 dict
            "center"：二元元组，(xc, yc)
            "bbox"：最小水平包围矩形
            "corners"：真实四边形角坐标
            "scale_used"：计算使用的缩放倍率
        """
        global _test_shot_count
        shot_test = adb.device_screenshot(self.device)
        with open(f"codes/_test_调试数据暂存/shot_{_test_shot_count}.png", "wb") as f:
            f.write(shot_test)
            _test_shot_count += 1
        screenshot = cv.pngArray_to_numpyArray(shot_test)
        
        # screenshot = cv.pngArray_to_numpyArray(adb.device_screenshot(self.device))
        screenshot_feature = cv.match_feature_getFeatures(screenshot, "BGR", scale)
        out = cv.match_feature_countPlace(
            p, screenshot_feature,
            min_match_count,
            bf=bf
        )
        return out
    
    def _wait_with_break(self, t: int) -> bool:
        """等待 time 秒，之后检查 self.running，如果需要终止则返回 True"""
        time.sleep(t)
        return not self.running
    
    def _shortcuts_match_check_tap(
        self,
        p: tuple,
        scale: float,
        min_match_count: int,
        bf: cv2.BFMatcher,
        error_text: str,
        
    ):
        """
        常用操作的快捷指令：_match_screenshot + 检查返回值是否为 None + adb.device_tap
        参数：
            p：模板图的“图片特征元组”
            scale：截屏图片的缩放系数
            min_match_count：最少匹配点数阈值，匹配点 < 该值判定为匹配失败（建议为 15）
            bf：匹配器，可以考虑统一创建后传入函数以提升性能
            error_text：返回值为 None 时，向日志区打印的崩溃说明
        """
        p = self._match_screenshot(p, scale, min_match_count, bf)
        if p == None:
            self.callback("log", error_text, "red")
            self.stop()  # 更改 self.running，供后序捕捉
            return
        adb.device_tap(self.device, p["center"])
    
    def _mainloop(self):
        """
        子线程主循环\n
        依赖 self.running 这一标志位控制是否继续循环与中途退出，因而在循环中需频繁检查其值\n
        单次循环中任务大纲（按顺序）：\n
            1. 定位到“出生岛”
            2. 打开仓库，更新储备情况
            . 装填蒲公英小队
            3. 交付飞鸟订单（最多完成当天的前 20 次）
            4. 启动2级作坊生产
            5. 启动1级作坊生产
            6. 启动“其他”的生产（林木、水田）
            7. 再读取一遍仓库状态（？？？）
            8. 种植作物
            9. 烹饪
            10. 其他任务（收集统计、古镇、桃源等）
        模板图字典结构：\n
            {
                "time":"Y-m-d H:M:S",   # 该版模板特征生成时间戳
                "factories":{
                    "name_1":(des, pts, w, h, scale),
                    ...
                    },
                "fields":{...},
                "others":{...},
                "warehouse":{...},
            }
        """
        # 先读取 pictures_all.pkl（codes/core/pictures/pictures_all.pkl）
        with open("codes/core/pictures/pictures_all.pkl", "rb") as f:
            self.pictures = pickle.load(f)
        self.bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)  # 统一创建匹配器，提升效率
        # print(self.pictures)
        # 实际循环体部分
        t_now = time.time()  # 测试语句，但不咋影响性能，暂时不删了
        while self.running == True:
            if _TEST_SHOW:
                print("\n----------------------------------------新循环开始标志")
                print(f"循环用时：{time.time() - t_now}s")
                t_now = time.time()
            
            """1. 游戏状态预检查与初始定位"""
# region
            # 缩小大地图（暂时无法实现，交由以后完善）
            # adb.device_swipe_pinch(self.device, 0.5, "in", 500)  # 捏合
            # adb.device_swipe_pinch(self.device, 0.5, "in", 500)  # 再做一次，保险
            
            # 定位到伐木林
            p_map_open_plus = self._match_screenshot(
                self.pictures["others"]["map_open_plus"],
                _SCALE,
                _MIN_MATCH_COUNT,
                self.bf
            )
            if p_map_open_plus == None:
                adb.device_tap(self.device, self._xy_count(0.85, 0.8))
                if self._wait_with_break(1.0): break
                # ！！！此处有bug，未对点击误触其他控件做处理
                p_map_open_plus = self._match_screenshot(
                    self.pictures["others"]["map_open_plus"],
                    _SCALE, _MIN_MATCH_COUNT,
                    self.bf
                )
            if p_map_open_plus == None:  # 依然找不到地图打开按钮
                self.callback("log", _ERROR_TEXT_DICT[1], "red")
                break
            adb.device_tap(self.device, (p_map_open_plus["center"][0] + 270, p_map_open_plus["center"][1]))
            if self._wait_with_break(0.5): break
            self._shortcuts_match_check_tap(
                self.pictures["others"]["map_trees"],
                _SCALE, _MIN_MATCH_COUNT,
                self.bf,
                _ERROR_TEXT_DICT[2]
            )
            if self._wait_with_break(1.5): break
            
            # 将视角对准主岛全景
            adb.device_swipe(
                self.device,
                self._xy_count(0.5, 0.5), self._xy_count(0.8412, 0.1292)
            )
            if self._wait_with_break(0.5): break
# endregion

            
            """2. 打开仓库，更新储备情况"""
            self._shortcuts_match_check_tap(
                self.pictures["warehouse"]["warehouse_open"],
                _SCALE, _MIN_MATCH_COUNT,
                self.bf,
                _ERROR_TEXT_DICT[3]
            )
            if self._wait_with_break(0.5): break
            
            
            
            self.running = False
                
        
        # 结束循环，关闭引擎
        
        
        time.sleep(1)  # 仅用作测试
        self.callback("control", 0)  # 添加日志，变更按钮颜色
            
            
# 手机分辨率：x=2412   y=1084
        
    
    def stop(self):
        """结束子线程"""
        self.running = False  # 设置进程结束信号
        self.callback("control", -1)  # 变更按钮颜色
import time
import keyboard
import pyautogui
import cv2
import numpy as np
from PIL import Image, ImageGrab
import pytesseract
import threading
import os

class PokemonGameBot:
    def __init__(self):
        self.running = False
        self.in_battle = False
        # 左下角区域，用于检测"战斗"文字 - 根据你的屏幕调整
        self.battle_region = (50, 900, 200, 950)
        
        # 设置Tesseract路径（如果需要）
        # Windows默认路径
        if os.name == 'nt':
            tesseract_path = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
            if os.path.exists(tesseract_path):
                pytesseract.pytesseract.tesseract_cmd = tesseract_path
        
    def start(self):
        """开始自动化控制"""
        self.running = True
        print("宝可梦游戏自动化已启动")
        print("正在检测战斗状态...")
        
        # 启动战斗检测线程
        detection_thread = threading.Thread(target=self.battle_detection_loop)
        detection_thread.daemon = True
        detection_thread.start()
        
        # 开始左右行走
        self.walk_left_right()
        
    def stop(self):
        """停止自动化控制"""
        self.running = False
        self.in_battle = False
        print("自动化控制已停止")
        
    def capture_screen_region(self, region):
        """截取指定屏幕区域"""
        screenshot = ImageGrab.grab(bbox=region)
        return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    
    def detect_battle_text(self, image):
        """检测图像中是否包含'战斗'文字"""
        try:
            # 转换为灰度图
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # 使用OCR识别文字
            text = pytesseract.image_to_string(gray, lang='chi_sim')
            
            # 检查是否包含"战斗"关键词
            return "战斗" in text
        except Exception as e:
            print(f"OCR错误: {e}")
            return False
    
    def battle_detection_loop(self):
        """战斗状态检测循环"""
        while self.running:
            try:
                # 截取战斗检测区域
                battle_region_img = self.capture_screen_region(self.battle_region)
                
                # 检测战斗文字
                if self.detect_battle_text(battle_region_img):
                    if not self.in_battle:
                        print("检测到战斗开始!")
                        self.in_battle = True
                        # 执行战斗动作
                        self.battle_actions()
                else:
                    if self.in_battle:
                        print("战斗结束!")
                        self.in_battle = False
                
                time.sleep(1)  # 每秒检测一次
            except Exception as e:
                print(f"战斗检测错误: {e}")
                time.sleep(1)
    
    def walk_left_right(self):
        """简单的左右行走函数"""
        print("开始左右行走...")
        walk_count = 0
        
        while self.running and not self.in_battle:
            # 向左走2秒
            print("向左走")
            keyboard.press('a')
            start_time = time.time()
            while time.time() - start_time < 2 and self.running and not self.in_battle:
                time.sleep(0.1)
            keyboard.release('a')
            
            if self.in_battle or not self.running:
                break
                
            # 短暂停顿
            time.sleep(0.5)
            
            # 向右走2秒
            print("向右走")
            keyboard.press('d')
            start_time = time.time()
            while time.time() - start_time < 2 and self.running and not self.in_battle:
                time.sleep(0.1)
            keyboard.release('d')
            
            if self.in_battle or not self.running:
                break
                
            # 短暂停顿
            time.sleep(0.5)
            
            walk_count += 1
            print(f"已完成 {walk_count} 次左右行走循环")
    
    def battle_actions(self):
        """执行战斗动作"""
        print("执行战斗动作...")
        
        # 等待战斗界面完全加载
        time.sleep(2)
        
        # 使用巨声技能（假设在1键）
        print("使用巨声技能")
        keyboard.press('1')
        time.sleep(0.1)
        keyboard.release('1')
        
        # 等待战斗结束
        battle_start = time.time()
        while self.in_battle and self.running:
            # 如果战斗超过30秒，尝试其他操作
            if time.time() - battle_start > 30:
                print("战斗时间过长，尝试逃跑或使用其他技能")
                # 尝试逃跑（假设在5键）
                keyboard.press('5')
                time.sleep(0.1)
                keyboard.release('5')
                break
            time.sleep(1)
        
        # 战斗结束后等待一会儿
        time.sleep(3)

    def calibrate_region(self):
        """校准战斗文字检测区域"""
        print("请将鼠标移动到'战斗'文字区域的左上角，然后按C键")
        keyboard.wait('c')
        x1, y1 = pyautogui.position()
        
        print("请将鼠标移动到'战斗'文字区域的右下角，然后按C键")
        keyboard.wait('c')
        x2, y2 = pyautogui.position()
        
        self.battle_region = (x1, y1, x2, y2)
        print(f"战斗检测区域已设置为: {self.battle_region}")

# 使用示例
if __name__ == "__main__":
    bot = PokemonGameBot()
    
    print("宝可梦自动化脚本 - 左右行走遭遇野怪")
    print("==================================")
    print("按F1开始自动化（左右行走）")
    print("按F2停止自动化")
    print("按F3校准战斗检测区域")
    print("按ESC退出程序")
    
    # 设置热键
    keyboard.add_hotkey('f1', bot.start)
    keyboard.add_hotkey('f2', bot.stop)
    keyboard.add_hotkey('f3', bot.calibrate_region)
    
    # 保持程序运行
    keyboard.wait('esc')
import random
import pygame
import numpy as np
import config
import os

class Shark:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        
        # 加载鲨鱼图片
        self.shark_image = self._load_shark_image()
        
        # 获取图片尺寸
        self.width = self.shark_image.get_width()
        self.height = self.shark_image.get_height()
        
        # 随机位置
        self.x = random.randint(0, screen_width - self.width)
        self.y = random.randint(0, screen_height - self.height)
        
        # 移动属性 - 使用配置中的参数
        self.speed = random.uniform(
            config.SHARK['min_speed'], 
            config.SHARK['max_speed']
        )
        self.direction = random.uniform(0, 2 * np.pi)  # 随机方向
        self.turn_timer = 0
        self.turn_interval = random.randint(
            config.SHARK['turn_interval_min'], 
            config.SHARK['turn_interval_max']
        )
        
        # 状态
        self.active = True
        
        # 是否翻转图片（根据移动方向）
        self.flip_horizontal = False
        self.last_direction = self.direction
        
        # 旋转角度
        self.rotation_angle = 0
        self.target_rotation = 0
        self.rotation_speed = 2.0
        
        # 缩放因子（让不同鲨鱼有不同大小）
        self.scale_factor = random.uniform(0.8, 1.2)
        self.scaled_image = self._scale_image(self.shark_image, self.scale_factor)
        
        # 透明度（用于消失效果）
        self.alpha = 255
        
        # 嘴部位置（用于碰撞检测）
        self.mouth_position = self._calculate_mouth_position()
    
    def _load_shark_image(self):
        """加载鲨鱼图片"""
        try:
            # 尝试从assets文件夹加载
            image_path = os.path.join("assets", "shark.png")
            if os.path.exists(image_path):
                image = pygame.image.load(image_path).convert_alpha()
                print(f"Loaded shark image from {image_path}")
            else:
                # 尝试从assets/sharks文件夹加载
                image_path = os.path.join("assets", "sharks", "shark.png")
                if os.path.exists(image_path):
                    image = pygame.image.load(image_path).convert_alpha()
                    print(f"Loaded shark image from {image_path}")
                else:
                    # 如果找不到图片，创建默认的鲨鱼图形
                    print(f"Warning: Could not find shark.png at {image_path}")
                    print("Creating a default shark image instead")
                    image = self._create_default_shark_image()
            
            return image
            
        except Exception as e:
            print(f"Error loading shark image: {e}")
            print("Creating a default shark image instead")
            return self._create_default_shark_image()
    
    def _create_default_shark_image(self):
        """创建默认的鲨鱼图片（如果找不到shark.png）"""
        # 创建一个表面
        image = pygame.Surface((120, 80), pygame.SRCALPHA)
        
        # 绘制鲨鱼身体（蓝色三角形）
        points = [
            (120, 40),  # 尾巴
            (0, 0),     # 上鳍
            (60, 40),   # 嘴
            (0, 80)     # 下鳍
        ]
        
        # 随机蓝色
        color = (
            random.randint(
                config.COLORS['shark_min'][0], 
                config.COLORS['shark_max'][0]
            ),
            random.randint(
                config.COLORS['shark_min'][1], 
                config.COLORS['shark_max'][1]
            ),
            random.randint(
                config.COLORS['shark_min'][2], 
                config.COLORS['shark_max'][2]
            )
        )
        
        pygame.draw.polygon(image, color, points)
        
        # 绘制眼睛
        pygame.draw.circle(image, (255, 255, 255), (40, 30), 8)
        pygame.draw.circle(image, (0, 0, 100), (40, 30), 4)
        
        # 绘制微笑的嘴
        pygame.draw.arc(image, (100, 100, 200), 
                       [50, 35, 30, 20], 0, 3.14, 3)
        
        return image
    
    def _scale_image(self, image, scale_factor):
        """缩放图片"""
        new_width = int(image.get_width() * scale_factor)
        new_height = int(image.get_height() * scale_factor)
        return pygame.transform.scale(image, (new_width, new_height))
    
    def _calculate_mouth_position(self):
        """计算嘴部位置（用于碰撞检测）"""
        # 对于鲨鱼图片，嘴部大约在图片的1/3到1/2位置
        mouth_x = self.x + self.width * 0.4
        mouth_y = self.y + self.height * 0.5
        return (mouth_x, mouth_y)
    
    def update(self):
        """更新鲨鱼位置"""
        if not self.active:
            # 如果鲨鱼不活跃，淡出效果
            self.alpha = max(0, self.alpha - 10)
            if self.alpha <= 0:
                return
            return
        
        # 随机转向逻辑
        self.turn_timer += 1
        if self.turn_timer >= self.turn_interval:
            angle_change = random.uniform(-0.5, 0.5)
            self.direction += angle_change
            self.turn_timer = 0
            self.turn_interval = random.randint(
                config.SHARK['turn_interval_min'], 
                config.SHARK['turn_interval_max']
            )
        
        # 边界反弹
        if self.x <= 0 or self.x >= self.screen_width - self.width:
            self.direction = np.pi - self.direction
        if self.y <= 0 or self.y >= self.screen_height - self.height:
            self.direction = -self.direction
        
        # 检查是否需要翻转图片（根据水平移动方向）
        if self.direction < -np.pi/2 or self.direction > np.pi/2:
            self.flip_horizontal = True
        else:
            self.flip_horizontal = False
        
        # 计算目标旋转角度（根据移动方向）
        self.target_rotation = np.degrees(self.direction) % 360
        
        # 平滑旋转
        angle_diff = self.target_rotation - self.rotation_angle
        if angle_diff > 180:
            angle_diff -= 360
        elif angle_diff < -180:
            angle_diff += 360
        
        self.rotation_angle += angle_diff * 0.1
        
        # 更新位置
        self.x += self.speed * np.cos(self.direction)
        self.y += self.speed * np.sin(self.direction)
        
        # 确保在边界内
        self.x = max(0, min(self.screen_width - self.width, self.x))
        self.y = max(0, min(self.screen_height - self.height, self.y))
        
        # 更新嘴部位置
        self.mouth_position = self._calculate_mouth_position()
        
        # 保存当前方向
        self.last_direction = self.direction
    
    def check_kiss(self, lip_position):
        """检查是否被亲吻（嘴唇是否接触鲨鱼）"""
        if not self.active:
            return False
        
        # 检查嘴唇是否在鲨鱼嘴部附近
        distance = np.sqrt((lip_position[0] - self.mouth_position[0])**2 + 
                          (lip_position[1] - self.mouth_position[1])**2)
        
        # 使用配置中的嘴唇检测半径，并根据鲨鱼大小调整
        adjusted_radius = config.PLAYER['lip_radius'] * (1 / self.scale_factor)
        return distance < adjusted_radius
    
    def draw(self, surface):
        """绘制鲨鱼"""
        if not self.active and self.alpha <= 0:
            return
        
        # 创建临时图片用于旋转和翻转
        image_to_draw = self.scaled_image.copy()
        
        # 设置透明度
        if self.alpha < 255:
            image_to_draw.set_alpha(self.alpha)
        
        # 如果需要翻转
        if self.flip_horizontal:
            image_to_draw = pygame.transform.flip(image_to_draw, True, False)
        
        # 应用旋转
        if abs(self.rotation_angle) > 1:  # 避免不必要的旋转
            image_to_draw = pygame.transform.rotate(image_to_draw, -self.rotation_angle)
        
        # 获取旋转后的矩形
        rotated_rect = image_to_draw.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
        
        # 绘制鲨鱼
        surface.blit(image_to_draw, rotated_rect.topleft)
        
        # 调试模式：显示嘴部位置和碰撞区域
        if config.DEBUG['show_bounding_box']:
            # 绘制嘴部位置
            pygame.draw.circle(surface, (255, 0, 0), 
                             (int(self.mouth_position[0]), int(self.mouth_position[1])), 
                             5)
            
            # 绘制碰撞区域
            adjusted_radius = config.PLAYER['lip_radius'] * (1 / self.scale_factor)
            pygame.draw.circle(surface, (255, 255, 0, 100), 
                             (int(self.mouth_position[0]), int(self.mouth_position[1])), 
                             int(adjusted_radius), 2)
            
            # 绘制边界框
            pygame.draw.rect(surface, (0, 255, 0), 
                           (self.x, self.y, self.width, self.height), 2)
import pygame
import random
import time
from shark import Shark
from player import Player
import config

class GameEngine:
    def __init__(self):
        # 游戏状态
        self.score = 0
        self.game_time = config.GAME_DURATION  # 使用配置的游戏时长
        self.start_time = time.time()
        self.is_game_over = False
        self.is_paused = False
        
        # 屏幕尺寸
        self.screen_width = config.SCREEN_WIDTH
        self.screen_height = config.SCREEN_HEIGHT
        
        # 玩家
        self.player = Player()
        
        # 鲨鱼管理
        self.sharks = []
        self.max_sharks = config.MAX_SHARKS
        self.shark_spawn_timer = 0
        self.shark_spawn_interval = config.SHARK_SPAWN_INTERVAL
        
        # 当前嘴唇位置（用于绘制）
        self.current_lip_position = None
        
        # 是否刚刚得分（用于音效触发）
        self.just_scored = False
        
        # 初始化鲨鱼
        self._spawn_initial_sharks()
    
    def _spawn_initial_sharks(self):
        """初始生成一些鲨鱼"""
        for _ in range(config.INITIAL_SHARKS):  # 使用配置的初始数量
            self._spawn_shark()
    
    def _spawn_shark(self):
        """生成一条新鲨鱼"""
        if len(self.sharks) < self.max_sharks:
            shark = Shark(self.screen_width, self.screen_height)
            self.sharks.append(shark)
    
    def update(self, frame):
        """更新游戏状态"""
        if self.is_paused or self.is_game_over:
            return
        
        # 重置得分标志
        self.just_scored = False
        
        # 更新时间
        elapsed_time = time.time() - self.start_time
        self.game_time = max(0, config.GAME_DURATION - elapsed_time)  # 使用配置的游戏时长
        
        # 检查游戏结束
        if self.game_time <= 0:
            self.is_game_over = True
            return
        
        # 检测玩家嘴唇
        lip_pos, lip_detected = self.player.detect_lips(frame)
        
        # 保存当前嘴唇位置
        self.current_lip_position = lip_pos if lip_detected else None
        
        # 生成新鲨鱼
        self.shark_spawn_timer += 1
        if self.shark_spawn_timer >= self.shark_spawn_interval * config.FPS:  # 使用配置的FPS
            self._spawn_shark()
            self.shark_spawn_timer = 0
        
        # 更新每条鲨鱼
        for shark in self.sharks[:]:
            shark.update()
            
            # 检查是否被亲吻
            if lip_detected and shark.check_kiss(lip_pos):
                shark.active = False
                self.score += 1
                self.just_scored = True  # 标记刚刚得分
                
                # 从列表中移除非活跃的鲨鱼
                self.sharks.remove(shark)
                # 立即生成一条新鲨鱼
                self._spawn_shark()
    
    def reset(self):
        """重置游戏"""
        self.score = 0
        self.start_time = time.time()
        self.game_time = config.GAME_DURATION  # 使用配置的游戏时长
        self.is_game_over = False
        self.is_paused = False
        self.current_lip_position = None
        self.just_scored = False
        self.sharks = []
        self._spawn_initial_sharks()
    
    def get_game_state(self):
        """获取游戏状态信息"""
        return {
            'score': self.score,
            'time_left': int(self.game_time),
            'sharks_count': len([s for s in self.sharks if s.active]),
            'is_game_over': self.is_game_over,
            'is_paused': self.is_paused,
            'just_scored': self.just_scored
        }
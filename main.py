import cv2
import pygame
import sys
from game_engine import GameEngine
from camera_manager import CameraManager
from ui_renderer import UIRenderer
import config

class Game:
    def __init__(self):
        # 初始化游戏
        pygame.init()
        pygame.mixer.init()  # 初始化音频
        
        # 使用配置中的窗口设置
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption(config.GAME_TITLE)
        
        # 初始化时钟
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.game_state = "menu"  # menu, playing, game_over
        
        # 音效状态
        self.music_playing = True
        
        # 初始化游戏组件
        self.camera = None
        self.game_engine = None
        self.ui_renderer = UIRenderer()
        
        # 加载音效
        self.load_sounds()
        
        # 菜单按钮
        self.menu_buttons = [
            {"text": "Start Game", "rect": pygame.Rect(0, 0, 300, 80), "action": "start"},
            {"text": "Toggle Music", "rect": pygame.Rect(0, 0, 300, 80), "action": "toggle_music"},
            {"text": "Exit", "rect": pygame.Rect(0, 0, 300, 80), "action": "exit"}
        ]
        self.update_menu_button_positions()
    
    def load_sounds(self):
        """加载音效"""
        try:
            # 尝试加载背景音乐
            try:
                self.background_music = pygame.mixer.Sound("assets/sounds/background.wav")
                self.background_music.set_volume(0.3)  # 设置背景音乐音量
                self.background_channel = pygame.mixer.Channel(0)  # 使用专用通道
            except:
                print("Warning: Could not load background.wav")
                self.background_music = None
                self.background_channel = None
            
            # 尝试加载kiss音效
            try:
                self.kiss_sound = pygame.mixer.Sound("assets/sounds/kiss.mp3")
                self.kiss_sound.set_volume(0.5)
            except:
                try:
                    self.kiss_sound = pygame.mixer.Sound("assets/sounds/kiss.wav")
                    self.kiss_sound.set_volume(0.5)
                except:
                    print("Warning: Could not load kiss sound")
                    self.kiss_sound = None
            
            # 尝试加载点击音效
            try:
                self.click_sound = pygame.mixer.Sound("assets/sounds/click.mp3")
                self.click_sound.set_volume(0.5)
            except:
                try:
                    self.click_sound = pygame.mixer.Sound("assets/sounds/click.wav")
                    self.click_sound.set_volume(0.5)
                except:
                    print("Warning: Could not load click sound")
                    self.click_sound = None
                
        except Exception as e:
            print(f"Warning: Could not load sound files: {e}")
            # 创建静音的音效作为后备
            self.background_music = None
            self.kiss_sound = None
            self.click_sound = None
            self.background_channel = None
    
    def update_menu_button_positions(self):
        """更新菜单按钮位置 - 右侧布局"""
        # 按钮放在右侧区域（从屏幕中央偏右开始）
        buttons_start_x = config.SCREEN_WIDTH // 2 + 150
        buttons_start_y = 220
        
        for i, button in enumerate(self.menu_buttons):
            button["rect"].x = buttons_start_x
            button["rect"].y = buttons_start_y + i * 100
            button["rect"].width = 300
            button["rect"].height = 80
    
    def play_background_music(self):
        """播放背景音乐"""
        if self.background_music and self.music_playing and self.background_channel:
            if not self.background_channel.get_busy():
                self.background_channel.play(self.background_music, loops=-1)  # 循环播放
    
    def stop_background_music(self):
        """停止背景音乐"""
        if self.background_channel:
            self.background_channel.stop()
    
    def toggle_background_music(self):
        """切换背景音乐状态"""
        self.music_playing = not self.music_playing
        if self.music_playing:
            self.play_background_music()
            print("Background music: ON")
        else:
            self.stop_background_music()
            print("Background music: OFF")
    
    def play_kiss_sound(self):
        """播放亲吻音效"""
        try:
            if self.kiss_sound:
                # 使用不同的通道播放音效，避免被背景音乐打断
                kiss_channel = pygame.mixer.find_channel()
                if kiss_channel:
                    kiss_channel.play(self.kiss_sound)
        except:
            pass  # 静音处理
    
    def play_click_sound(self):
        """播放点击音效"""
        try:
            if self.click_sound:
                click_channel = pygame.mixer.find_channel()
                if click_channel:
                    click_channel.play(self.click_sound)
        except:
            pass  # 静音处理
    
    def start_game(self):
        """开始游戏"""
        try:
            self.camera = CameraManager()
            self.game_engine = GameEngine()
            self.game_state = "playing"
            print("Game started!")
            
            # 开始播放背景音乐
            self.play_background_music()
            
        except Exception as e:
            print(f"Failed to start game: {e}")
            # 显示错误信息
            self.show_error_message(str(e))
    
    def show_error_message(self, message):
        """显示错误信息"""
        print(f"Error: {message}")
        # 这里可以添加UI显示错误信息的代码
    
    def reset_game(self):
        """重置游戏"""
        if self.game_engine:
            self.game_engine.reset()
            self.game_state = "playing"
            print("Game reset")
    
    def handle_menu_events(self):
        """处理菜单事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    self.play_click_sound()
                    self.start_game()
                    return True
                elif event.key == pygame.K_m:
                    self.play_click_sound()
                    self.toggle_background_music()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键点击
                    mouse_pos = pygame.mouse.get_pos()
                    for button in self.menu_buttons:
                        if button["rect"].collidepoint(mouse_pos):
                            self.play_click_sound()
                            if button["action"] == "start":
                                self.start_game()
                                return True
                            elif button["action"] == "toggle_music":
                                self.toggle_background_music()
                            elif button["action"] == "exit":
                                return False
        
        return True
    
    def handle_game_events(self):
        """处理游戏事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.game_state = "menu"
                    self.stop_background_music()
                    if self.camera:
                        self.camera.release()
                        self.camera = None
                    self.game_engine = None
                    return True
                elif event.key == pygame.K_r:
                    self.reset_game()
                elif event.key == pygame.K_p:
                    if self.game_engine:
                        self.game_engine.is_paused = not self.game_engine.is_paused
                        print(f"Game {'paused' if self.game_engine.is_paused else 'resumed'}")
                elif event.key == pygame.K_m:
                    self.toggle_background_music()
        
        return True
    
    def run(self):
        """运行游戏主循环"""
        running = True
        frame_count = 0
        
        # 开始播放背景音乐
        self.play_background_music()
        
        while running:
            # 根据游戏状态处理事件
            if self.game_state == "menu":
                running = self.handle_menu_events()
                if not running:
                    break
                
                # 渲染菜单
                self.ui_renderer.render_menu(self.screen, self.menu_buttons, self.music_playing)
                
            elif self.game_state == "playing":
                if not self.handle_game_events():
                    running = False
                    continue
                
                # 如果游戏被暂停，只处理事件不更新游戏
                if self.game_engine and self.game_engine.is_paused:
                    # 显示暂停信息
                    self.ui_renderer.render_pause_screen(self.screen, self.music_playing)
                    pygame.display.flip()
                    self.clock.tick(config.FPS)
                    continue
                
                # 获取摄像头画面
                if self.camera:
                    frame = self.camera.get_frame()
                    if frame is None:
                        print("Unable to get camera frame, skipping...")
                        pygame.time.wait(100)
                        continue
                    
                    # 更新游戏状态
                    previous_score = self.game_engine.score
                    self.game_engine.update(frame)
                    
                    # 检查是否得分并播放音效
                    if self.game_engine and self.game_engine.score > previous_score:
                        self.play_kiss_sound()
                    
                    # 渲染游戏界面
                    ui_surface = self.ui_renderer.render(self.game_engine, frame, self.music_playing)
                    self.screen.blit(ui_surface, (0, 0))
                    
                    # 检查游戏是否结束
                    state = self.game_engine.get_game_state()
                    if state['is_game_over']:
                        self.game_state = "game_over"
                        self.ui_renderer.last_score = state['score']
                else:
                    # 如果没有摄像头，显示错误信息
                    self.ui_renderer.render_camera_error(self.screen)
                
            elif self.game_state == "game_over":
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        continue
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            self.game_state = "menu"
                        elif event.key == pygame.K_r:
                            self.reset_game()
                
                # 渲染游戏结束界面
                self.ui_renderer.render_game_over_screen(self.screen, self.ui_renderer.last_score, self.music_playing)
            
            # 更新显示
            pygame.display.flip()
            
            # 控制帧率
            self.clock.tick(config.FPS)
            
            # 每100帧输出一次状态（调试用）
            frame_count += 1
            if frame_count % 100 == 0 and self.game_state == "playing" and self.game_engine:
                state = self.game_engine.get_game_state()
                print(f"Game state: Score={state['score']}, Time={state['time_left']}s, Sharks={state['sharks_count']}")
        
        # 清理资源
        if self.camera:
            self.camera.release()
        self.stop_background_music()
        pygame.quit()
        sys.exit()

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
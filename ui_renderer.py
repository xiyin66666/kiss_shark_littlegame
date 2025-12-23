import pygame
import cv2
import numpy as np
import config

class UIRenderer:
    def __init__(self):
        # 使用配置的颜色方案
        self.colors = config.COLORS
        
        # 加载字体
        try:
            self.title_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                config.UI['title_font_size']
            )
            self.score_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                config.UI['score_font_size']
            )
            self.timer_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                config.UI['timer_font_size']
            )
            self.message_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                config.UI['message_font_size']
            )
            self.button_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                36
            )
            self.instruction_font = pygame.font.Font(
                config.FONT_CONFIG['default'], 
                28
            )
        except:
            self.title_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                config.UI['title_font_size']
            )
            self.score_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                config.UI['score_font_size']
            )
            self.timer_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                config.UI['timer_font_size']
            )
            self.message_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                config.UI['message_font_size']
            )
            self.button_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                36
            )
            self.instruction_font = pygame.font.SysFont(
                config.FONT_CONFIG['fallback'], 
                28
            )
        
        # 创建可爱的装饰元素
        self.bubbles = self._create_bubbles(config.UI['bubble_count'])
        
        # 保存最后的分数
        self.last_score = 0
    
    def _create_bubbles(self, count):
        """创建气泡装饰"""
        bubbles = []
        for _ in range(count):
            bubble = {
                'x': np.random.randint(0, config.SCREEN_WIDTH),
                'y': np.random.randint(0, config.SCREEN_HEIGHT),
                'radius': np.random.randint(
                    config.UI['bubble_min_radius'], 
                    config.UI['bubble_max_radius']
                ),
                'speed': np.random.uniform(
                    config.UI['bubble_min_speed'], 
                    config.UI['bubble_max_speed']
                ),
                'opacity': np.random.randint(100, 200)
            }
            bubbles.append(bubble)
        return bubbles
    
    def render_menu(self, screen, buttons, music_playing=True):
        """渲染主菜单 - 左中右布局"""
        # 填充背景
        screen.fill(self.colors['background'])
        
        # 绘制气泡装饰
        self._draw_bubbles(screen)
        
        # --- 顶部区域：标题和音乐状态 ---
        # 绘制标题
        title_text = self.title_font.render("Shark Kiss Adventure", True, self.colors['primary'])
        title_rect = title_text.get_rect(center=(config.SCREEN_WIDTH // 2, 60))
        screen.blit(title_text, title_rect)
        
        # 绘制副标题
        subtitle_text = self.score_font.render("Kiss the sharks with your lips!", True, self.colors['secondary'])
        subtitle_rect = subtitle_text.get_rect(center=(config.SCREEN_WIDTH // 2, 110))
        screen.blit(subtitle_text, subtitle_rect)
        
        # 绘制音乐状态在顶部右侧
        music_status = f"Music: {'ON' if music_playing else 'OFF'}"
        music_color = (100, 200, 100) if music_playing else (200, 100, 100)
        music_text = pygame.font.Font(None, 28).render(music_status, True, music_color)
        music_rect = music_text.get_rect(topright=(config.SCREEN_WIDTH - 20, 20))
        screen.blit(music_text, music_rect)
        
        # 绘制音乐提示
        music_hint = pygame.font.Font(None, 22).render("Press M to toggle", True, self.colors['secondary'])
        music_hint_rect = music_hint.get_rect(topright=(config.SCREEN_WIDTH - 20, 50))
        screen.blit(music_hint, music_hint_rect)
        
        # --- 左侧：游戏说明 ---
        instructions_title = self.instruction_font.render("Instructions:", True, self.colors['primary'])
        screen.blit(instructions_title, (50, 180))
        
        instructions = [
            "1. Stand in front of the camera",
            "2. Move your lips to kiss the sharks",
            "3. Get 1 point for each shark kissed",
            "4. Game time: 5 minutes",
            "",
            "How to play:",
            "• Make sure your face is clearly visible",
            "• Move close to the camera if needed",
            "• Try to 'kiss' the sharks by moving",
            "   your lips to touch them",
            "",
            "Tip:",
            "Sharks move randomly around the screen.",
            "Be quick and accurate with your kisses!"
        ]
        
        for i, line in enumerate(instructions):
            # 不同的颜色和样式
            if line.startswith("How to play:") or line.startswith("Tip:"):
                color = self.colors['accent']
                font_size = 26
            elif line.startswith("•"):
                color = self.colors['text']
                font_size = 24
            else:
                color = self.colors['text']
                font_size = 24
            
            inst_font = pygame.font.Font(None, font_size)
            inst_text = inst_font.render(line, True, color)
            screen.blit(inst_text, (70, 220 + i * 28))
        
        # 绘制分隔线
        separator_x = config.SCREEN_WIDTH // 2 + 100
        pygame.draw.line(screen, self.colors['highlight'], 
                        (separator_x, 180), 
                        (separator_x, config.SCREEN_HEIGHT - 150), 
                        2)
        
        # --- 右侧：按钮区域 ---
        buttons_start_x = separator_x + 50
        buttons_start_y = 200
        
        # 绘制按钮标题
        buttons_title = self.instruction_font.render("Game Controls:", True, self.colors['primary'])
        screen.blit(buttons_title, (buttons_start_x, 160))
        
        mouse_pos = pygame.mouse.get_pos()
        for i, button in enumerate(buttons):
            # 设置按钮位置（右侧区域）
            button["rect"].x = buttons_start_x
            button["rect"].y = buttons_start_y + i * 100
            
            # 检查鼠标悬停
            is_hovered = button["rect"].collidepoint(mouse_pos)
            
            # 根据按钮类型设置颜色
            if button["action"] == "toggle_music":
                # 音乐按钮根据状态显示不同颜色
                button_color = self.colors['accent'] if is_hovered else (
                    (100, 200, 100) if music_playing else (200, 100, 100)
                )
                button_text = "Toggle Music"
            else:
                button_color = self.colors['accent'] if is_hovered else self.colors['primary']
                button_text = button["text"]
            
            # 绘制按钮背景
            pygame.draw.rect(screen, button_color, button["rect"], border_radius=15)
            pygame.draw.rect(screen, self.colors['highlight'], button["rect"], 3, border_radius=15)
            
            # 绘制按钮文字
            button_render_text = self.button_font.render(button_text, True, (255, 255, 255))
            button_text_rect = button_render_text.get_rect(center=button["rect"].center)
            screen.blit(button_render_text, button_text_rect)
        
        # --- 底部：快捷键说明 ---
        shortcuts_y = config.SCREEN_HEIGHT - 120
        
        # 绘制快捷键标题
        shortcuts_title = pygame.font.Font(None, 30).render("Keyboard Shortcuts:", True, self.colors['primary'])
        screen.blit(shortcuts_title, (config.SCREEN_WIDTH // 2 - 150, shortcuts_y))
        
        shortcuts = [
            "SPACE / ENTER - Start Game",
            "ESC - Return to Menu",
            "R - Restart Game",
            "P - Pause/Continue",
            "M - Toggle Music"
        ]
        
        for i, shortcut in enumerate(shortcuts):
            shortcut_font = pygame.font.Font(None, 26)
            shortcut_text = shortcut_font.render(shortcut, True, self.colors['text'])
            # 两列布局
            col = i % 2
            row = i // 2
            x_pos = config.SCREEN_WIDTH // 2 - 150 + col * 300
            y_pos = shortcuts_y + 40 + row * 30
            screen.blit(shortcut_text, (x_pos, y_pos))
        
        # 绘制版本信息
        version_text = pygame.font.Font(None, 20).render(
            "Shark Kiss Adventure v1.0", True, self.colors['secondary']
        )
        version_rect = version_text.get_rect(bottomright=(config.SCREEN_WIDTH - 20, config.SCREEN_HEIGHT - 20))
        screen.blit(version_text, version_rect)
    
    def render_game_over_screen(self, screen, final_score, music_playing=True):
        """渲染游戏结束界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # 主容器
        container_width = 600
        container_height = 400
        container_x = (config.SCREEN_WIDTH - container_width) // 2
        container_y = (config.SCREEN_HEIGHT - container_height) // 2
        
        # 绘制容器背景
        pygame.draw.rect(screen, (40, 60, 120, 200), 
                        (container_x, container_y, container_width, container_height), 
                        border_radius=20)
        pygame.draw.rect(screen, self.colors['highlight'], 
                        (container_x, container_y, container_width, container_height), 
                        3, border_radius=20)
        
        # 游戏结束文字
        game_over_text = self.message_font.render(
            "Game Over!", True, (255, 255, 255)
        )
        game_over_rect = game_over_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 60)
        )
        screen.blit(game_over_text, game_over_rect)
        
        # 最终分数
        score_text = self.score_font.render(
            f"Final Score: {final_score}", 
            True, (255, 255, 255)
        )
        score_rect = score_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 130)
        )
        screen.blit(score_text, score_rect)
        
        # 绘制星星评级
        rating_y = container_y + 180
        if final_score >= 30:
            rating = "★★★★★ Expert Shark Kisser!"
            rating_color = (255, 215, 0)  # 金色
        elif final_score >= 20:
            rating = "★★★★ Great Job!"
            rating_color = (255, 255, 100)  # 黄色
        elif final_score >= 10:
            rating = "★★★ Good!"
            rating_color = (200, 200, 255)  # 浅蓝色
        elif final_score >= 5:
            rating = "★★ Not Bad"
            rating_color = (150, 200, 150)  # 浅绿色
        else:
            rating = "★ Keep Practicing!"
            rating_color = (255, 150, 150)  # 浅红色
        
        rating_text = pygame.font.Font(None, 32).render(rating, True, rating_color)
        rating_rect = rating_text.get_rect(center=(config.SCREEN_WIDTH // 2, rating_y))
        screen.blit(rating_text, rating_rect)
        
        # 操作提示
        controls_y = container_y + 230
        controls = [
            "Press R to restart game",
            "Press ESC to return to menu"
        ]
        
        for i, control in enumerate(controls):
            control_font = pygame.font.Font(None, 28)
            control_text = control_font.render(control, True, (255, 255, 255))
            control_rect = control_text.get_rect(center=(config.SCREEN_WIDTH // 2, controls_y + i * 40))
            screen.blit(control_text, control_rect)
        
        # 顶部显示音乐状态
        music_status = f"Music: {'ON' if music_playing else 'OFF'} (Press M to toggle)"
        music_color = (100, 200, 100) if music_playing else (200, 100, 100)
        music_text = pygame.font.Font(None, 28).render(music_status, True, music_color)
        music_rect = music_text.get_rect(center=(config.SCREEN_WIDTH // 2, 30))
        screen.blit(music_text, music_rect)
    
    def render_pause_screen(self, screen, music_playing=True):
        """渲染暂停界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        # 主容器
        container_width = 500
        container_height = 300
        container_x = (config.SCREEN_WIDTH - container_width) // 2
        container_y = (config.SCREEN_HEIGHT - container_height) // 2
        
        # 绘制容器背景
        pygame.draw.rect(screen, (40, 80, 140, 200), 
                        (container_x, container_y, container_width, container_height), 
                        border_radius=20)
        pygame.draw.rect(screen, self.colors['highlight'], 
                        (container_x, container_y, container_width, container_height), 
                        3, border_radius=20)
        
        # 暂停文字
        pause_text = self.message_font.render(
            "Game Paused", True, (255, 255, 255)
        )
        pause_rect = pause_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 60)
        )
        screen.blit(pause_text, pause_rect)
        
        # 操作提示
        controls_y = container_y + 130
        controls = [
            "Press P to continue playing",
            "Press ESC to return to menu"
        ]
        
        for i, control in enumerate(controls):
            control_font = pygame.font.Font(None, 28)
            control_text = control_font.render(control, True, (255, 255, 255))
            control_rect = control_text.get_rect(center=(config.SCREEN_WIDTH // 2, controls_y + i * 40))
            screen.blit(control_text, control_rect)
        
        # 顶部显示音乐状态
        music_status = f"Music: {'ON' if music_playing else 'OFF'} (Press M to toggle)"
        music_color = (100, 200, 100) if music_playing else (200, 100, 100)
        music_text = pygame.font.Font(None, 28).render(music_status, True, music_color)
        music_rect = music_text.get_rect(center=(config.SCREEN_WIDTH // 2, 30))
        screen.blit(music_text, music_rect)
    
    def render_camera_error(self, screen):
        """渲染摄像头错误界面"""
        # 填充背景
        screen.fill(self.colors['background'])
        
        # 错误容器
        container_width = 600
        container_height = 300
        container_x = (config.SCREEN_WIDTH - container_width) // 2
        container_y = (config.SCREEN_HEIGHT - container_height) // 2
        
        # 绘制容器背景
        pygame.draw.rect(screen, (140, 60, 60, 200), 
                        (container_x, container_y, container_width, container_height), 
                        border_radius=20)
        pygame.draw.rect(screen, (255, 100, 100), 
                        (container_x, container_y, container_width, container_height), 
                        3, border_radius=20)
        
        # 错误图标
        error_icon = pygame.font.Font(None, 80).render("⚠", True, (255, 200, 100))
        error_icon_rect = error_icon.get_rect(center=(config.SCREEN_WIDTH // 2, container_y + 70))
        screen.blit(error_icon, error_icon_rect)
        
        # 错误信息
        error_text = self.message_font.render(
            "Camera Error", True, (255, 200, 200)
        )
        error_rect = error_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 140)
        )
        screen.blit(error_text, error_rect)
        
        # 提示信息
        hint_text = self.score_font.render(
            "Please check your camera connection", True, (255, 255, 255)
        )
        hint_rect = hint_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 190)
        )
        screen.blit(hint_text, hint_rect)
        
        # 返回菜单提示
        menu_text = self.score_font.render(
            "Press ESC to return to menu", True, (255, 255, 255)
        )
        menu_rect = menu_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, container_y + 240)
        )
        screen.blit(menu_text, menu_rect)
    
    def render(self, game, frame, music_playing=True):
        """渲染游戏界面"""
        # 获取原始帧大小
        original_height, original_width = frame.shape[:2]
        
        # 将OpenCV帧转换为PyGame表面
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # 将摄像头帧缩放到游戏窗口大小
        scaled_frame = cv2.resize(frame_rgb, 
                                 (config.SCREEN_WIDTH, config.SCREEN_HEIGHT),
                                 interpolation=cv2.INTER_LINEAR)
        
        frame_surface = pygame.surfarray.make_surface(scaled_frame.swapaxes(0, 1))
        
        # 创建游戏界面表面
        screen = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        
        # 绘制背景
        screen.fill(self.colors['background'])
        
        # 绘制气泡装饰
        self._draw_bubbles(screen)
        
        # 绘制摄像头画面（半透明覆盖）
        frame_surface.set_alpha(180)
        screen.blit(frame_surface, (0, 0))
        
        # 绘制鲨鱼
        for shark in game.sharks:
            shark.draw(screen)
        
        # 绘制UI元素
        self._draw_ui(screen, game, music_playing)
        
        return screen
    
    def _draw_bubbles(self, surface):
        """绘制气泡装饰"""
        for bubble in self.bubbles:
            # 更新气泡位置
            bubble['y'] -= bubble['speed']
            if bubble['y'] < -bubble['radius']:
                bubble['y'] = config.SCREEN_HEIGHT + bubble['radius']
                bubble['x'] = np.random.randint(0, config.SCREEN_WIDTH)
            
            # 绘制气泡
            color = self.colors['bubble']
            if len(color) == 4:
                # 创建带透明度的surface
                temp_surface = pygame.Surface((bubble['radius']*2, bubble['radius']*2), pygame.SRCALPHA)
                pygame.draw.circle(temp_surface, color, 
                                 (bubble['radius'], bubble['radius']), 
                                 bubble['radius'], 2)
                surface.blit(temp_surface, 
                           (int(bubble['x'] - bubble['radius']), 
                            int(bubble['y'] - bubble['radius'])))
            else:
                pygame.draw.circle(surface, color[:3], 
                                 (int(bubble['x']), int(bubble['y'])), 
                                 bubble['radius'], 2)
            
            # 气泡高光
            highlight_radius = bubble['radius'] // 3
            pygame.draw.circle(surface, (255, 255, 255), 
                             (int(bubble['x'] - bubble['radius']//3), 
                              int(bubble['y'] - bubble['radius']//3)), 
                             highlight_radius)
    
    def _draw_ui(self, surface, game, music_playing=True):
        """绘制游戏UI"""
        state = game.get_game_state()
        
        # --- 顶部区域：音乐状态 ---
        music_status = f"Background Music: {'ON' if music_playing else 'OFF'}"
        music_color = (100, 200, 100) if music_playing else (200, 100, 100)
        music_text = pygame.font.Font(None, 28).render(
            f"{music_status} (Press M)", 
            True, music_color
        )
        music_rect = music_text.get_rect(center=(config.SCREEN_WIDTH // 2, 25))
        surface.blit(music_text, music_rect)
        
        # --- 左上角：游戏状态 ---
        # 绘制分数
        score_text = self.score_font.render(f"Score: {state['score']}", 
                                           True, self.colors['text'])
        surface.blit(score_text, (20, 60))
        
        # 绘制计时器
        minutes = state['time_left'] // 60
        seconds = state['time_left'] % 60
        
        # 时间少于30秒时改变颜色
        timer_color = self.colors['timer_warning'] if state['time_left'] < 30 else self.colors['text']
        
        timer_text = self.timer_font.render(f"Time: {minutes:02d}:{seconds:02d}", 
                                           True, timer_color)
        surface.blit(timer_text, (20, 100))
        
        # 绘制鲨鱼数量
        sharks_text = self.score_font.render(f"Sharks: {state['sharks_count']}", 
                                            True, self.colors['text'])
        surface.blit(sharks_text, (20, 140))
        
        # --- 顶部中央：游戏标题 ---
        title_text = self.title_font.render("Shark Kiss Adventure", True, self.colors['primary'])
        title_rect = title_text.get_rect(center=(config.SCREEN_WIDTH // 2, 70))
        surface.blit(title_text, title_rect)
        
        # --- 游戏提示 ---
        if state.get('is_paused', False):
            # 暂停状态提示
            pause_bg = pygame.Surface((300, 60), pygame.SRCALPHA)
            pause_bg.fill((255, 100, 100, 180))
            surface.blit(pause_bg, (config.SCREEN_WIDTH // 2 - 150, 120))
            
            pause_text = self.score_font.render("GAME PAUSED", True, (255, 255, 255))
            pause_rect = pause_text.get_rect(center=(config.SCREEN_WIDTH // 2, 150))
            surface.blit(pause_text, pause_rect)
        
        # 得分提示
        if state.get('just_scored', False):
            # 得分动画效果
            score_popup = pygame.font.Font(None, 48).render("+1 Point!", True, (255, 215, 0))
            score_popup_rect = score_popup.get_rect(center=(config.SCREEN_WIDTH // 2, 200))
            surface.blit(score_popup, score_popup_rect)
        
        # --- 底部：快捷键栏 ---
        shortcut_bar = pygame.Surface((config.SCREEN_WIDTH, 40), pygame.SRCALPHA)
        shortcut_bar.fill((0, 0, 0, 150))
        surface.blit(shortcut_bar, (0, config.SCREEN_HEIGHT - 40))
        
        shortcuts = [
            "ESC: Menu",
            "R: Restart",
            "P: Pause",
            "M: Toggle Music"
        ]
        
        shortcut_spacing = config.SCREEN_WIDTH // (len(shortcuts) + 1)
        for i, shortcut in enumerate(shortcuts):
            shortcut_font = pygame.font.Font(None, 24)
            shortcut_text = shortcut_font.render(shortcut, True, (255, 255, 255))
            shortcut_rect = shortcut_text.get_rect(
                center=(shortcut_spacing * (i + 1), config.SCREEN_HEIGHT - 20)
            )
            surface.blit(shortcut_text, shortcut_rect)
        
        # --- 右下角：游戏进度 ---
        progress_width = 200
        progress_height = 15
        progress_x = config.SCREEN_WIDTH - progress_width - 20
        progress_y = config.SCREEN_HEIGHT - 70
        
        # 进度条背景
        pygame.draw.rect(surface, (100, 100, 100), 
                        (progress_x, progress_y, progress_width, progress_height))
        
        # 进度条前景（时间进度）
        time_progress = max(0, min(1, state['time_left'] / config.GAME_DURATION))
        progress_fill_width = int(progress_width * time_progress)
        
        # 根据剩余时间改变颜色
        if time_progress > 0.5:
            progress_color = (100, 200, 100)  # 绿色
        elif time_progress > 0.25:
            progress_color = (255, 200, 100)  # 黄色
        else:
            progress_color = (255, 100, 100)  # 红色
            
        pygame.draw.rect(surface, progress_color, 
                        (progress_x, progress_y, progress_fill_width, progress_height))
        
        # 进度条文字
        progress_text = pygame.font.Font(None, 20).render(
            f"Time: {int(state['time_left'])}/{config.GAME_DURATION}s", 
            True, (255, 255, 255)
        )
        surface.blit(progress_text, (progress_x, progress_y - 25))
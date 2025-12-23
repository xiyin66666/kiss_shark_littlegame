"""
鲨鱼亲吻游戏 - 配置文件
"""

# 游戏窗口设置
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
GAME_TITLE = "Shark Kiss Adventure"  # 改为英文
FPS = 30  # 帧率

# 游戏规则设置
GAME_DURATION = 300  # 游戏时长（秒），5分钟
MAX_SHARKS = 8  # 同时存在的最大鲨鱼数量
SHARK_SPAWN_INTERVAL = 2  # 鲨鱼生成间隔（秒）
INITIAL_SHARKS = 3  # 初始鲨鱼数量

# 颜色配置（蓝色系）
COLORS = {
    'background': (173, 216, 230),      # 浅蓝色背景
    'primary': (30, 144, 255),          # 道奇蓝 - 主要颜色
    'secondary': (100, 149, 237),       # 矢车菊蓝 - 次要颜色
    'accent': (0, 191, 255),            # 深天蓝 - 强调色
    'text': (25, 25, 112),              # 午夜蓝 - 文字颜色
    'highlight': (135, 206, 250),       # 浅天蓝 - 高亮颜色
    'timer_warning': (255, 140, 0),     # 橙色 - 时间警告
    'shark_min': (100, 150, 200),       # 鲨鱼最小颜色值
    'shark_max': (200, 220, 255),       # 鲨鱼最大颜色值
    'lip_color': (255, 105, 180),       # 嘴唇颜色（粉红色）
    'lip_outer': (255, 182, 193),       # 嘴唇外圈颜色
    'bubble': (255, 255, 255, 150),     # 气泡颜色（半透明白色）
}

# 鲨鱼设置
SHARK = {
    'min_width': 100,      # 最小宽度
    'max_width': 140,      # 最大宽度
    'min_height': 70,      # 最小高度
    'max_height': 90,      # 最大高度
    'min_speed': 0.5,      # 最小移动速度
    'max_speed': 1.5,      # 最大移动速度
    'turn_interval_min': 60,    # 最小转向间隔（帧）
    'turn_interval_max': 180,   # 最大转向间隔（帧）
    'eye_radius': 8,       # 眼睛半径
    'pupil_radius': 4,     # 瞳孔半径
    'min_scale': 0.8,      # 最小缩放比例
    'max_scale': 1.2,      # 最大缩放比例
}

# 玩家设置
PLAYER = {
    'lip_radius': 15,      # 嘴唇检测半径
    'detection_confidence': 0.5,  # 检测置信度
    'tracking_confidence': 0.5,   # 跟踪置信度
    'min_face_distance': 0.3,     # 最小面部距离（相对屏幕高度）
    'max_face_distance': 0.7,     # 最大面部距离（相对屏幕高度）
}

# 摄像头设置
CAMERA = {
    'index': 0,            # 摄像头索引（0为默认摄像头）
    'width': 1280,         # 摄像头宽度
    'height': 720,         # 摄像头高度
    'fps': 30,             # 摄像头帧率
    'flip_horizontal': True,  # 水平翻转画面
}

# 界面设置
UI = {
    'title_font_size': 48,
    'score_font_size': 36,
    'timer_font_size': 32,
    'message_font_size': 42,
    'instruction_font_size': 24,
    'button_font_size': 36,
    'bubble_count': 20,    # 气泡数量
    'bubble_min_radius': 5,   # 气泡最小半径
    'bubble_max_radius': 20,  # 气泡最大半径
    'bubble_min_speed': 0.1,  # 气泡最小速度
    'bubble_max_speed': 0.5,  # 气泡最大速度
    'menu_button_width': 300,  # 菜单按钮宽度
    'menu_button_height': 80,  # 菜单按钮高度
    'menu_button_spacing': 100,  # 菜单按钮间距
}

# 游戏状态
class GameState:
    RUNNING = "running"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    MENU = "menu"

# 字体设置
FONT_CONFIG = {
    'default': None,  # 使用系统默认字体
    'fallback': 'arial',  # 备用字体
    'title': None,    # 标题字体
    'button': None,   # 按钮字体
    'score': None,    # 分数字体
}

# 调试设置
DEBUG = {
    'show_fps': False,           # 显示帧率
    'show_landmarks': False,     # 显示面部关键点
    'show_bounding_box': False,  # 显示边界框（包括鲨鱼的碰撞区域）
    'show_shark_mouth': False,   # 显示鲨鱼嘴部位置
    'show_collision_area': False, # 显示碰撞区域
    'print_detection_info': False, # 打印检测信息
    'log_game_state': False,     # 记录游戏状态
}

# 音效设置
AUDIO = {
    'background_volume': 0.3,    # 背景音乐音量
    'effect_volume': 0.5,        # 音效音量
    'kiss_volume': 0.7,          # 亲吻音效音量
    'click_volume': 0.6,         # 点击音效音量
}

# 资源路径
ASSET_PATHS = {
    'sounds': 'assets/sounds/',
    'shark_image': 'assets/shark.png',  # 鲨鱼图片路径
    'sharks_folder': 'assets/sharks/',  # 鲨鱼图片文件夹
    'fonts': 'assets/fonts/',
}

# 游戏消息 - 改为英文
MESSAGES = {
    'welcome': "Welcome to Shark Kiss Adventure!",
    'instructions': [
        "Instructions:",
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
    ],
    'game_over': "Game Over!",
    'final_score': "Final Score: {}",
    'restart': "Press R to restart game",
    'paused': "Game Paused - Press P to continue",
    'camera_error': "Camera Error - Please check your camera connection",
    'shark_kissed': "+1 Point!",
}

# 键盘快捷键
KEYBOARD_SHORTCUTS = {
    'start_game': ['SPACE', 'ENTER'],
    'return_to_menu': 'ESC',
    'restart_game': 'R',
    'pause_game': 'P',
    'toggle_music': 'M',
    'toggle_debug': 'D',
    'switch_camera': 'C',
}

# 评分系统
SCORING = {
    'points_per_kiss': 1,
    'expert_threshold': 30,  # 专家级分数阈值
    'great_threshold': 20,   # 优秀级分数阈值
    'good_threshold': 10,    # 良好级分数阈值
    'fair_threshold': 5,     # 一般级分数阈值
}

# 检查配置有效性
def validate_config():
    """验证配置的有效性"""
    errors = []
    warnings = []
    
    # 检查颜色配置
    for color_name, color_value in COLORS.items():
        if not isinstance(color_value, (tuple, list)):
            errors.append(f"颜色配置 {color_name} 必须是元组或列表")
        elif len(color_value) not in [3, 4]:
            errors.append(f"颜色配置 {color_name} 必须是RGB或RGBA格式")
        elif any(not isinstance(c, int) for c in color_value):
            errors.append(f"颜色配置 {color_name} 的值必须是整数")
        elif any(c < 0 or c > 255 for c in color_value[:3]):
            errors.append(f"颜色配置 {color_name} 的RGB值必须在0-255之间")
    
    # 检查鲨鱼配置
    if SHARK['min_width'] > SHARK['max_width']:
        errors.append("鲨鱼最小宽度不能大于最大宽度")
    if SHARK['min_height'] > SHARK['max_height']:
        errors.append("鲨鱼最小高度不能大于最大高度")
    if SHARK['min_speed'] > SHARK['max_speed']:
        errors.append("鲨鱼最小速度不能大于最大速度")
    if SHARK['turn_interval_min'] > SHARK['turn_interval_max']:
        errors.append("鲨鱼最小转向间隔不能大于最大转向间隔")
    if SHARK['min_scale'] > SHARK['max_scale']:
        errors.append("鲨鱼最小缩放比例不能大于最大缩放比例")
    
    # 检查游戏时长
    if GAME_DURATION <= 0:
        errors.append("游戏时长必须大于0")
    
    # 检查屏幕尺寸
    if SCREEN_WIDTH <= 0 or SCREEN_HEIGHT <= 0:
        errors.append("屏幕尺寸必须大于0")
    
    # 检查帧率
    if FPS <= 0:
        errors.append("帧率必须大于0")
    
    # 检查音效音量
    for audio_name, audio_value in AUDIO.items():
        if not 0 <= audio_value <= 1:
            warnings.append(f"音效配置 {audio_name} 的值应该在0-1之间，当前值: {audio_value}")
    
    # 检查玩家配置
    if not 0 <= PLAYER['detection_confidence'] <= 1:
        warnings.append(f"检测置信度应该在0-1之间，当前值: {PLAYER['detection_confidence']}")
    if not 0 <= PLAYER['tracking_confidence'] <= 1:
        warnings.append(f"跟踪置信度应该在0-1之间，当前值: {PLAYER['tracking_confidence']}")
    
    # 输出结果
    if errors:
        print("配置错误:")
        for error in errors:
            print(f"  - {error}")
        return False
    
    if warnings:
        print("配置警告:")
        for warning in warnings:
            print(f"  - {warning}")
        print("\n警告不会阻止程序运行，但可能会影响游戏体验。")
    
    return True

# 获取配置信息
def get_config_info():
    """获取配置信息"""
    info = {
        'screen_size': f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}",
        'game_duration': f"{GAME_DURATION}秒 ({GAME_DURATION//60}分钟)",
        'max_sharks': MAX_SHARKS,
        'fps': FPS,
        'camera_resolution': f"{CAMERA['width']}x{CAMERA['height']}",
        'debug_mode': any(DEBUG.values()),
    }
    return info

# 测试配置
if __name__ == "__main__":
    print("=" * 50)
    print("鲨鱼亲吻游戏 - 配置验证")
    print("=" * 50)
    
    if validate_config():
        print("\n✓ 配置验证通过！")
        print("\n配置信息:")
        info = get_config_info()
        for key, value in info.items():
            print(f"  {key}: {value}")
    else:
        print("\n✗ 配置验证失败，请检查配置！")
    
    print("\n" + "=" * 50)
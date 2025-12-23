# 🦈 Shark Kiss Adventure

一个使用 OpenCV 和 MediaPipe 实现的互动计算机视觉游戏。玩家通过摄像头捕捉画面，用嘴唇亲吻屏幕上随机游动的鲨鱼来得分。

## ✨ 游戏特色
*   **实时嘴唇检测**：使用 MediaPipe 准确捕捉玩家嘴唇位置。
*   **卡通化鲨鱼**：蓝色系可爱的鲨鱼在屏幕上随机移动。
*   **音效与背景音乐**：包含亲吻音效、按钮音效和背景音乐。
*   **完整的游戏流程**：包含开始菜单、游戏主循环、计时和分数结算。

## 🛠️ 如何运行
1.  **安装依赖**：确保已安装 Python 3.8+，然后运行：
    ```
    pip install -r requirements.txt
    ```
2.  **运行游戏**：
    ```
    python main.py
    ```
3.  **游戏准备**：确保你的摄像头已连接并工作正常。

## 📁 项目结构
```
kiss_shark_littlegame/
├── main.py                 # 游戏主入口，管理游戏状态和主循环
├── config.py               # 游戏配置文件（窗口大小、颜色、规则等）
├── game_engine.py          # 游戏核心逻辑（得分、计时、鲨鱼与玩家管理）
├── shark.py                # 鲨鱼类，定义移动、绘制和碰撞逻辑
├── player.py               # 玩家类，使用MediaPipe进行嘴唇检测
├── camera_manager.py       # 摄像头管理类
├── ui_renderer.py          # 游戏界面渲染器（菜单、UI元素、文本）
├── requirements.txt        # Python依赖包列表
├── README.md               # 本说明文件
├── .gitignore              # Git忽略文件配置
└── assets/                 # 游戏资源文件夹
    ├── sharks/
    │   └── shark.png       # 游戏中的鲨鱼图片
    └── sounds/             # 游戏音效
        ├── background.wav  # 背景音乐
        ├── kiss.mp3        # 亲吻成功音效
        └── click.mp3       # 按钮点击音效
```

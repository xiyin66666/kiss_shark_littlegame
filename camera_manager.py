import cv2
import config

class CameraManager:
    def __init__(self, camera_index=None):
        # 使用配置中的摄像头索引，如果未指定则使用配置的默认值
        if camera_index is None:
            camera_index = config.CAMERA['index']
        
        self.camera_index = camera_index
        self.cap = cv2.VideoCapture(camera_index)
        
        # 使用配置中的摄像头参数
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA['width'])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA['height'])
        self.cap.set(cv2.CAP_PROP_FPS, config.CAMERA['fps'])
        
        # 检查摄像头是否成功打开
        if not self.cap.isOpened():
            # 尝试不同的摄像头索引
            print(f"无法打开摄像头 {camera_index}，尝试其他索引...")
            self._try_other_cameras()
    
    def _try_other_cameras(self):
        """尝试不同的摄像头索引"""
        for i in range(5):  # 尝试前5个摄像头
            if i != self.camera_index:
                self.cap = cv2.VideoCapture(i)
                if self.cap.isOpened():
                    print(f"成功打开摄像头 {i}")
                    self.camera_index = i
                    # 重新设置摄像头参数
                    self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA['width'])
                    self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA['height'])
                    self.cap.set(cv2.CAP_PROP_FPS, config.CAMERA['fps'])
                    return
        
        # 如果所有摄像头都失败，使用默认摄像头
        print("无法打开任何摄像头，请检查摄像头连接")
        self.cap = cv2.VideoCapture(0)
        if self.cap.isOpened():
            print("使用默认摄像头（索引0）")
            self.camera_index = 0
    
    def get_frame(self):
        """获取摄像头帧"""
        ret, frame = self.cap.read()
        if ret:
            # 根据配置决定是否水平翻转画面
            if config.CAMERA['flip_horizontal']:
                frame = cv2.flip(frame, 1)
            return frame
        else:
            # 尝试重新初始化摄像头
            print("无法获取帧，尝试重新初始化摄像头...")
            self.cap.release()
            self.cap = cv2.VideoCapture(self.camera_index)
            return None
    
    def release(self):
        """释放摄像头资源"""
        if self.cap:
            self.cap.release()
    
    def switch_camera(self, camera_index):
        """切换摄像头"""
        self.release()
        self.camera_index = camera_index
        self.cap = cv2.VideoCapture(camera_index)
        if self.cap.isOpened():
            # 设置摄像头参数
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA['width'])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA['height'])
            self.cap.set(cv2.CAP_PROP_FPS, config.CAMERA['fps'])
            return True
        else:
            print(f"无法打开摄像头 {camera_index}")
            return False
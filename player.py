import cv2
import mediapipe as mp
import numpy as np
import config

class Player:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=config.PLAYER['detection_confidence'],
            min_tracking_confidence=config.PLAYER['tracking_confidence']
        )
        
        # 嘴唇关键点索引（MediaPipe面部网格）
        self.lips_indices = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 
                            291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
        
        # 嘴唇位置
        self.lip_position = None
        self.lip_detected = False
    
    def detect_lips(self, frame):
        """检测嘴唇位置并返回缩放后的坐标"""
        original_height, original_width = frame.shape[:2]
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        self.lip_detected = False
        self.lip_position = None
        
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # 计算嘴唇区域中心
                lip_points = []
                for idx in self.lips_indices:
                    landmark = face_landmarks.landmark[idx]
                    h, w, _ = frame.shape
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    lip_points.append([x, y])
                
                if lip_points:
                    lip_points = np.array(lip_points)
                    original_position = np.mean(lip_points, axis=0).astype(int)
                    
                    # 计算缩放比例
                    scale_x = config.SCREEN_WIDTH / original_width
                    scale_y = config.SCREEN_HEIGHT / original_height
                    
                    # 计算缩放后的坐标
                    scaled_x = int(original_position[0] * scale_x)
                    scaled_y = int(original_position[1] * scale_y)
                    
                    self.lip_position = (scaled_x, scaled_y)
                    self.lip_detected = True
                    break
        
        return self.lip_position, self.lip_detected
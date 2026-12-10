import arcade
import cv2
from PIL import Image

class VideoBackground:
    """This Class allows for the looped video to appear in the background of our screens, Arcade does not support video playback so we must split the video into multiple frams to be played"""
    
    def __init__(self, path, width, height):
        self.capture = cv2.VideoCapture(path)
        #file not found
        if not self.capture.isOpened():
            raise FileNotFoundError(f"Could not open video file: {path}")
        self.size = (int(width), int(height))
        fps = self.capture.get(cv2.CAP_PROP_FPS) or 24
        self.frame_time = 1.0/fps
        self.timer = 0.0
        
        #loads and centers sprite for background
        self.sprite = arcade.Sprite(self._read_texture())
        self.sprite.center_x = width / 2
        self.sprite.center_y = height / 2
        self.sprites = arcade.SpriteList()
        self.sprites.append(self.sprite)
        
    def _read_texture(self):
        ok, frame = self.capture.read()
        #loops file
        if not ok:
            self.capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ok, frame = self.capture.read()
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
        image = Image.fromarray(frame)
        #corrects size of each image being displayed
        if image.size != self.size:
            image = image.resize(self.size)
        return arcade.Texture(image)
    
    def update(self, delta_time):
        self.timer += delta_time
        if self.timer >= self.frame_time:
            self.timer -= self.frame_time
            self.sprite.texture = self._read_texture()
            
    def draw(self):
        self.sprites.draw()
        
        
        
        
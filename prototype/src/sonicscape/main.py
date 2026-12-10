import arcade

from src.sonicscape.frontend.ScreenViews import SignInScreen
from src.sonicscape.frontend.background import VideoBackground
from src.sonicscape.database.db import init_db

WIDTH, HEIGHT, TITLE = 960, 600, "SonicScape"

def main():
    window = arcade.Window(WIDTH, HEIGHT, TITLE)
    window.background = VideoBackground("src/sonicscape/frontend/background.mp4", window.width, window.height)
    init_db()   #creates user table if it doesnt exist.
    window.show_view(SignInScreen())
    arcade.run()
    
if __name__ == "__main__":
    main()

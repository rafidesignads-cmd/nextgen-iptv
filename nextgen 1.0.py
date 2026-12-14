from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

# Default Theme Colors (Red, White, Black)
COLOR_BG = (0.035, 0.035, 0.043, 1)  # #09090b
COLOR_CARD_RED = (0.862, 0.149, 0.149, 1)  # #dc2626
COLOR_CARD_BLACK = (0.094, 0.094, 0.109, 1) # #18181b
COLOR_CARD_WHITE = (0.957, 0.957, 0.961, 1)  # #f4f4f5
COLOR_TEXT = (1, 1, 1, 1)

Window.clearcolor = COLOR_BG

class IPTVHomeScreen(BoxLayout):
    def __init__(self, **kwargs):
        super(IPTVHomeScreen, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 15

        # Top Header
        header = BoxLayout(size_hint_y=0.1, spacing=10)
        header.add_widget(Label(text="[color=ff0000]CK PLAYERS[/color] IPTV", markup=True, font_size='24sp', halign='left'))
        header.add_widget(Button(text="Home", size_hint_x=0.2))
        header.add_widget(Button(text="Favorites", size_hint_x=0.2))
        header.add_widget(Button(text="Playlists", size_hint_x=0.2))
        self.add_widget(header)

        # Main Grid Area
        main_layout = BoxLayout(orientation='horizontal', spacing=15)

        # Left Big Box (Default Live TV Player)
        left_box = BoxLayout(orientation='vertical', size_hint_x=0.4, canvas.before=...)
        # You can integrate Plyer or Kivy's Video player here for streaming
        player_label = Label(text="LIVE TV (Default Player)\nPlaying Locked Channel", halign='center', color=COLOR_TEXT)
        left_box.add_widget(player_label)
        change_btn = Button(text="Change Channel", size_hint_y=0.2, background_color=COLOR_CARD_RED)
        left_box.add_widget(change_btn)
        
        main_layout.add_widget(left_box)

        # Right Tiles (2 Rows)
        right_layout = BoxLayout(orientation='vertical', spacing=15, size_hint_x=0.6)

        # Row 1: LIVE TV & MOVIES
        r1 = BoxLayout(spacing=15)
        r1.add_widget(self.create_tile("LIVE TV", "Explore channels", COLOR_CARD_RED))
        r1.add_widget(self.create_tile("MOVIES", "Discover stories", COLOR_CARD_BLACK))
        right_layout.add_widget(r1)

        # Row 2: SERIES & OTHERS
        r2 = BoxLayout(spacing=15)
        r2.add_widget(self.create_tile("SERIES", "Catch up / Shows", COLOR_CARD_WHITE))
        r2.add_widget(self.create_tile("MULTISCREEN", "Multi view", COLOR_CARD_BLACK))
        right_layout.add_widget(r2)

        main_layout.add_widget(right_layout)
        self.add_widget(main_layout)

    def create_tile(self, title, subtitle, bg_color):
        tile = Button(background_color=bg_color, text=f"{title}\n{subtitle}", halign='center')
        return tile

class CKPlayersApp(App):
    def build(self):
        return IPTVHomeScreen()

if __name__ == '__main__':
    CKPlayersApp().run()
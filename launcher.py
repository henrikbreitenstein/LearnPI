import kivy

import platform
import Learn
import Main_menu_screen
import Options
import SeePi
import Test
import Timeattack
import achievements
import keypad_options_screen as keypad_opt
import layout_options_screen as layout_opt
import color_options_screen as colors

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import Metrics
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import NoTransition, Screen, ScreenManager
from kivy.storage.jsonstore import JsonStore


class LearnPi(App):

    def __init__(self):
        App.__init__(self)
        self.store = JsonStore('settings.json')
        gs = self.store.get('data')['gs']
        gs['number_opened'] += 1
        self.main_bus = {
           'gs' : gs,
           'vibrate' : None,
            'change' : 0
        }

    def save_settings(self):
        self.store.put('data', gs=self.main_bus['gs'])

    def on_pause(self):
        self.save_settings()
        return True

    def build(self):
        if platform.system() == 'Windows':
            Window.size = (1080/2, 1920/2)
        sm = ScreenManager(transition=NoTransition())
        self.main_bus['sm'] = sm

        screens = [
            Options.create(self.main_bus),
            Learn.create(self.main_bus),
            SeePi.create(self.main_bus),
            Test.create(self.main_bus),
            Timeattack.create(self.main_bus),
            achievements.create(self.main_bus),
            keypad_opt.create(self.main_bus),
            layout_opt.create(self.main_bus),
            colors.create(self.main_bus)
        ]

        for screen in screens:
            sm.add_widget(screen)

        main_screen = Main_menu_screen.create(self.main_bus)
        sm.add_widget(main_screen)
        sm.current = 'menu_screen'
        return sm

if __name__ == '__main__':
    app = LearnPi()
    app.run()
    app.save_settings()

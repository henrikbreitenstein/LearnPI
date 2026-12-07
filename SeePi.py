from functools import partial
from os import walk

from kivy.clock import Clock
import Main_menu_screen
import Test

from kivy.metrics import Metrics
from kivy.uix.screenmanager import Screen
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput


def split_in_groups(decimals, grouping):
    dec_str = str(decimals)
    ret_str = dec_str[:grouping]
    for i, num in enumerate(dec_str[grouping:]):
        if i%grouping == 0:
            ret_str+=' '
        ret_str += num
    return ret_str

class to_main_button(Button):

    def __init__(self, main_bus):
        Button.__init__(self)
        self.size_hint = 1, 0.1
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Main menu'
        
    def on_press(self):
        self.main_bus['sm'].current = 'menu_screen'

class ToScreenButton(Button):

    def __init__(self, main_bus, text, screen):
        Button.__init__(self)
        self.size_hint = 1, 0.1
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        self.screen = screen
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = text
        
    def on_press(self):
        self.main_bus['sm'].current = self.screen

class PiScreen(Screen):

    def __init__(self, sm, gs, pi_text, refresh):
        Screen.__init__(self)
        self.pi_text = pi_text   
        self.gs = gs
        self.sm = sm
        self.i = 0
        self.refresh = refresh

    def mark(self, where):
        
        if where == 'learn_start':
            self.pi_text.mark_index(self.gs['learn_start_at'])
        else:
            self.pi_text.mark_index(self.gs['last_current'])

    def on_leave(self):
        self.pi_text.cancel_selection()

class pi_text(TextInput):

    def __init__(
            self,
            main_bus
        ):
        TextInput.__init__(self)
        self.text = split_in_groups(main_bus['gs']['pi_decimals'], main_bus['gs']['SeePi_grouping'])
        self.font_size = main_bus['gs']['SeePi_font_size']*Metrics.sp
        self.multiline = True
        self.cursor_color = [0,0,0,0]
        self.selection_color = main_bus['gs']['text_color']
        self.selection_color[3] = 0.5
        self.readonly=True
        self.allow_copy = False
        self.size_hint = 1, None
        self.height = (len(self._lines) +1)*self.line_height
        self.background_color = [0,0,0,0]
        self.foreground_color = main_bus['gs']['text_color']

    def mark_index(self, index):
        i = 0
        spaces = 0
        for char in self.text:
            if char == ' ':
                spaces += 1
            if i >= index + spaces:
                break
            else:
                i+=1
        self.select_text(index+spaces, index+spaces+1)

    def on_double_tap(self):
        self.cancel_selection()

class pi_scroll(ScrollView):

    def __init__(self):
        ScrollView.__init__(self)
        self.do_scroll_x = False
        self.bar_width = 0

def refresh(main_bus, opts, labels, pi_text):
    
    pi_text.text = split_in_groups(main_bus['gs']['pi_decimals'], main_bus['gs']['SeePi_grouping'])
    pi_text.font_size = main_bus['gs']['SeePi_font_size']*Metrics.sp
    pi_text.foreground_color = main_bus['gs']['text_color']

    for opt in opts:
        opt.background_color = main_bus['gs']['opt_background_color']
        opt.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        opt.color = main_bus['gs']['text_color']

    for label in labels:
        label.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        label.color = main_bus['gs']['text_color']

def create(main_bus):

    
    scroll = pi_scroll()
    pi = pi_text(main_bus)
    scroll.add_widget(pi)
    opts = []
    labels = []
    update = partial(refresh, main_bus, opts, labels, pi)
    screen = PiScreen(main_bus['sm'], main_bus['gs'], pi, update)
    main_grid = GridLayout(rows=3, padding=[10*Metrics.dp], spacing=5*Metrics.dp)
    main_grid.add_widget(scroll)

    games_grid = GridLayout(
        size_hint_y = 0.1,
        cols=3,
        spacing=5*Metrics.dp,
    )
    
    to_time = ToScreenButton(main_bus, '', 'time_screen')
    if main_bus['gs']['Time_Attack']:
        to_time.text = 'Time Attack'
    else:
        to_time.on_press = lambda : None
        to_time.background_color[3] = 0.5
        to_time.text = 'Locked'


    games_buttons = [
        ToScreenButton(main_bus, 'Learn', 'Learn_screen'),
        ToScreenButton(main_bus, 'Unlimited', 'test_screen'),
        to_time
    ]

    for game in games_buttons:
        games_grid.add_widget(game)
        opts.append(game)
    
    to_main = to_main_button(main_bus)
    opts.append(to_main)
    main_grid.add_widget(games_grid)
    main_grid.add_widget(to_main)
    screen.add_widget(main_grid)
    screen.name = 'SeePi'

    return screen


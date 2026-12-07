from ast import main
from functools import partial
from kivy.metrics import Metrics

from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.scrollview import ScrollView
import color_options_screen
import Options

from kivy.uix.gridlayout import GridLayout

class AchScreen(Screen):

    def __init__(self, buttons, create):
        Screen.__init__(self)
        self.refresh = create
        self.buttons = buttons

    def on_enter(self):
        for button in self.buttons:
            button.refresh()


class achievement(Button):

    def __init__(self, main_bus, label, text, num, attack=0):
        Button.__init__(self)
        self.text = text
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.color = main_bus['gs']['text_color']
        self.background_normal = ''
        self.label = label
        self.main_bus= main_bus
        self.num = num
        self.attack= attack
        if attack:
            self.checked = main_bus['gs']['achievements']['t'+str(num)]
        else:
            self.checked = main_bus['gs']['achievements'][str(num)]
        self.background_color = main_bus['gs']['opt_background_color']

        if self.checked == 0:
            if main_bus['gs']['best_counter'] >= num:
                self.checked = 1
                main_bus['gs']['achievements'][text] = 1

        if self.checked == -0:
            self.background_color[3] = 0.5
            self.background_down = ''
            self.color[3] = 0.5
        if self.checked == 1:
            self.text = f'Reached {self.num} digits | CLAIM!'
            if self.attack:
                self.text = f'Time attack {self.num} digits | CLAIM!'
        if self.checked == 2:
            self.text = f'Reached {self.num} digits | CLAIMED!'
            if self.attack:
                self.text = f'Time attack {self.num} digits | CLAIMED!'
            self.background_down = ''

    def refresh(self):
        self.font_size = self.main_bus['gs']['default_font_size']*Metrics.sp
        self.color = self.main_bus['gs']['text_color']
        if self.attack:
            self.checked = self.main_bus['gs']['achievements']['t'+str(self.num)]
        else:
            self.checked = self.main_bus['gs']['achievements'][str(self.num)]
        self.background_color = self.main_bus['gs']['opt_background_color']

        if self.checked == 0:
            if self.main_bus['gs']['best_counter'] >= self.num:
                self.checked = 1
                self.main_bus['gs']['achievements'][self.text] = 1

        if self.checked == -0:
            self.background_color[3] = 0.5
            self.background_down = ''
            self.color[3] = 0.5
        if self.checked == 1:
            self.text = f'Reached {self.num} digits | CLAIM!'
            if self.attack:
                self.text = f'Time attack {self.num} digits | CLAIM!'
        if self.checked == 2:
            self.text = f'Reached {self.num} digits | CLAIMED!'
            if self.attack:
                self.text = f'Time attack {self.num} digits | CLAIMED!'
            self.background_down = ''


    def on_press(self):
        if self.checked == 1:
            self.main_bus['gs']['credits'] += 1
            self.label.text = f"Math prizes : {self.main_bus['gs']['credits']}"
            if self.attack:
                self.main_bus['gs']['achievements']['t'+str(self.num)] = 2
            else:
                self.main_bus['gs']['achievements'][str(self.num)] = 2
            self.text = f'Reached {self.num} digits | CLAIMED!'
            self.background_down = ''

def create(main_bus):

    main_grid = GridLayout(
        rows=3,
        spacing=5*Metrics.dp,
        padding=[10*Metrics.dp]
    )
    
    label = Label(
        text = 'Math prizes : ' + str(main_bus['gs']['credits']),
        font_size = main_bus['gs']['default_font_size']*Metrics.sp,
        color = main_bus['gs']['text_color'],
        size_hint_y = None,
        height = 50*Metrics.dp
    )

    ach = partial(achievement, main_bus, label)

    achievements = [
        ach('Reached 20 digits', 20),
        ach('Reached 50 digits', 50),
        ach('Reached 100 digits',100),
        ach('Reached 150 digits',150),
        ach('Reached 200 digits',200),
        ach('Reached 250 digits',250),
        ach('Reached 300 digits',300),
        ach('Reached 350 digits',350),
        ach('Reached 400 digits',400),
        ach('Reached 450 digits',450),
        ach('Reached 500 digits',500),
        ach('Time attack 50 digits', 50, 1),
        ach('Time attack 100 digits', 100, 1),
        ach('Time attack 120 digits', 120, 1),
        ach('Time attack 140 digits', 140, 1),
        ach('Time attack 160 digits', 160, 1),
        ach('Time attack 180 digits', 180, 1),
        ach('TIme attack 200 digits', 200, 1),
        ach('Reached 550 digits',550),
        ach('Reached 600 digits',600),
        ach('Reached 650 digits',650),
        ach('Reached 700 digits',700),
        ach('Reached 750 digits',750),
        ach('Reached 800 digits',800),
        ach('Reached 850 digits',850),
        ach('Reached 900 digits',900),
        ach('Reached 950 digits',950),
        ach('Reached 999 digits',999),
    ]    
    
    holder_grid = color_options_screen.holder(
        spacing=5*Metrics.dp,
        size_hint = (1, None),
        rows=len(achievements),
        row_force_default=True,
        row_default_height=50*Metrics.dp
    )

    for a in achievements:
        holder_grid.add(a)

    scroll = ScrollView(do_scroll_x=False, bar_width=0)
    scroll.add_widget(holder_grid)
    
    main_grid.add_widget(label)
    main_grid.add_widget(scroll)

    button_grid = GridLayout(cols=2, spacing=5*Metrics.dp,size_hint_y=0.1)
    to_main = Options.to_main_button(main_bus)
    button_grid.add_widget(to_main)
    spend = Options.new_screen(
        main_bus,
        'Spend prizes',
        'colors')
    button_grid.add_widget(spend)
    main_grid.add_widget(button_grid)

    screen = AchScreen(achievements, partial(refresh, main_bus, achievements, to_main, spend, label))
    screen.name = 'ach_screen'
    screen.add_widget(main_grid)

    return screen


def refresh(main_bus, achievements, to_main, spend, label):

    for achievement in achievements:
        achievement.color = main_bus['gs']['text_color']
        achievement.background_color = main_bus['gs']['opt_background_color']
        achievement.font_size = main_bus['gs']['default_font_size']*Metrics.sp


    to_main.color = main_bus['gs']['text_color']
    to_main.background_color = main_bus['gs']['opt_background_color']
    to_main.font_size = main_bus['gs']['default_font_size']*Metrics.sp
    spend.color = main_bus['gs']['text_color']
    spend.background_color = main_bus['gs']['opt_background_color']
    spend.font_size = main_bus['gs']['default_font_size']*Metrics.sp
    label.color = main_bus['gs']['text_color']
    label.font_size = main_bus['gs']['default_font_size']*Metrics.sp

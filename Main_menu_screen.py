
from ast import main
from functools import partial

from kivy.clock import Clock
import SeePi
import Learn
import Test
import Options
import Timeattack
import achievements

from kivy.metrics import Metrics
from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.button import Button
from kivy.core.window import Window

class image_button(Button):
    
    def __init__(self, main_bus, name, unlock=0, pi=0, **kwargs):
        Button.__init__(self, **kwargs)
        self.main_bus = main_bus
        self.background_normal = ''
        self.color = self.main_bus['gs']['text_color']
        self.background_color = self.main_bus['gs']['opt_background_color']
        self.font_size = self.main_bus['gs']['default_font_size']*Metrics.sp
        self.unlock = unlock
        self.name = name
        self.pi = pi
        self.true_text = kwargs['text']

        if unlock:
            self.unlocked = main_bus['gs']["Time_Attack"]
        else:
            self.unlocked = 1
        if not self.unlocked:
            self.text = 'Unlock: 1 prize'
            self.color[3] = 0.7
            self.background_color[3] = 0.7
        else:
            self.unlock = 0

    def on_press(self):

        if self.pi:
            screen = self.main_bus['sm'].get_screen(self.name)
            screen.mark('learn_start')

        if self.unlock:
            if not self.unlocked:
                if self.main_bus['gs']['credits'] > 0:
                    self.main_bus['gs']['credits'] -= 1
                    self.main_bus['gs']["Time_Attack"] = 1
                    self.color[3] = 1
                    self.background_color[3] = 1
                    self.unlock = 0
                    self.text = self.true_text
            
        else:
            self.main_bus['sm'].current = self.name

class MainScreen(Screen):

    def __init__(self, main_bus, create):
        Screen.__init__(self)
        self.main_bus = main_bus
        self.refresh = create
        self.freshed = 0

    def on_enter(self):

        if self.main_bus['change']:
            if self.freshed:
                self.main_bus['change'] = 0
                self.freshed = 0
            else:
                self.freshed = 1
            Window.clearcolor = self.main_bus['gs']['background_color']
            self.refresh()
            
            def _A_(dt):
                for screen in self.main_bus['sm'].screens:
                    if hasattr(screen, 'refresh'):
                        screen.refresh()
            Clock.schedule_once(_A_, 0.1)

    def on_pre_enter(self):

        if self.main_bus['change']:
            for screen in self.main_bus['sm'].screens:
                if hasattr(screen, 'refresh'):
                    screen.refresh()

def refresh(main_bus, opts, labels, pi):

    for opt in opts:
        opt.background_color = main_bus['gs']['opt_background_color']
        opt.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        opt.color = main_bus['gs']['text_color']

    for label in labels:
        label.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        label.color = main_bus['gs']['text_color']

    pi.color = main_bus['gs']['text_color']

def create(main_bus):
    
    main_anchor = AnchorLayout(
        anchor_x='center',
        anchor_y='bottom'
    )
    
    split_grid = GridLayout(
        rows = 2,
    )
    
    menu_grid = GridLayout(
        rows=5,
        spacing=[15*Metrics.dp],
        padding=[30*Metrics.dp]
        )

    learn_button =image_button(
        main_bus,
        'Learn_screen',
        text='Learn',
    )

    test_button = image_button(
        main_bus,
        'test_screen',
        text='Unlimited',
    )

    time_attack  = image_button(
        main_bus,
        'time_screen',
        unlock = 1,
        text='Time Attack'
    )

    set_button = image_button(
        main_bus,
        'options',
        text='Settings',
    )

    ach_button = image_button(
        main_bus,
        'ach_screen',
        text = 'Goals'
    )

    line_1 = GridLayout(cols=2, spacing=5*Metrics.dp)
    line_1.add_widget(test_button)
    line_1.add_widget(time_attack)

    menu_grid.add_widget(learn_button)
    menu_grid.add_widget(line_1)
    menu_grid.add_widget(set_button)
    menu_grid.add_widget(ach_button)
        
    pi_button = image_button(
        main_bus,
        'SeePi',
        text= 'π',
        pi=1

    )
    
    pi_button.font_size = 250*Metrics.sp
    if main_bus['gs']['number_opened'] == 100:
        pi_button.text = '100 times opened \n +5 prizes'
        pi_button.font_size = main_bus['gs']['default_font_size']
        main_bus['gs']['credits'] += 5
    pi_button.background_color = [0,0,0,0]
    pi_button.background_down = ''
    split_grid.add_widget(pi_button)
    split_grid.add_widget(menu_grid)
    main_anchor.add_widget(split_grid)

    opts = [
        learn_button,
        test_button,
        time_attack,
        set_button,
        ach_button
    ]

    update = partial(refresh, main_bus, opts, [], pi_button)

    menu_screen = MainScreen(main_bus, update)
    menu_screen.add_widget(main_anchor)
    menu_screen.name='menu_screen'
    Window.clearcolor=main_bus['gs']['background_color']
    return menu_screen




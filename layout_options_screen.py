from functools import partial
from kivy.uix.label import Label
import keypad_options_screen
import Options as opt

from kivy.uix.screenmanager import Screen
from kivy.metrics import Metrics
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button

class keypad_button(Button):

    def __init__(
        self,
        main_bus,
        number,
        screen,
        input_bus,
        iteration
        ):
        Button.__init__(self)
        self.text = number
        self.font_size = main_bus['gs']['keypad_font_size']*Metrics.sp
        self.background_normal = ''
        self.background_color = main_bus['gs']['keypad_color']
        self.color = main_bus['gs']['text_color']
        self.to_screen = screen
        self.main_bus = main_bus
        self.input_bus = input_bus
        self.iteration = iteration

    def on_press(self):
        if self.to_screen.name == 'layout_input':
            self.input_bus['button'] = self
        else:
            self.input_bus['button'].text = self.text
            self.main_bus['change'] = 1
            new = self.main_bus['gs']['keypad_layout']
            if self.text == '':
                new[self.input_bus['button'].iteration] = 'empty'
            else:
                new[self.input_bus['button'].iteration] = int(self.text)
            self.main_bus['gs']['keypad_layout'] = new
        self.main_bus['sm'].switch_to(self.to_screen)

def create_keypad(main_bus, layout, screen, input_bus, rows, cols):
    pad_left = main_bus['gs']['keypad_left']*Metrics.dp
    pad_top = main_bus['gs']['keypad_top']*Metrics.dp
    pad_right = main_bus['gs']['keypad_right']*Metrics.dp
    pad_bot = main_bus['gs']['keypad_bot']*Metrics.dp
    space = main_bus['gs']['keypad_spacing']*Metrics.dp
    keypad = GridLayout(
        rows=rows, 
        cols=cols,
        size_hint_y = 0.5,
        spacing=space,
        padding=[pad_left, pad_top, pad_right, pad_bot]
    )
    keys = []
    for i, number in enumerate(layout):
        if number != 'empty':
            key = keypad_button(main_bus, str(number), screen, input_bus, i)
            keys.append(key)
        else:
            key = keypad_button(main_bus,'', screen, input_bus, i)
        keypad.add_widget(key)

    return keypad

def create_input(main_bus, prev_screen, input_bus):

    main_grid = GridLayout(rows=2)
    upper_grid = GridLayout(
        rows=3,
        size_hint_y=0.5,
        row_force_default=True,
        row_default_height=50*Metrics.dp,
        spacing=5*Metrics.dp,
        padding=[30*Metrics.dp, 30*Metrics.dp, 30*Metrics.dp, 0]
    )
    info_label = Label(color=main_bus['gs']['text_color'], text='Set button to:', font_size=main_bus['gs']['default_font_size'])
    default = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'empty', 0, 'empty']
    kp_layout = create_keypad(
        main_bus,
        default,
        prev_screen,
        input_bus,
        4,
        3
    )
    upper_grid.add_widget(opt.to_main_button(main_bus))
    back_button = opt.new_screen(
        main_bus,
        'Back',
        'keypad_opt'
    )
    upper_grid.add_widget(back_button)
    upper_grid.add_widget(info_label)
    main_grid.add_widget(upper_grid)
    main_grid.add_widget(kp_layout)
    screen = Screen()
    screen.name = 'layout_input'
    screen.add_widget(main_grid)

    return screen

class in_dec_button(Button):

    def __init__(self, main_bus, setting, setting_label, direction):
        Button.__init__(self)
        self.size_hint = None, 1
        self.width = 50*Metrics.dp
        self.background_normal = ''
        self.background_color = main_bus['gs']['opt_background_color']
        self.color = main_bus['gs']['text_color']
        if direction == 'up':
            self.text = '+'
            self.increase = 1
        else:
            self.text = '-'
            self.increase = -1
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.main_bus = main_bus
        self.setting = setting
        self.setting_label = setting_label

        if self.setting == 'keypad_rows':
            self.mirror = 'keypad_cols'
        else:
            self.mirror = 'keypad_rows'

    def on_press(self):
        self.main_bus['gs'][self.setting] += self.increase
        mirror = self.main_bus['gs'][self.mirror]
        if self.increase == 1:
            self.main_bus['gs']['keypad_layout'] += ['empty']*mirror
        else:
            self.main_bus['gs']['keypad_layout'] = self.main_bus['gs']['keypad_layout'][:-mirror]
        refresh = create(self.main_bus)
        refresh.name = 'layout_opt2'
        prev = self.main_bus['sm'].get_screen('layout_opt')
        self.main_bus['sm'].remove_widget(prev)
        self.main_bus['sm'].add_widget(refresh)
        self.main_bus['sm'].current = 'layout_opt2'
        refresh.name = 'layout_opt'
        self.main_bus['change'] = 1
        self.setting_label.update()

def up_down(main_bus, name, setting):
 
    line_grid = GridLayout(cols=4, spacing = 5*Metrics.dp)
    n_label =  opt.name_label(main_bus, name, 200)
    setting_label = opt.live_label(main_bus, setting)
    up = in_dec_button(
        main_bus,
        setting,
        setting_label,
        'up'
    )
    down = in_dec_button(
        main_bus,
        setting,
        setting_label,
        'down'
    )

    line_grid.add_widget(n_label)
    line_grid.add_widget(up)
    line_grid.add_widget(down)
    line_grid.add_widget(setting_label)

    return line_grid

class LayScreen(Screen):

    def __init__(self, main_bus, create):
        Screen.__init__(self)
        self.refresh = create
        self.name = 'layout_opt'
        self.main_bus = main_bus

def create(main_bus):

    main_grid = GridLayout(rows=2)
    upper_grid = GridLayout(
        rows=5,
        size_hint_y=0.5,
        row_force_default=True,
        row_default_height=50*Metrics.dp,
        spacing=5*Metrics.dp,
        padding=[30*Metrics.dp, 30*Metrics.dp, 30*Metrics.dp, 0]
    )
    info_label = Label(font_size=main_bus['gs']['default_font_size'],
                       color=main_bus['gs']['text_color'])
    input_bus = {
        'button' : None,
        'input' : None
    }
    screen = LayScreen(main_bus, partial(refresh, main_bus, create))
    layout_input = create_input(main_bus, screen, input_bus)
    layout = main_bus['gs']['keypad_layout']
    kp_layout = create_keypad(
        main_bus,
        layout,
        layout_input,
        input_bus,
        main_bus['gs']['keypad_rows'],
        main_bus['gs']['keypad_cols']
    )
    upper_grid.add_widget(opt.to_main_button(main_bus))
    back_button = opt.new_screen(
        main_bus,
        'Back',
        'keypad_opt'
    )
    upper_grid.add_widget(back_button)
    upper_grid.add_widget(info_label)
    rows = up_down(main_bus,'Number of rows', 'keypad_rows')
    cols = up_down(main_bus, 'Number of columns', 'keypad_cols')
    upper_grid.add_widget(rows)
    upper_grid.add_widget(cols)
    main_grid.add_widget(upper_grid)
    main_grid.add_widget(kp_layout)


    screen.name = 'layout_opt'
    screen.add_widget(main_grid)

    return screen

def refresh(main_bus, create):
    
    new = create(main_bus)
    old = main_bus['sm'].get_screen('layout_opt')
    main_bus['sm'].remove_widget(old)
    main_bus['sm'].add_widget(new)


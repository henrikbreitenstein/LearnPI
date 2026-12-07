from functools import partial
import Main_menu_screen
import keypad_options_screen
import color_options_screen

from kivy.core.window import Window
from kivy.metrics import Metrics
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import Screen
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.checkbox import CheckBox

class to_main_button(Button):

    def __init__(self, main_bus):
        Button.__init__(self)
        self.size_hint = 1, 0.1
        self.text = 'Main Menu'
        self.background_normal = ''
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        self.color = main_bus['gs']['text_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.dp
        self.sm = main_bus['sm']
        
    def on_press(self):
        self.main_bus['sm'].current = 'menu_screen'

class newcheckbox(CheckBox):

    def __init__(self, setting, main_bus):
        CheckBox.__init__(self)
        self.setting = setting
        self.main_bus = main_bus
        self.active = main_bus['gs'][setting]
        self.bind(active=self.on_change)

    def on_change(self, instance, value):
        self.main_bus['change'] = 1
        if value:
            self.main_bus['gs'][self.setting] = 1
        else:
            self.main_bus['gs'][self.setting] = 0

class name_label(Label):

    def __init__(self, main_bus, name, offset):
        Label.__init__(self)
        self.text = name
        self.font_size=main_bus['gs']['default_font_size']*Metrics.sp
        self.color = main_bus['gs']['text_color']
        self.halign = 'left'

def check(main_bus, name, setting,labels):

    line_grid = GridLayout(cols=2, spacing = 5*Metrics.dp)
    nlabel = name_label(main_bus, name, 225)
    nlabel.size_hint_x = 0.85
    box = newcheckbox(
        setting,
        main_bus
    )
    box.size_hint_x = 0.1
    labels.append(nlabel)
    line_grid.add_widget(nlabel)
    line_grid.add_widget(box)
    return line_grid

class live_label(Label):

    def __init__(self, main_bus, setting):
        Label.__init__(self)
        self.text = str(main_bus['gs'][setting])
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.main_bus =main_bus
        self.color = main_bus['gs']['text_color']
        self.setting = setting
        self.size_hint_x = 0.1

    def update(self):
        self.text = str(self.main_bus['gs'][self.setting])
        self.font_size = self.main_bus['gs']['default_font_size']*Metrics.sp

class in_dec_button(Button):

    def __init__(self, main_bus, setting, setting_label, direction, dec):
        Button.__init__(self)
        self.size_hint_x = 0.1
        self.background_normal = ''
        self.background_color = main_bus['gs']['opt_background_color']
        self.color = main_bus['gs']['text_color']
        self.dec = dec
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

    def on_press(self):
        self.main_bus['gs'][self.setting] += self.increase*self.dec
        self.setting_label.update()
        self.main_bus['change'] = 1

def up_down(main_bus, name, setting, opts, labels, dec=1):
 
    line_grid = GridLayout(cols=4, spacing = 5*Metrics.dp)
    n_label =  name_label(main_bus, name, 200)
    n_label.size_hint_x = 0.7
    setting_label = live_label(main_bus, setting)
    up = in_dec_button(
        main_bus,
        setting,
        setting_label,
        'up',
        dec
    )
    down = in_dec_button(
        main_bus,
        setting,
        setting_label,
        'down',
        dec
    )

    opts.append(up)
    opts.append(down)
    labels.append(n_label)
    labels.append(setting_label)

    line_grid.add_widget(n_label)
    line_grid.add_widget(up)
    line_grid.add_widget(down)
    line_grid.add_widget(setting_label)

    return line_grid

class new_screen(Button):

    def __init__(self, main_bus, name, screen):
        Button.__init__(self)
        self.text = name
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.color = main_bus['gs']['text_color']
        self.background_normal = ''
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        self.screen = screen
        

    def on_press(self):
        self.main_bus['sm'].current = self.screen
class LayScreen(Screen):

    def __init__(self, create):
        Screen.__init__(self)
        self.refresh = create


def refresh(main_bus, opts, labels):
    
    for opt in opts:
        opt.background_color = main_bus['gs']['opt_background_color']
        opt.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        opt.color = main_bus['gs']['text_color']

    for label in labels:
        label.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        label.color = main_bus['gs']['text_color']

def create(main_bus):
    
    main_grid = GridLayout(rows=2)
    holder_grid = GridLayout(
        rows=9, 
        padding=[30*Metrics.dp, 30*Metrics.dp, 30*Metrics.dp, 0],
        row_force_default=True,
        row_default_height=50*Metrics.dp,
        spacing=5*Metrics.dp
    )
    main_scroll = ScrollView(do_scroll_x = False)

    opts = []
    labels = []

    lock_opt = check(main_bus, 'Lock buttons until lost', 'lock_opt', labels)
    def_font = up_down(main_bus, 'Default font size', 'default_font_size', opts, labels)
    inp_font= up_down(main_bus, 'Input font size', 'input_font_size', opts, labels)
    see_font = up_down(main_bus, 'See π font size', 'SeePi_font_size', opts, labels)
    see_group = up_down(main_bus, 'See π group size', 'SeePi_grouping', opts, labels)
    keypad_opt_button = new_screen(
        main_bus,
        'Keypad options',
        'keypad_opt'
    )
    color_opt_button = new_screen(
        main_bus,
        'Color Palettes',
        'colors'
    )
    holder_grid.add_widget(color_opt_button)
    holder_grid.add_widget(keypad_opt_button)
    holder_grid.add_widget(inp_font)
    holder_grid.add_widget(see_font)
    holder_grid.add_widget(see_group)
    holder_grid.add_widget(def_font)
    holder_grid.add_widget(lock_opt)
    
    label1 = Label(
        text=f"Starting life : {main_bus['gs']['starting_life']}",
        font_size=main_bus['gs']['default_font_size']*Metrics.sp,
        color = main_bus['gs']['text_color']
    )

    label2 = Label(
        text=f"Gain 1 life every {main_bus['gs']['lifegain']} digits",
        font_size=main_bus['gs']['default_font_size']*Metrics.sp,
        color=main_bus['gs']['text_color']
    )

    holder_grid.add_widget(label1)
    holder_grid.add_widget(label2)
    
    labels.append(label1)
    labels.append(label2)

    main_scroll.add_widget(holder_grid)
    to_main = to_main_button(main_bus)
    main_grid.add_widget(main_scroll)
    main_grid.add_widget(to_main)

    opts.append(keypad_opt_button)
    opts.append(color_opt_button)
    opts.append(to_main)

    screen = LayScreen(partial(refresh, main_bus, opts, labels))
    screen.name = 'options'
    screen.add_widget(main_grid)
    return screen



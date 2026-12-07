from kivy.uix.scrollview import ScrollView
import Options as opt
import layout_options_screen

from kivy.uix.screenmanager import Screen
from kivy.metrics import Metrics
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from functools import partial

class KeyScreen(Screen):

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

class new_screen(Button):

    def __init__(self, main_bus):
        Button.__init__(self)
        self.text = 'See and edit layout'
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.color = main_bus['gs']['text_color']
        self.background_normal = ''
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        

    def on_press(self):
        if self.main_bus['change']:
            self.main_bus['sm'].get_screen('layout_opt').refresh()
        self.main_bus['sm'].current = 'layout_opt'

def create(main_bus):

    main_grid = GridLayout(rows=2)

    opts = []
    labels = []
    
    kp_font = opt.up_down(main_bus, 'Font size', 'keypad_font_size', opts, labels, dec=5)
    kp_space = opt.up_down(main_bus, 'Button spacing', 'keypad_spacing', opts, labels, dec=5)
    kp_top = opt.up_down(main_bus, 'Top padding', 'keypad_top',opts, labels, dec=5)
    kp_left = opt.up_down(main_bus, 'Left padding', 'keypad_left', opts, labels, dec=5)
    kp_bottom = opt.up_down(main_bus, 'Bottom padding', 'keypad_bot', opts, labels, dec=5)
    kp_right = opt.up_down(main_bus, 'Right padding', 'keypad_right', opts, labels, dec=5)
    
    kp_layout = new_screen(main_bus)
    
    widgets_list = [kp_font, kp_space, kp_left,
                    kp_top, kp_right, kp_bottom,
                    kp_layout
    ]
    scroll = ScrollView(do_scroll_x=False, bar_color=[0,0,0,0])
    holder_grid = GridLayout(
        rows=len(widgets_list),
        spacing=5*Metrics.dp,
        row_force_default=True,
        row_default_height=50*Metrics.dp,
        padding=[30*Metrics.dp, 30*Metrics.dp, 30*Metrics.dp, 0]
    )

    for wg in widgets_list:
        holder_grid.add_widget(wg)

    scroll.add_widget(holder_grid)
    main_grid.add_widget(scroll)
    to_main = opt.to_main_button(main_bus)
    opts.append(to_main)
    opts.append(kp_layout)
    main_grid.add_widget(to_main)
    screen = KeyScreen(partial(refresh, main_bus, opts, labels))
    screen.name = 'keypad_opt'
    screen.add_widget(main_grid)

    return screen

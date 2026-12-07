from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.anchorlayout import AnchorLayout
import Main_menu_screen

from kivy.uix.gridlayout import GridLayout

from kivy.metrics import Metrics
from kivy.uix.screenmanager import Screen
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label

class Learn_screen(Screen):
    
    def __init__(self):
        Screen.__init__(self)
        self.name = 'Learn'

class current_counter(Label):

    def __init__(self, main_bus, learn_bus):
        Label.__init__(self)
        self.learn_bus = learn_bus
        self.color = main_bus['gs']['text_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Current : ' + str(learn_bus['current'])

    def update(self):
        self.text = 'Current : ' + str(self.learn_bus['current'])

class life_counter(Label):

    def __init__(self, main_bus, learn_bus):
        Label.__init__(self)
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.learn_bus = learn_bus
        self.color = main_bus['gs']['text_color']
        self.text = 'Life : ∞'
        self.testing = 0
        self.main_bus = main_bus

    def update(self):
        if self.testing:
            self.text = 'Life : ' + str(self.learn_bus['life'])

class best_counter(Label):

    def __init__(self, main_bus, learn_bus):
        Label.__init__(self)
        self.main_bus = main_bus
        self.color = main_bus['gs']['text_color']
        self.learn_bus = learn_bus
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Best : ' + str(main_bus['gs']['best_counter'])

    def update(self):
        pass

    def refresh(self):
        self.text = 'Best : ' + str(self.main_bus['gs']['best_counter'])

class start_button(Button):

    def __init__(self, main_bus, learn_bus, input_field, keys):
        Button.__init__(self)
        self.text = 'Set Start'
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.start = main_bus['gs']['learn_start_at']
        self.keys = keys
        self.decimals= str(main_bus['gs']['pi_decimals'])
        self.input_field = input_field
        self.learn_bus = learn_bus
        self.main_bus = main_bus

    def set_start(self):
        self.learn_bus['input'] = '3.'
        self.learn_bus['input'] +=self.decimals[:self.start]
        self.learn_bus['current'] = self.start - 1
        self.input_field.update()

    def on_press(self):
        
        if self.text == 'Set Start':
            self.text = 'SET!'
            
            for key in self.keys:
                key.on = 0
            
            self.learn_bus['input'] = ''
            self.input_field.update()
            self.input_field.cursor_color = [81/255, 119/255, 129/255, 1]

        else:
            self.text = 'Set Start'
            if self.input_field.text != '':
                start_input = self.input_field.text
                self.start = int(start_input)
                self.main_bus['gs']['learn_start_at'] = int(start_input)
            self.set_start()
            for key in self.keys:
                key.on = 1

class restart_button(Button):

    def __init__(self, main_bus, learn_bus, start_button):
        Button.__init__(self)
        
        self.text = 'Restart'
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp

        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.start_button = start_button

    def on_press(self):
        self.start_button.set_start()


class to_main_button(Button):

    def __init__(self, main_bus):
        Button.__init__(self)
        self.text = 'Main Menu'
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        self.main_bus = main_bus
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.sm = main_bus['sm']
        self.active = 1
    def on_press(self):
        if self.active:
            self.main_bus['sm'].current = 'menu_screen'

class reveal_button(Button):

    def __init__(self, main_bus, learn_bus):
        Button.__init__(self)

        self.size_hint = None, 1
        self.valign = 'center'
        self.halign = 'center'
        self.width = 1.2*main_bus['gs']['input_font_size']*Metrics.dp
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = [0,0,0,0]
        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Reveal'
        self.on = False

    def on_press(self):

        if self.on ==  False:
            self.on = True
            self.color[3] = 0.7
            self.line_base = 0.4*(self.height - self.learn_bus['label'].line_height)
            self.pos[1] += self.line_base
            self.font_size = self.main_bus['gs']['input_font_size']*Metrics.sp
            current = self.learn_bus['current']
            to_show = self.main_bus['gs']['reveal_decimals_num']
            self.text = str(self.main_bus['gs']['pi_decimals'])[current:current+to_show]
        else:
            self.on = False
            self.pos[1] -= self.line_base
            self.valign = 'center'
            self.font_size = self.main_bus['gs']['default_font_size']*Metrics.sp
            self.color[3] = 1
            self.text = 'Reveal'

    def update(self):
        if self.on==True:
            current = self.learn_bus['current']
            to_show = self.main_bus['gs']['reveal_decimals_num']
            self.text = str(self.main_bus['gs']['pi_decimals'])[current:current+to_show]

class keypad_button(Button):

    def __init__(
        self,
        number,
        learn_bus,
        main_bus,
        input_field,
        ):
        Button.__init__(self)
        self.text = number
        self.color = main_bus['gs']['text_color']
        self.font_size = main_bus['gs']['keypad_font_size']*Metrics.sp
        self.learn_bus = learn_bus
        self.decimals = str(main_bus['gs']['pi_decimals'])
        self.input_field = input_field
        self.background_normal = ''
        self.on = 1
        self.active = 1
        self.main_bus=main_bus
        self.background_color = main_bus['gs']['keypad_color']

    def on_press(self):
        if self.main_bus['gs']['vibrate']:
            self.main_bus['vibrator'].vibrate(10)
        if self.on:
            if self.text == self.decimals[self.learn_bus['current']]:
                if self.learn_bus['current']%self.main_bus['gs']['lifegain'] == 0:
                    if self.learn_bus['current'] > 0:
                        self.learn_bus['life'] += 1

                self.learn_bus['input'] += self.text
                self.input_field.update()
            else:
                self.input_field.stat_counters[1].color = [132/255, 30/255, 30/255, 1]
                self.learn_bus['life'] -= 1
                self.input_field.stat_counters[1].update()
        else:
            if self.active:
                self.learn_bus['input'] += self.text
                self.input_field.update() 
              
    def on_release(self):
        self.input_field.stat_counters[1].color = self.main_bus['gs']['text_color']

class input_text(TextInput):

    def __init__(
        self,
        font_size,
        text_color,
        learn_bus
        ):

        TextInput.__init__(self)
        self.readonly = True
        self.multiline = False
        self.allow_copy = False
        self.foreground_color = text_color
        self.selection_color = [0,0,0,0]
        self.scroll_x = 1
        self.text = learn_bus['input']
        self.font_size = font_size*Metrics.sp
        self.size_hint = None, 1
        self.background_color = [0, 0, 0, 0]
        self.cursor_color = [1,1,1,0]
        self.learn_bus = learn_bus

        Clock.schedule_once(lambda dt: self.first_update(), 0.1)

    def add_reveal_box(self, reveal_box):
        self.reveal_box = reveal_box

    def add_to_update(self, stat_counters):
        self.stat_counters = stat_counters

    def on_selection_text(self, instance, value):
        self.cancel_selection()
        
    def on_touch_down(self, touch):
        self.focus =False

    def update(self):
        if self.learn_bus['current'] > 50:
            self.text = self.learn_bus['input'][-50:]
        else:
            self.text=self.learn_bus['input']
        self.width = self._get_row_width(0)
        self.parent.scroll_x = 1

        self.learn_bus['current'] += 1

        for counter in self.stat_counters:
            counter.update()

        self.reveal_box.update()

    def first_update(self):
        if self.learn_bus['current'] > 50:
            self.text = self.learn_bus['input'][-50:]
        else:
            self.text=self.learn_bus['input']
        self.width = self._get_row_width(0)
        self.parent.scroll_x = 1


def create_keypad(main_bus, learn_bus, input_field):
    pad_left = main_bus['gs']['keypad_left']*Metrics.dp
    pad_top = main_bus['gs']['keypad_top']*Metrics.dp
    pad_right = main_bus['gs']['keypad_right']*Metrics.dp
    pad_bot = main_bus['gs']['keypad_bot']*Metrics.dp
    space = main_bus['gs']['keypad_spacing']*Metrics.dp
    keypad = GridLayout(
        rows=main_bus['gs']['keypad_rows'], 
        cols=main_bus['gs']['keypad_cols'], 
        spacing=space,
        padding=[pad_left, pad_top, pad_right, pad_bot],
    )
    keys = []
    for i in main_bus['gs']['keypad_layout']:
        if i != 'empty':
            key = keypad_button(
                str(i),
                learn_bus,
                main_bus,
                input_field
            )
            keys.append(key)
        else:
            key = GridLayout()
        keypad.add_widget(key)

    return keypad, keys

class LayScreen(Screen):

    def __init__(self, main_bus, best, create):
        Screen.__init__(self)
        self.create = create
        self.main_bus = main_bus
        self.best = best

    def refresh(self):

        self.main_bus['sm'].remove_widget(self)
        self.main_bus['sm'].add_widget(self.create(self.main_bus))

    def on_enter(self):
        self.best.refresh()

def create(main_bus):

    learn_bus = {
        'current' : 0,
        'input' : '3.',
        'life' : main_bus['gs']['starting_life']
    }
    main_grid = GridLayout(rows=2)
    input_field = input_text(
        main_bus['gs']['input_font_size'],
        main_bus['gs']['text_color'],
        learn_bus
    )
    learn_bus['label'] = input_field
    reveal_box = reveal_button(
        main_bus,
        learn_bus
    )
    input_field.add_reveal_box(reveal_box)
    keypad, keys = create_keypad(main_bus, learn_bus, input_field)
    upper_grid = GridLayout(rows=3, spacing=10*Metrics.dp)
    scroll = ScrollView(
        do_scroll_y=False,
        bar_width=0,
        always_overscroll=False,
    )
    scroll.add_widget(input_field)

    show_grid = GridLayout(cols=2, spacing=2*Metrics.dp, padding=[5*Metrics.dp, 0])
    grid = GridLayout(rows=1)
    grid.add_widget(scroll)
    show_grid.add_widget(grid)
    show_grid.add_widget(reveal_box)
    upper_grid.add_widget(show_grid)

    stats_grid = GridLayout(cols=3)
    best = best_counter(main_bus, learn_bus)
    stat_counters = [
        current_counter(main_bus, learn_bus),
        life_counter(main_bus, learn_bus),
        best
    ]

    for count in stat_counters:
        stats_grid.add_widget(count)

    input_field.add_to_update(stat_counters)
    upper_grid.add_widget(stats_grid)
    
    opt_spacing = main_bus['gs']['opt_spacing']*Metrics.dp
    opt_grid = GridLayout(
        cols=3,
        spacing=opt_spacing,
        padding=[10*Metrics.dp, 0]
    )
    
    set_button = start_button(
        main_bus,
        learn_bus,
        input_field,
        keys
    )
    re_button = restart_button(
        main_bus,
        learn_bus,
        set_button
    )
    to_main = to_main_button(main_bus)
    
    opt_grid.add_widget(set_button)
    opt_grid.add_widget(re_button)
    opt_grid.add_widget(to_main)
    upper_grid.add_widget(opt_grid)

    main_grid.add_widget(upper_grid)
    main_grid.add_widget(keypad)


    screen = LayScreen(main_bus, best, create)
    screen.name = 'Learn_screen'
    screen.add_widget(main_grid)

    set_button.set_start()

    return screen


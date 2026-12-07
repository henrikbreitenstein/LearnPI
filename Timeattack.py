import Learn
import Test

from kivy.uix.gridlayout import GridLayout

from kivy.clock import Clock
from kivy.metrics import Metrics
from kivy.core.window import Window
from kivy.uix.screenmanager import Screen
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label


class reveal_button(Button):

    def __init__(self, main_bus, learn_bus, life_label):
        Button.__init__(self)
        
        self.size_hint = None, 1
        self.line_base = 0
        self.valign = 'center'
        self.halign = 'center'
        self.life_label = life_label
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = [1,1,1,0]
        self.width = 1.2*main_bus['gs']['input_font_size']*Metrics.dp
        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Give up'
        self.on = False
        self.offset = 0

    def re(self):
        self.on = False
        self.font_size = self.main_bus['gs']['default_font_size']*Metrics.sp
        self.color = self.main_bus['gs']['text_color']
        self.text = 'Give Up'
        self.pos[1] -= self.offset
        self.offset -= self.offset

    def reveal(self):
        if self.on ==  False:
            self.on = True
            self.line_base = 0.4*(self.height - self.learn_bus['label'].line_height)
            self.pos[1] += self.line_base
            self.offset += self.line_base
            self.color[3] = 0.7
            self.font_size = self.main_bus['gs']['input_font_size']*Metrics.sp
            current = self.learn_bus['current']
            to_show = self.main_bus['gs']['reveal_decimals_num']
            self.text = str(self.main_bus['gs']['pi_decimals'])[current:current+to_show]

    def on_press(self):

        if self.on ==  False:
            self.reveal()
            self.learn_bus['life_label'].die()
            
    def update(self):
        if self.on==True:
            current = self.learn_bus['current']
            to_show = self.main_bus['gs']['reveal_decimals_num']
            self.text = str(self.main_bus['gs']['pi_decimals'])[current:current+to_show]

class life_counter(Label):

    def __init__(
            self,
            main_bus,
            learn_bus,
            opt_buttons,
            current,
            keys
        ):
        Label.__init__(self)
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.learn_bus = learn_bus
        self.text = 'Time : ' + f'{self.learn_bus["time"]:.1f}' + ' s'
        self.opt_buttons = opt_buttons
        self.color = main_bus['gs']['text_color']
        self.keys = keys
        self.dead = 0
        self.current = current
        self.main_bus = main_bus
        self.tick = self.main_bus['gs']['time_attack_tick']
        self.double_dead = 0

    def add_rev(self, rev):
        self.rev = rev

    def die(self):
        self.text = "Times up!"
        self.learn_bus['time'] = 0
        self.main_bus['gs']['last_current'] = self.learn_bus['current']
        for opt in self.opt_buttons:
            opt.background_color[3]= 1
            opt.active = 1
        for key in self.keys:
            key.on = 0
            key.active = 0
        self.rev.reveal()

    def revive(self):
        self.learn_bus['current'] = 0
        self.learn_bus['started'] = 0
        self.learn_bus['time'] = self.main_bus['gs']['starting_time']
        self.text = 'Time : ' + f'{self.learn_bus["time"]:.1f}' + ' s'
        if self.main_bus['gs']['lock_opt']:
            for opt in self.opt_buttons:
                opt.background_color[3] = 0.5
                opt.active = 0
        for key in self.keys:
            key.on = 1
            key.active = 1
        self.current.update()
        self.rev.re()

    def start(self):
        Clock.schedule_interval(self.update, self.tick)

    def update(self, dt=0):
        if self.learn_bus['time'] >=  self.tick:
            self.learn_bus['time'] -= self.tick
            self.text = 'Time : ' + f'{self.learn_bus["time"]:.1f}' + ' s'
            return True
        else:
            self.dead = 1
            self.die()
            return False



class best_counter(Label):

    def __init__(self, main_bus, learn_bus):
        Label.__init__(self)
        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.color = main_bus['gs']['text_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Best : ' + str(main_bus['gs']['best_counter_time'])

    def update(self):
        if self.learn_bus['current'] > self.main_bus['gs']['best_counter_time']:
            self.main_bus['gs']['best_counter_time'] += 1
            self.text = 'Best : ' +  str(self.main_bus['gs']['best_counter_time'])


class restart_button(Button):

    def __init__(self, main_bus, learn_bus, input_field, life_label):
        Button.__init__(self)
        
        self.text = 'Restart'
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        if main_bus['gs']['lock_opt']:
            self.background_color[3] = 0.5
        self.font_size = main_bus['gs']['default_font_size']*Metrics.dp

        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.input_field = input_field
        self.life_label = life_label
        self.active = 1

    def on_press(self):
        if self.active:
            self.learn_bus['input'] = '3.'
            self.learn_bus['life'] = self.main_bus['gs']['starting_life']
            self.input_field.update()
            self.learn_bus['current'] = 0
            self.learn_bus['life_label'].revive()

class to_pi_button(Button):
    
    def __init__(self, main_bus, learn_bus):
        Button.__init__(self)
        self.text = 'See π'
        self.main_bus = main_bus
        self.background_normal =''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        if self.main_bus['gs']['lock_opt']:
            self.background_color[3] = 0.5
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.active = 1
        self.learn_bus = learn_bus

    def on_press(self):
        self.learn_bus['life_label'].die()
        self.main_bus['sm'].get_screen('SeePi').mark('test')
        self.main_bus['sm'].current = 'SeePi'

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
            if self.learn_bus['started'] == 0:
                self.learn_bus['started'] = 1
                self.learn_bus['life_label'].start()

            if self.text == self.decimals[self.learn_bus['current']]:
                self.learn_bus['input'] += self.text
                self.input_field.update()
            else:
                self.input_field.stat_counters[1].color = [132/255, 30/255, 30/255, 1]
        else:
            if self.active:
                self.learn_bus['input'] += self.text
                self.input_field.update() 
              
    def on_release(self):
        self.input_field.stat_counters[1].color = self.main_bus['gs']['text_color']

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
        padding=[pad_left, pad_top, pad_right, pad_bot]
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

def create(main_bus):

    learn_bus = {
        'current' : 0,
        'input' : '3.',
        'time' : main_bus['gs']['starting_time'],
        'started' : 0
    }
    main_grid = GridLayout(rows=2)
    input_field = Learn.input_text(
        main_bus['gs']['input_font_size'],
        main_bus['gs']['text_color'],
        learn_bus
    )
    set_button = to_pi_button(
        main_bus,
        learn_bus
    )
    to_main = Learn.to_main_button(main_bus)
    if main_bus['gs']['lock_opt']:
        to_main.background_color[3] = 0.5
    opt_buttons = [set_button, to_main]
    current_counter = Learn.current_counter(
        main_bus,
        learn_bus
    )
    keypad, keys = create_keypad(main_bus, learn_bus, input_field)
    life_label = life_counter(
        main_bus,
        learn_bus,
        opt_buttons,
        current_counter,
        keys
    )
    learn_bus['life_label'] = life_label
    re_button = restart_button(
        main_bus,
        learn_bus,
        input_field,
        life_label
    )
    if main_bus['gs']['lock_opt']:
        to_main.active = 0
        set_button.active = 0
        re_button.active = 0
    life_label.opt_buttons.append(re_button)
    learn_bus['label'] = input_field
    reveal_box = reveal_button(
        main_bus,
        learn_bus,
        life_label
    )
    life_label.add_rev(reveal_box)
    input_field.add_reveal_box(reveal_box)
    upper_grid = GridLayout(rows=3, spacing=10*Metrics.dp)
    scroll = ScrollView(
        do_scroll_y=False,
        bar_width=0,
        always_overscroll=False,
    )
    scroll.add_widget(input_field)

    show_grid = GridLayout(cols=2)
    show_grid.add_widget(scroll)
    show_grid.add_widget(reveal_box)
    upper_grid.add_widget(show_grid)

    stats_grid = GridLayout(cols=3)
    
    stat_counters = [
        current_counter,
        life_label,
        best_counter(main_bus, learn_bus)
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
    
        
    opt_grid.add_widget(set_button)
    opt_grid.add_widget(re_button)
    opt_grid.add_widget(to_main)
    upper_grid.add_widget(opt_grid)

    main_grid.add_widget(upper_grid)
    main_grid.add_widget(keypad)

    screen = Test.TestScreen(main_bus, life_label, re_button, create)
    screen.name = 'time_screen'
    screen.add_widget(main_grid)

    return screen


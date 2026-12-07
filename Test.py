import Learn
import SeePi

from kivy.uix.gridlayout import GridLayout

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
        self.valign = 'center'
        self.halign = 'center'
        self.life_label = life_label
        self.background_normal = ''
        self.color = main_bus['gs']['text_color']
        self.background_color = [0,0,0,0]
        self.width = 1.2*main_bus['gs']['input_font_size']*Metrics.dp
        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.font_size = 1.2*main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Give up'
        self.on = False

    def re(self):
        self.on = False
        self.font_size = Metrics.sp*self.main_bus['gs']['default_font_size']
        self.color = self.main_bus['gs']['text_color']
        self.text = 'Give Up'
        self.pos[1] -= self.line_base

    def on_press(self):

        if self.on ==  False:
            self.on = True
            self.bold = False
            self.color[3] = 0.7
            self.line_base = 0.4*(self.height - self.learn_bus['label'].line_height)
            self.pos[1] += self.line_base
            self.font_size = self.main_bus['gs']['input_font_size']*Metrics.sp
            current = self.learn_bus['current']
            to_show = self.main_bus['gs']['reveal_decimals_num']
            self.text = str(self.main_bus['gs']['pi_decimals'])[current:current+to_show]
            self.learn_bus['life'] = 0
            self.life_label.update()
            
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
        life = str(learn_bus['life'])
        self.text = 'Life : ' + life
        self.opt_buttons = opt_buttons
        self.color = main_bus['gs']['text_color']
        self.keys = keys
        self.dead = 0
        self.current = current
        self.main_bus = main_bus

    def add_rev(self, rev):
        self.rev = rev

    def die(self):
        self.text = "Dead!"
        self.main_bus['gs']['last_current'] = self.learn_bus['current']
        for opt in self.opt_buttons:
            opt.background_color[3]= 1
            opt.active = 1
        for key in self.keys:
            key.on = 0
            key.active = 0
        self.rev.on_press()

    def revive(self):
        self.learn_bus['current'] = 0
        self.text = 'Life : ' + str(self.learn_bus['life'])
        if self.main_bus['gs']['lock_opt']:
            for opt in self.opt_buttons:
                opt.background_color[3] = 0.5
                opt.active = 0
        for key in self.keys:
            key.on = 1
            key.active = 1
        self.current.update()
        self.rev.re()

    def update(self):
        self.text = 'Life : ' + str(self.learn_bus['life'])
        if self.learn_bus['life'] < 1:
            self.dead = 1
            self.die()
        elif self.dead:
            self.dead = 0
            self.revive()


class best_counter(Label):

    def __init__(self, main_bus, learn_bus):
        Label.__init__(self)
        self.main_bus = main_bus
        self.learn_bus = learn_bus
        self.color = main_bus['gs']['text_color']
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.text = 'Best : ' + str(main_bus['gs']['best_counter'])

    def update(self):
        if self.learn_bus['current'] > self.main_bus['gs']['best_counter']:
            self.main_bus['gs']['best_counter'] += 1
            self.text = 'Best : ' +  str(self.main_bus['gs']['best_counter'])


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

class to_pi_button(Button):
    
    def __init__(self, main_bus):
        Button.__init__(self)
        self.text = 'See π'
        self.main_bus = main_bus
        self.background_normal =''
        self.color = main_bus['gs']['text_color']
        self.background_color = main_bus['gs']['opt_background_color']
        if main_bus['gs']['lock_opt']:
            self.background_color[3] = 0.5
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp
        self.active = 1

    def on_press(self):
        if self.active:
            self.main_bus['sm'].get_screen('SeePi').mark('test')
            self.main_bus['sm'].current = 'SeePi'

#class input_screen(Screen):
#
#    def __init__(self, key_nums):
#        Screen.__init__(self)
#        self._keyboard = Window.request_keyboard(self._keyboard_closed, self)
#        self._keyboard.bind(on_key_down=self._on_keyboard_down)
#        self._keyboard.bind(on_key_up=self._on_keyboard_up)
#        self.key_nums = key_nums
#
#    def _keyboard_closed(self):
#        self._keyboard.unbind(on_key_down=self._on_keyboard_down)
#        self._keyboard.unbind(on_key_up=self._on_keyboard_up)
#        self._keyboard = None
#
#    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
#        
#        num_codes = [48, 49, 50, 51, 52, 53, 54, 55, 56, 57]
#        num_pad = [256, 257, 258, 259, 260, 261, 262, 263, 264, 265]
#        
#        if keycode[0] in num_codes:
#            num_input = int(keycode[1])
#            self.key_nums[num_input].on_press()
#        elif keycode[0] in num_pad:
#            num_input = int(keycode[1][-1])
#            self.key_nums[num_input].on_press()
#        else:
#            pass
#
#    def _on_keyboard_up(self, keyboard, keycode):
#        self.key_nums[0].on_release()


class TestScreen(Screen):

    def __init__(self, main_bus, life_label, restart, create):
        Screen.__init__(self)
        self.life_label = life_label
        self.create = create
        self.main_bus = main_bus
        self.restart = restart
    
    def on_enter(self):
        self.life_label.die()
        self.restart.on_press()

    def on_leave(self):
        self.life_label.die()

    def refresh(self):

        self.main_bus['sm'].remove_widget(self)
        self.main_bus['sm'].add_widget(self.create(self.main_bus))


def create(main_bus):

    learn_bus = {
        'current' : 0,
        'input' : '3.',
        'life' : main_bus['gs']['starting_life'],
    }
    main_grid = GridLayout(rows=2)
    input_field = Learn.input_text(
        main_bus['gs']['input_font_size'],
        main_bus['gs']['text_color'],
        learn_bus
    )
    learn_bus['label'] = input_field
    set_button = to_pi_button(
        main_bus
    )
    to_main = Learn.to_main_button(main_bus)
    if main_bus['gs']['lock_opt']:
        to_main.background_color[3] = 0.5
    opt_buttons = [set_button, to_main]
    current_counter = Learn.current_counter(
        main_bus,
        learn_bus
    )
    keypad, keys = Learn.create_keypad(main_bus, learn_bus, input_field)
    life_label = life_counter(
        main_bus,
        learn_bus,
        opt_buttons,
        current_counter,
        keys
    )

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

    show_grid = GridLayout(cols=2, spacing=2*Metrics.dp, padding=[5*Metrics.dp, 0])
    grid = GridLayout(rows=1)
    grid.add_widget(scroll)
    show_grid.add_widget(grid)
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

    key_nums = []
    for i in range(10):
        for key in keys:
            if key.text == str(i):
                key_nums.append(key)
                continue

    screen = TestScreen(main_bus, life_label, re_button, create)
    screen.name = 'test_screen'

    screen.add_widget(main_grid)


    return screen


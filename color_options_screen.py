from kivy.uix.scrollview import ScrollView
import Options as opt


from functools import partial, partialmethod
from kivy.uix.screenmanager import Screen
from kivy.metrics import Metrics
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

def rgb(r, g, b):
    return [r/255, g/255, b/255, 1]

class color_box(Button):
    
    def __init__(self, color,text_color):
        Button.__init__(self)
        self.background_color = color
        self.text = 'Aa'
        self.color = text_color
        self.background_normal = ''
        self.background_down = ''
        self.size_hint = 0.2, 1


class use_button(Button):

    def __init__(
        self,
        main_bus,
        label,
        name,
        background_color,
        keypad_color,
        opt_color,
        text_color
    ):
        Button.__init__(self)

        self.name = name
        self.main_bus = main_bus
        self.background = background_color
        self.keypad_color = keypad_color
        self.opt_color = opt_color
        self.background_color = opt_color
        self.text_color = text_color
        self.font_size = main_bus['gs']['default_font_size']*Metrics.sp

        self.color = text_color
        self.background_normal = ''
        self.size_hint_x = 0.2
        self.label = label
        if self.main_bus['gs'][name]:
            self.text = 'Use'
        else:
            self.text = 'Unlock'

    def on_press(self):
        self.main_bus['change'] = 1
        if self.main_bus['gs'][self.name]:
            self.main_bus['gs']['background_color'] = self.background
            self.main_bus['gs']['keypad_color'] = self.keypad_color
            self.main_bus['gs']['opt_background_color'] = self.opt_color
            self.main_bus['gs']['text_color'] = self.text_color
            self.label.color = self.main_bus['gs']['text_color']
        else:
            if self.main_bus['gs']['credits'] > 0:
                self.main_bus['gs']['credits'] -= 1
                self.label.text = 'Math prizes : ' + str(self.main_bus['gs']['credits'])
                self.main_bus['gs'][self.name] = 1
                self.text = 'Use'
            else:
                self.label.color = [1, 0.2, 0.2, 1]



class holder(GridLayout):

    def __init__(self, **kwargs):
        GridLayout.__init__(self, **kwargs)
    
    def add(self, widget):
        self.add_widget(widget)
        self.height += 55*Metrics.dp

def M_palett_option(
    main_bus,
    label,
    name,
    background_color,
    keypad_color,
    text_color,
    opt_color
    ):
    line = GridLayout(cols=5)

    background_box = color_box(background_color, text_color)
    keypad_box = color_box(keypad_color, text_color)
    opt_box= color_box(opt_color, text_color)
    text_box = color_box(text_color, text_color)
    view_button = use_button(
        main_bus,
        label,
        name,
        background_color,
        keypad_color,
        opt_color,
        text_color
    )
    line.add_widget(background_box)
    line.add_widget(keypad_box)
    line.add_widget(opt_box)
    line.add_widget(text_box)
    line.add_widget(view_button)

    return line

class ColorScreen(Screen):

    def __init__(self, main_bus, create):
        Screen.__init__(self)
        self.create = create
        self.main_bus = main_bus

    def refresh(self):

        self.main_bus['sm'].remove_widget(self)
        self.main_bus['sm'].add_widget(create(self.main_bus))

def create(main_bus):

    main_grid = GridLayout(rows=3, spacing = 5*Metrics.dp, padding=[10*Metrics.dp])
    
    label = Label(
        text = 'Math prizes : ' + str(main_bus['gs']['credits']),
        font_size = main_bus['gs']['default_font_size']*Metrics.sp,
        color = main_bus['gs']['text_color'],
        size_hint_y = None,
        height = 50*Metrics.dp
    )
    main_grid.add_widget(label)
    palett_option = partial(M_palett_option, main_bus, label)
    puke = palett_option(
        'puke',
        rgb(76, 75, 22),
        rgb(137, 129, 33),
        rgb(230, 199, 103),
        rgb(248, 122, 83)
    )
    
    sweet = palett_option(
        'sweet',
        rgb(116, 9, 56),
        rgb(175, 23, 64),
        rgb(204, 43, 82),
        rgb(222, 124, 125)
    )

    sea_side = palett_option(
        'sea_side',
        rgb(243, 243, 224),
        rgb(19, 62, 135),
        rgb(96, 139, 193),
        rgb(203, 220, 235)
    )

    space = palett_option(
        'space',
        rgb(11, 25, 44),
        rgb(0,0,0),
        rgb(255, 101, 0),
        rgb(30, 62, 98),
    )

    pop = palett_option(
        'pop',
        rgb(37, 113, 128),
        rgb(203, 96, 64),
        rgb(242, 229, 191),
        rgb(253, 139, 81),

    )

    mega_yellow = palett_option(
        'mega_yellow',
        rgb(255, 241, 0),
        rgb(0, 107, 255),
        rgb(8, 194, 255),
        rgb(188, 242, 246)
    )

    underground = palett_option(
        'underground',
        rgb(26, 26, 25),
        rgb(133, 159, 61),
        rgb(246, 252, 223),
        rgb(49, 81, 30),
    )

    purple = palett_option(
        'purple',
        rgb(67, 56, 120),
        rgb(255, 225, 255),
        rgb(126, 96, 191),
        rgb(228, 177, 240),
    )

    beach = palett_option(
        'beach',
        rgb(37, 113, 128),
        rgb(203, 96, 64),
        rgb(253, 139, 81),
        rgb(242, 229, 191)

    )

    bright_green = palett_option(
        'bright_green',
        rgb(211, 238, 152),
        rgb(160, 214, 131),
        rgb(114, 191, 120),
        rgb(254, 255, 159),

    )

    vintage = palett_option(
        'vintage',
        rgb(74, 73, 71),
        rgb(177, 116, 87),
        rgb(216, 210, 194),
        rgb(180, 130, 90)
    )

    neon = palett_option(
        'neon',
        rgb(124, 0, 254),
        rgb(255, 175, 0),
        rgb(249, 228, 0),
        rgb(245, 0, 79),

    )

    neon_green = palett_option(
        'neon_green',
        rgb(254, 255, 167),
        rgb(182, 255, 161),
        rgb(0, 255, 156),
        rgb(255, 231, 0),
    )

    fire = palett_option(
        'fire',
        rgb(12, 12, 12),
        rgb(155, 57, 34),
        rgb(242, 97, 63),
        rgb(72, 30, 20)
    )

    dirt = palett_option(
        'dirt',
        rgb(62, 50, 50),
        rgb(80, 60, 60),
        rgb(168, 124, 124),
        rgb(126, 99, 99)
    )

    contrast_red = palett_option(
        'contrast_red',
        rgb(17, 109, 110),
        rgb(50, 30, 30),
        rgb(78, 54, 54),
        rgb(205, 24, 24),
    )

    dark_green = palett_option(
        'dark_green',
        rgb(35, 45, 63),
        rgb(0, 129, 112),
        rgb(15, 15, 15),
        rgb(0, 91, 65),

    )

    dark_pink = palett_option(
        'dark_pink',
        rgb(0, 34, 77),
        rgb(160, 21, 62),
        rgb(255, 32, 78),
        rgb(93, 14, 65),
    )

    dark_blue = palett_option(
        'dark_blue',
        rgb(64, 46, 122),
        rgb(76, 59, 207),
        rgb(61, 194, 236),
        rgb(75, 112, 245),

    )

    sweater = palett_option(
        'sweater',
        rgb(165, 182, 141),
        rgb(218, 131, 89),
        rgb(252, 250, 238),
        rgb(200, 200, 204),
    )

    pastel_purple = palett_option(
        'pastel_purple',
        rgb(98, 78, 136),
        rgb(137, 103, 179),
        rgb(230, 217, 162),
        rgb(203, 128, 171)
    )

    pastell_green = palett_option(
        'pastell_green',
        rgb(201, 218, 191),
        rgb(156, 169, 134),
        rgb(95, 111, 101),
        rgb(128, 141, 124)
    )

    contrast_blue = palett_option(
        'contrast_blue',
        rgb(34, 40, 49),
        rgb(0, 173, 181),
        rgb(238, 238, 238),
        rgb(57, 62, 70)
    )

    oled = palett_option(
        'oled',
        rgb(0, 0, 0),
        rgb(50, 50, 50),
        rgb(255, 255, 255),
        rgb(50, 50, 50)
    )
    paletts = [oled, puke, dirt, sweet, sea_side, space, pop,
               mega_yellow, underground, purple,
               beach, sweater, bright_green, neon, vintage,
               neon_green, fire, contrast_red,
               dark_green, dark_pink, dark_blue, pastel_purple,
               pastell_green, contrast_blue]
    holder_grid = holder(
        spacing=5*Metrics.dp,
        size_hint = (1, None),
        rows=len(paletts),
        row_force_default=True,
        row_default_height=50*Metrics.dp
    )
    for palett in paletts:
        holder_grid.add(palett)
    scroll = ScrollView(do_scroll_x = False, bar_width=0)
    scroll.add_widget(holder_grid)
    main_grid.add_widget(scroll)
    to_main =opt.to_main_button(main_bus)
    main_grid.add_widget(to_main)
    
    screen = ColorScreen(main_bus, create)
    screen.name = 'colors'
    screen.add_widget(main_grid)

    return screen


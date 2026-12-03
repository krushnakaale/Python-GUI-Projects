from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.properties import NumericProperty
from kivy.graphics import Color, Ellipse
from dice_logic import DiceSession

class Die(Label):
    value = NumericProperty(1)
    sides = NumericProperty(6)
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.draw_pips, size=self.draw_pips, value=self.draw_pips, sides=self.draw_pips)
        self.draw_pips()
    def draw_pips(self, *args):
        self.canvas.after.clear()
        if self.sides != 6:
            return
        patterns = {1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]}
        step = min(self.width,self.height)*.23
        r = step*.24
        with self.canvas.after:
            Color(.08,.12,.22,1)
            for x,y in patterns.get(self.value,[]):
                Ellipse(pos=(self.center_x+x*step-r,self.center_y+y*step-r),size=(2*r,2*r))

KV = '''
<Die>:
    color: .08,.12,.22,1
    font_size: '30sp'
    bold: True
    text: str(self.value) if self.sides != 6 else ""
    canvas.before:
        Color:
            rgba: .9,.94,1,1
        RoundedRectangle:
            pos: self.x+4,self.y+4
            size: self.width-8,self.height-8
            radius: [14]
ScrollView:
    do_scroll_x: False
    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: self.minimum_height
        padding: dp(18)
        spacing: dp(12)
        Label:
            text: 'PROBABILITY LAB  /  PROJECT 13'
            color: .55,.7,.9,1
            size_hint_y: None
            height: dp(26)
        Label:
            text: 'Smart Dice Simulator'
            font_size: '26sp'
            bold: True
            size_hint_y: None
            height: dp(48)
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            spacing: dp(8)
            Spinner:
                id: sides
                text: 'D6'
                values: ['D4','D6','D8','D12','D20']
            Spinner:
                id: count
                text: '2'
                values: ['1','2','3','4','5','6']
        GridLayout:
            id: dice
            cols: 3
            size_hint_y: None
            height: dp(180)
            spacing: dp(8)
        Label:
            id: total
            text: 'Ready to roll'
            font_size: '26sp'
            bold: True
            size_hint_y: None
            height: dp(55)
        Button:
            text: 'ROLL DICE'
            background_normal: ''
            background_color: .19,.38,.8,1
            size_hint_y: None
            height: dp(52)
            on_release: app.roll()
        Label:
            id: stats
            text: 'Rolls: 0   |   Avg: 0   |   Best: 0'
            size_hint_y: None
            height: dp(50)
            font_size: '15sp'
            canvas.before:
                Color:
                    rgba: .12,.18,.29,1
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [12]
        Label:
            text: 'RECENT ROLLS'
            color: .55,.7,.9,1
            size_hint_y: None
            height: dp(28)
        Label:
            id: history
            text: 'No rolls yet'
            size_hint_y: None
            height: max(dp(48), self.texture_size[1]+dp(20))
            text_size: self.width, None
            halign: 'center'
        Button:
            text: 'Reset session'
            background_normal: ''
            background_color: .18,.24,.35,1
            size_hint_y: None
            height: dp(46)
            on_release: app.reset()
'''
class DiceApp(App):
    def build(self):
        self.title = 'Smart Dice Simulator'
        Window.clearcolor = (.055,.09,.16,1)
        self.session = DiceSession()
        return Builder.load_string(KV)
    def roll(self):
        ids = self.root.ids
        sides = int(ids.sides.text[1:])
        values = self.session.roll(sides,int(ids.count.text))
        ids.dice.clear_widgets()
        for value in values:
            ids.dice.add_widget(Die(value=value,sides=sides))
        ids.total.text = f'Total  {sum(values)}'
        n,avg,best = self.session.stats()
        ids.stats.text = f'Rolls: {n}   |   Avg: {avg:.1f}   |   Best: {best}'
        ids.history.text = '\n'.join(f'{s} sides: {", ".join(map(str,v))}  |  Total {sum(v)}' for s,v in reversed(self.session.history[-8:]))
    def reset(self):
        self.session.reset()
        self.root.ids.dice.clear_widgets()
        self.root.ids.total.text = 'Ready to roll'
        self.root.ids.stats.text = 'Rolls: 0   |   Avg: 0   |   Best: 0'
        self.root.ids.history.text = 'No rolls yet'
if __name__ == '__main__':
    DiceApp().run()

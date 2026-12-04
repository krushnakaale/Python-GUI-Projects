from datetime import date
from kivy.app import App
from kivy.lang import Builder
from kivy.core.clipboard import Clipboard
from kivy.properties import StringProperty
from age_logic import calculate, report
KV='''
#:import dp kivy.metrics.dp
<Action@Button>:
    background_normal: ''
    background_color: .16,.30,.52,1
    size_hint_y: None
    height: dp(48)
ScrollView:
    do_scroll_x: False
    BoxLayout:
        orientation: 'vertical'
        size_hint_y: None
        height: self.minimum_height
        padding: dp(22)
        spacing: dp(14)
        canvas.before:
            Color:
                rgba: .06,.10,.17,1
            Rectangle:
                pos: self.pos
                size: self.size
        Label:
            text: 'UTILITY / PROJECT 14'
            color: .55,.72,.95,1
            size_hint_y: None
            height: dp(30)
        Label:
            text: 'Smart Age Calculator'
            font_size: '25sp'
            bold: True
            size_hint_y: None
            height: dp(50)
        Label:
            text: 'Birth date (YYYY-MM-DD)'
            size_hint_y: None
            height: dp(30)
        TextInput:
            id: birth
            multiline: False
            hint_text: '2000-01-01'
            size_hint_y: None
            height: dp(48)
        Label:
            text: 'Reference date (YYYY-MM-DD)'
            size_hint_y: None
            height: dp(30)
        TextInput:
            id: ref
            multiline: False
            text: app.today
            size_hint_y: None
            height: dp(48)
        Action:
            text: 'Calculate age'
            on_release: app.compute(birth.text, ref.text)
        Label:
            text: app.result
            text_size: self.width-dp(24), None
            halign: 'center'
            valign: 'middle'
            size_hint_y: None
            height: max(dp(240), self.texture_size[1]+dp(32))
            font_size: '18sp'
            canvas.before:
                Color:
                    rgba: .12,.19,.30,1
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(14)]
        BoxLayout:
            size_hint_y: None
            height: dp(48)
            spacing: dp(10)
            Action:
                text: 'Copy result'
                disabled: not app.valid
                on_release: app.copy()
            Action:
                text: 'Reset'
                on_release: app.reset()
'''
from kivy.properties import BooleanProperty
class AgeApp(App):
    today=StringProperty(date.today().isoformat())
    result=StringProperty('Your age summary will appear here.')
    valid=BooleanProperty(False)
    def build(self): return Builder.load_string(KV)
    def compute(self,b,r):
        try:
            self.result=report(calculate(date.fromisoformat(b),date.fromisoformat(r)))
            self.valid=True
        except (ValueError,OverflowError):
            self.result='Enter valid dates in YYYY-MM-DD format. Birth date must not follow reference date.'
            self.valid=False
    def copy(self): Clipboard.copy(self.result)
    def reset(self):
        self.root.ids.birth.text=''
        self.root.ids.ref.text=date.today().isoformat()
        self.result='Your age summary will appear here.'
        self.valid=False
if __name__=='__main__': AgeApp().run()

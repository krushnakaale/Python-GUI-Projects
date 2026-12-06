from time import monotonic
from datetime import datetime
from pathlib import Path
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.properties import StringProperty
from typing_logic import passage, metrics, load_history, save_history

KV = '''
#:import dp kivy.metrics.dp
<Label>:
    color: .89,.91,.94,1
<Button>:
    background_normal: ''
    background_color: .94,.70,.27,1
    color: .10,.13,.18,1
    bold: True
<Spinner>:
    background_normal: ''
    background_color: .18,.22,.29,1
    color: .95,.95,.95,1
BoxLayout:
    orientation: 'vertical'
    padding: dp(18)
    spacing: dp(10)
    Label:
        text: 'TYPE / LAB   •   PROJECT 15'
        color: .94,.70,.27,1
        size_hint_y: None
        height: dp(25)
    Label:
        text: 'Typing Speed Tester'
        font_size: '25sp'
        bold: True
        size_hint_y: None
        height: dp(42)
    BoxLayout:
        size_hint_y: None
        height: dp(44)
        spacing: dp(8)
        Spinner:
            id: duration
            text: '30'
            values: ['15','30','60']
            disabled: app.running == 'yes'
        Spinner:
            id: level
            text: 'Medium'
            values: ['Easy','Medium','Hard']
            disabled: app.running == 'yes'
        Button:
            text: 'Restart' if app.running == 'yes' else 'Start'
            on_release: app.start()
    Label:
        text: app.stats
        font_size: '17sp'
        size_hint_y: None
        height: dp(55)
        canvas.before:
            Color:
                rgba: .13,.17,.23,1
            RoundedRectangle:
                pos: self.pos
                size: self.size
                radius: [dp(12)]
    ProgressBar:
        id: progress
        max: 100
        size_hint_y: None
        height: dp(12)
    ScrollView:
        do_scroll_x: False
        Label:
            text: app.prompt
            text_size: self.width-dp(16), None
            size_hint_y: None
            height: self.texture_size[1]+dp(16)
            font_size: '18sp'
            color: .94,.70,.27,1
    TextInput:
        id: typed
        hint_text: 'Press Start, then type here...'
        disabled: app.running != 'yes'
        background_normal: ''
        background_active: ''
        background_color: .13,.17,.23,1
        foreground_color: .95,.95,.95,1
        cursor_color: .94,.70,.27,1
        font_size: '18sp'
        padding: [dp(12),dp(12)]
        on_text: app.update_stats()
    Label:
        text: app.summary
        text_size: self.width, None
        halign: 'center'
        size_hint_y: None
        height: dp(55)
    Button:
        text: 'View recent history'
        size_hint_y: None
        height: dp(42)
        on_release: app.show_history()
'''

class TypingApp(App):
    running = StringProperty('no')
    prompt = StringProperty('Choose a duration (seconds) and difficulty to begin.')
    stats = StringProperty('0 s   |   0 WPM   |   0%')
    summary = StringProperty('Practice at your own pace.')
    def build(self):
        Window.clearcolor = (.07,.09,.13,1)
        self.path = Path(self.user_data_dir)/'history.json'
        self.history = load_history(self.path)
        self.started = 0
        self.duration = 30
        Clock.schedule_interval(self.tick, .1)
        return Builder.load_string(KV)
    def start(self):
        self.running = 'no'
        self.root.ids.typed.text = ''
        self.duration = int(self.root.ids.duration.text)
        self.prompt = passage(self.root.ids.level.text)
        self.started = monotonic()
        self.running = 'yes'
        self.root.ids.typed.focus = True
        self.update_stats()
    def update_stats(self):
        if self.running != 'yes' or not self.root: return
        elapsed = min(self.duration, monotonic()-self.started)
        m = metrics(self.prompt,self.root.ids.typed.text,elapsed)
        self.stats = f'{max(0,self.duration-int(elapsed))} s   |   {m["wpm"]} WPM   |   {m["accuracy"]}%'
        self.summary = f'Correct: {m["correct"]}   |   Incorrect: {m["incorrect"]}'
        self.root.ids.progress.value = elapsed/self.duration*100
    def tick(self, dt):
        if self.running != 'yes': return
        self.update_stats()
        elapsed = min(self.duration, monotonic()-self.started)
        typed = self.root.ids.typed.text
        if elapsed >= self.duration or len(typed)>=len(self.prompt):
            self.running = 'no'
            m = metrics(self.prompt,typed,elapsed)
            self.history.append(dict(m, date=datetime.now().isoformat(timespec='seconds'), duration=self.duration, level=self.root.ids.level.text))
            best = max(x['wpm'] for x in self.history)
            self.summary = f'Finished • {m["wpm"]} WPM • Personal best: {best} WPM'
            try: save_history(self.path,self.history)
            except OSError: self.summary += ' • History not saved'
    def show_history(self):
        from kivy.uix.popup import Popup
        from kivy.uix.label import Label
        text = '\n'.join(f'{x["date"][:10]}  |  {x["wpm"]} WPM  |  {x["accuracy"]}%' for x in reversed(self.history[-8:])) or 'No completed tests yet.'
        Popup(title='Recent tests', content=Label(text=text), size_hint=(.95,.65)).open()

if __name__ == '__main__': TypingApp().run()

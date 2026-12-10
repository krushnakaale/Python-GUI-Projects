from pathlib import Path
import json
from datetime import datetime
from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.core.window import Window
from kivy.graphics import Color, Line
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.metrics import dp
from timer_logic import Timer

class Ring(Widget):
    fraction = 0
    def redraw(self, *args):
        self.canvas.clear()
        r = max(1, min(self.width,self.height)/2-dp(12))
        with self.canvas:
            Color(.15,.23,.32,1)
            Line(circle=(*self.center,r),width=dp(5))
            Color(.15,.85,.9,1)
            Line(circle=(*self.center,r,0,360*self.fraction),width=dp(5))

class TimeStudio(App):
    def build(self):
        Window.clearcolor=(.045,.07,.11,1)
        self.timer=Timer(); self.armed=False
        self.path=Path(self.user_data_dir)/'history.json'
        try: self.history=json.loads(self.path.read_text())
        except (OSError,ValueError): self.history=[]
        self.sound=SoundLoader.load(str(Path(__file__).with_name('alarm.wav')))
        root=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(8))
        def label(text, height, size=16):
            return Label(text=text,size_hint_y=None,height=dp(height),font_size=dp(size),color=(.85,.95,1,1))
        def button(text,fn):
            b=Button(text=text,background_normal='',background_color=(.08,.35,.43,1)); b.bind(on_release=fn); return b
        root.add_widget(label('TIME STUDIO  /  PROJECT 20',40,22))
        self.ring=Ring(); self.ring.bind(pos=self.ring.redraw,size=self.ring.redraw); root.add_widget(self.ring)
        self.readout=label('00:00:00',60,40); root.add_widget(self.readout)
        row=BoxLayout(size_hint_y=None,height=dp(44),spacing=dp(6)); self.inputs=[]
        for hint in ('Hours','Minutes','Seconds'):
            t=TextInput(hint_text=hint,multiline=False,input_filter='int'); self.inputs.append(t); row.add_widget(t)
        root.add_widget(row)
        for presets in ((1,5,10),(15,25,60)):
            row=BoxLayout(size_hint_y=None,height=dp(40),spacing=dp(6))
            for n in presets: row.add_widget(button(f'{n} min',lambda _,n=n:self.preset(n)))
            root.add_widget(row)
        row=BoxLayout(size_hint_y=None,height=dp(48),spacing=dp(6))
        for title,fn in [('Set / Start',self.start),('Pause / Resume',self.toggle),('Reset',self.reset)]: row.add_widget(button(title,fn))
        root.add_widget(row); self.status=label('Set a duration or choose a preset',34,14); root.add_widget(self.status)
        self.recent=label('',66,13); root.add_widget(self.recent); self.show_history()
        Clock.schedule_interval(self.tick,.1); return root
    def preset(self,n):
        for t,v in zip(self.inputs,(n//60,n%60,0)): t.text=str(v)
        self.start()
    def start(self,*args):
        try:
            self.timer.configure(*(int(t.text or 0) for t in self.inputs))
            if not self.timer.total: raise ValueError('Choose a positive duration')
            self.timer.start(); self.armed=True; self.status.text='Running'
        except ValueError as e: self.status.text=str(e)
    def toggle(self,*args):
        if self.timer.deadline is not None: self.timer.pause(); self.status.text='Paused'
        elif self.timer.remaining(): self.timer.start(); self.armed=True; self.status.text='Running'
    def reset(self,*args):
        self.timer.reset(); self.armed=False; self.status.text='Reset'
        if self.sound: self.sound.stop()
    def show_history(self):
        self.recent.text='RECENT COMPLETIONS\n'+'\n'.join(self.history[-2:])
    def tick(self,dt):
        n=self.timer.remaining(); self.readout.text=self.timer.display()
        self.ring.fraction=n/self.timer.total if self.timer.total else 0; self.ring.redraw()
        if self.armed and n==0:
            self.armed=False; self.status.text='Time is up!'
            if self.sound: self.sound.play()
            self.history.append(f'{datetime.now():%d %b %H:%M} | {self.timer.total}s')
            self.history=self.history[-100:]
            try: self.path.parent.mkdir(parents=True,exist_ok=True); self.path.write_text(json.dumps(self.history))
            except OSError: self.status.text='Time is up! History could not be saved.'
            self.show_history()
if __name__=='__main__': TimeStudio().run()

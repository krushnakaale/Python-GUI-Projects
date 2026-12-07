from datetime import datetime
from pathlib import Path
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.metrics import dp
from alarm_logic import Alarms

class AlarmApp(App):
    def button(self, text, callback):
        b=Button(text=text, background_normal='', background_color=(.31,.24,.65,1), size_hint_y=None,height=dp(44)); b.bind(on_release=callback); return b
    def build(self):
        Window.clearcolor=(.055,.07,.13,1)
        self.store=Alarms(Path(self.user_data_dir)/'alarms.json')
        self.sound=SoundLoader.load(str(Path(__file__).with_name('alarm.wav')))
        self.pending=[]; self.active=False
        root=BoxLayout(orientation='vertical',padding=dp(18),spacing=dp(10))
        root.add_widget(Label(text='ALARM / STUDIO',color=(.72,.65,1,1),size_hint_y=None,height=dp(32)))
        self.clock=Label(font_size='42sp',size_hint_y=None,height=dp(85)); root.add_widget(self.clock)
        self.status=Label(text='Daily alarms • Keep app open',size_hint_y=None,height=dp(36)); root.add_widget(self.status)
        self.time=TextInput(hint_text='HH:MM (24-hour)',multiline=False,size_hint_y=None,height=dp(44)); root.add_widget(self.time)
        self.name=TextInput(hint_text='Alarm label',multiline=False,size_hint_y=None,height=dp(44)); root.add_widget(self.name)
        root.add_widget(self.button('ADD ALARM',self.add))
        scroll=ScrollView(); self.rows=BoxLayout(orientation='vertical',spacing=dp(8),size_hint_y=None); self.rows.bind(minimum_height=self.rows.setter('height')); scroll.add_widget(self.rows); root.add_widget(scroll)
        self.refresh(); self.tick(0); Clock.schedule_interval(self.tick,1); return root
    def add(self,*_):
        try: self.store.add(self.time.text,self.name.text)
        except ValueError: self.status.text='Enter a valid time, e.g. 07:30'; return
        self.status.text='Alarm saved'; self.time.text=''; self.name.text=''; self.refresh()
    def change(self,method,id):
        method(id); self.refresh()
    def refresh(self):
        self.rows.clear_widgets()
        for a in self.store.items:
            row=BoxLayout(size_hint_y=None,height=dp(58),spacing=dp(5))
            row.add_widget(Label(text=a['time']+'  '+a['label'], shorten=True, text_size=(dp(140),None)))
            row.add_widget(self.button('ON' if a['enabled'] else 'OFF',lambda _,i=a['id']:self.change(self.store.toggle,i)))
            row.add_widget(self.button('Delete',lambda _,i=a['id']:self.change(self.store.delete,i)))
            self.rows.add_widget(row)
    def tick(self,dt):
        now=datetime.now(); self.clock.text=now.strftime('%H:%M:%S'); self.pending.extend(self.store.due(now))
        if self.pending and not self.active: self.ring(self.pending.pop(0))
    def ring(self,a):
        self.active=True
        if self.sound: self.sound.loop=True; self.sound.play()
        content=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8)); content.add_widget(Label(text=a['label']))
        popup=Popup(title='Alarm • '+a['time'],content=content,size_hint=(.85,.45),auto_dismiss=False)
        def close(snooze):
            if snooze: self.store.snooze(a['id'],datetime.now())
            if self.sound: self.sound.stop()
            popup.dismiss(); self.active=False
        content.add_widget(self.button('Snooze 5 min',lambda _:close(True))); content.add_widget(self.button('Dismiss',lambda _:close(False))); popup.open()

if __name__=='__main__': AlarmApp().run()

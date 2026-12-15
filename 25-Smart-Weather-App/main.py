from threading import Thread
from pathlib import Path
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from weather_logic import search,fetch,save,load,summary

class WeatherApp(App):
    def build(self):
        Window.clearcolor=(.035,.07,.13,1)
        self.record=None; self.f=False; self.cached=False; self.busy=False
        self.cache=Path(self.user_data_dir)/'weather.json'
        root=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(10))
        root.add_widget(Label(text='WEATHER STUDIO',font_size='25sp',bold=True,color=(.4,.8,1,1),size_hint_y=None,height=dp(52)))
        row=BoxLayout(size_hint_y=None,height=dp(48),spacing=dp(8)); self.city=TextInput(hint_text='Search city',multiline=False); row.add_widget(self.city)
        b=Button(text='Search',size_hint_x=.35,background_normal='',background_color=(.08,.4,.7,1)); b.bind(on_release=self.start); row.add_widget(b); root.add_widget(row)
        self.status=Label(text='Search for a city',size_hint_y=None,height=dp(48)); root.add_widget(self.status)
        unit=Button(text='Switch °C / °F',size_hint_y=None,height=dp(42)); unit.bind(on_release=self.toggle); root.add_widget(unit)
        scroll=ScrollView(); self.output=Label(text='',size_hint_y=None,halign='left',valign='top',font_size='17sp'); self.output.bind(width=lambda w,v:setattr(w,'text_size',(v,None)),texture_size=lambda w,v:setattr(w,'height',v[1]+dp(20))); scroll.add_widget(self.output); root.add_widget(scroll)
        root.add_widget(Label(text='Weather data: Open-Meteo',size_hint_y=None,height=dp(28),color=(.6,.7,.8,1)))
        try:self.record=load(self.cache); self.cached=True; self.render()
        except Exception:pass
        return root
    def render(self):
        if self.record:self.output.text=summary(self.record,self.f); self.status.text='Cached weather (may be stale)' if self.cached else 'Latest fetched weather'
    def toggle(self,*args):self.f=not self.f; self.render()
    def start(self,*args):
        if self.busy:return
        self.busy=True; self.status.text='Searching...'; city=self.city.text
        def work():
            try:
                places=search(city); Clock.schedule_once(lambda dt:self.choose(places))
            except Exception as e:self.error(str(e))
        Thread(target=work,daemon=True).start()
    def error(self,msg):
        def show(dt):self.busy=False; self.status.text='Request failed; previous data retained'; self.output.text=(summary(self.record,self.f)+'\n\n' if self.record else '')+msg
        Clock.schedule_once(show)
    def choose(self,places):
        self.busy=False
        if not places:self.status.text='No matching city'; return
        panel=BoxLayout(orientation='vertical',spacing=dp(5)); popup=Popup(title='Choose location',content=panel,size_hint=(.94,.8))
        for p in places:
            b=Button(text=', '.join(filter(None,[p['name'],p.get('admin1'),p.get('country')]))); b.bind(on_release=lambda _,p=p:(popup.dismiss(),self.refresh(p))); panel.add_widget(b)
        popup.open()
    def refresh(self,p):
        self.busy=True; self.status.text='Fetching weather...'
        def work():
            try:
                record=fetch(p); summary(record); save(self.cache,record); Clock.schedule_once(lambda dt:self.accept(record))
            except Exception as e:self.error(str(e))
        Thread(target=work,daemon=True).start()
    def accept(self,record):self.record=record; self.cached=False; self.busy=False; self.render()

if __name__=='__main__':WeatherApp().run()

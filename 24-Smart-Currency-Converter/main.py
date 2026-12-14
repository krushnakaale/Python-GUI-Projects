from pathlib import Path
from threading import Thread
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from currency_logic import SAMPLE, convert, fetch_rates, load_cache, save_json
import json
Window.clearcolor=(.035,.065,.12,1)
class CurrencyStudio(App):
    def build(self):
        self.title='Currency Studio'; self.folder=Path(self.user_data_dir); self.folder.mkdir(parents=True,exist_ok=True)
        self.data=load_cache(self.folder/'rates.json')
        try: self.history=json.loads((self.folder/'history.json').read_text())
        except (OSError,ValueError): self.history=[]
        root=BoxLayout(orientation='vertical',padding=dp(18),spacing=dp(10))
        def label(text,size=16,height=40): return Label(text=text,font_size=dp(size),size_hint_y=None,height=dp(height),color=(.8,.9,.96,1))
        def button(text,fn):
            b=Button(text=text,size_hint_y=None,height=dp(48),background_normal='',background_color=(.06,.48,.36,1)); b.bind(on_release=fn); return b
        root.add_widget(label('CURRENCY STUDIO',26,52)); root.add_widget(label('LOCAL CONVERSION WORKSPACE',12,25))
        self.amount=TextInput(text='100',multiline=False,size_hint_y=None,height=dp(50),input_filter='float'); root.add_widget(self.amount)
        row=BoxLayout(size_hint_y=None,height=dp(48),spacing=dp(8)); self.source=Spinner(text='USD',values=tuple(SAMPLE)); self.target=Spinner(text='INR',values=tuple(SAMPLE)); row.add_widget(self.source); row.add_widget(button('Swap',self.swap)); row.add_widget(self.target); root.add_widget(row)
        self.result=label('',32,65); root.add_widget(self.result)
        self.status=label(self.data['label'],12,52); self.status.bind(size=lambda w,s:setattr(w,'text_size',(s[0],None))); root.add_widget(self.status)
        root.add_widget(button('Convert & save',self.record)); self.refresh=button('Refresh online rates',self.update); root.add_widget(self.refresh)
        root.add_widget(label('RECENT CONVERSIONS',14,30)); scroll=ScrollView(); self.log=Label(size_hint_y=None,halign='left',valign='top'); self.log.bind(width=lambda w,v:setattr(w,'text_size',(v,None)),texture_size=lambda w,v:setattr(w,'height',v[1]+dp(20))); scroll.add_widget(self.log); root.add_widget(scroll)
        for w,p in [(self.amount,'text'),(self.source,'text'),(self.target,'text')]: w.bind(**{p:self.calculate})
        self.calculate(); self.show_history(); return root
    def calculate(self,*args):
        try: self.result.text=f'{convert(self.amount.text,self.source.text,self.target.text,self.data["rates"]):,.2f} {self.target.text}'
        except ValueError: self.result.text='Invalid amount'
    def swap(self,*args): self.source.text,self.target.text=self.target.text,self.source.text
    def record(self,*args):
        self.calculate()
        if self.result.text=='Invalid amount': return
        self.history=([f'{self.amount.text} {self.source.text} = {self.result.text} | {self.data["label"]}']+self.history)[:50]
        save_json(self.folder/'history.json',self.history); self.show_history()
    def show_history(self): self.log.text='\n\n'.join(self.history) or 'No conversions saved yet.'
    def update(self,*args):
        self.refresh.disabled=True; self.status.text='Refreshing rates...'
        def worker():
            try: data=fetch_rates(); save_json(self.folder/'rates.json',data); Clock.schedule_once(lambda dt:self.finish(data),0)
            except Exception: Clock.schedule_once(lambda dt:self.finish(None),0)
        Thread(target=worker,daemon=True).start()
    def finish(self,data):
        if data: self.data=data
        self.status.text=('Refresh failed; using previous rates.\n' if data is None else '')+self.data['label']; self.refresh.disabled=False; self.calculate()
if __name__=='__main__': CurrencyStudio().run()

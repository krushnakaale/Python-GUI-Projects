from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.core.clipboard import Clipboard
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle
from converter_logic import UNITS, convert, format_result
from pathlib import Path
import json
NAVY=(.09,.17,.30,1); MUTED=(.32,.40,.50,1); WHITE=(1,1,1,1); BG=(.94,.96,.98,1)
class Converter(App):
    def build(self):
        self.title='Smart Unit Converter'; Window.clearcolor=BG
        self.history_file=Path(self.user_data_dir)/'history.json'
        try: self.history=json.loads(self.history_file.read_text())
        except (OSError,ValueError): self.history=[]
        if not isinstance(self.history,list): self.history=[]
        self.history=[x for x in self.history if isinstance(x,str)][:20]
        scroll=ScrollView(); self.rootbox=BoxLayout(orientation='vertical',padding=dp(20),spacing=dp(12),size_hint_y=None)
        self.rootbox.bind(minimum_height=self.rootbox.setter('height')); scroll.add_widget(self.rootbox)
        self.label(self.rootbox,'UTILITIES  /  PROJECT 09',14,28,MUTED)
        self.label(self.rootbox,'Smart Unit Converter',27,48,NAVY)
        self.label(self.rootbox,'Convert accurately. Work offline.',15,30,MUTED)
        panel=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(10),size_hint_y=None,height=dp(421)); self.rootbox.add_widget(panel)
        with panel.canvas.before:
            Color(*WHITE); rect=RoundedRectangle(pos=panel.pos,size=panel.size,radius=[dp(14)])
        panel.bind(pos=lambda w,v:setattr(rect,'pos',v),size=lambda w,v:setattr(rect,'size',v))
        self.label(panel,'CATEGORY',13,22,MUTED)
        self.category=self.spinner(panel,'Length',list(UNITS))
        self.label(panel,'VALUE',13,22,MUTED)
        self.value=TextInput(text='1',multiline=False,size_hint_y=None,height=dp(48),font_size=dp(22),padding=[dp(12),dp(10)],background_color=BG,foreground_color=NAVY); panel.add_widget(self.value)
        row=BoxLayout(spacing=dp(8),size_hint_y=None,height=dp(48)); panel.add_widget(row)
        self.source=self.spinner(row,'Meter',list(UNITS['Length'])); self.target=self.spinner(row,'Centimeter',list(UNITS['Length']))
        self.button(panel,'Swap units',self.swap)
        self.result=self.label(panel,'',30,55,NAVY)
        self.status=self.label(panel,'',13,30,MUTED)
        actions=BoxLayout(spacing=dp(8),size_hint_y=None,height=dp(48)); self.rootbox.add_widget(actions)
        self.button(actions,'Save result',self.save); self.button(actions,'Copy',self.copy); self.button(actions,'Reset',self.reset)
        self.label(self.rootbox,'Recent conversions',20,36,NAVY)
        self.history_label=self.label(self.rootbox,'',15,160,MUTED)
        self.button(self.rootbox,'Clear history',self.clear_history)
        self.category.bind(text=self.change_category)
        for w in (self.value,self.source,self.target): w.bind(text=self.update)
        self.update(); self.show_history(); return scroll
    def label(self,parent,text,size,height,color):
        w=Label(text=text,font_size=dp(size),color=color,size_hint_y=None,height=dp(height),halign='left',valign='middle')
        w.bind(size=lambda obj,v:setattr(obj,'text_size',v)); parent.add_widget(w); return w
    def spinner(self,parent,text,values):
        w=Spinner(text=text,values=values,size_hint_y=None,height=dp(48),background_normal='',background_color=NAVY,color=WHITE); parent.add_widget(w); return w
    def button(self,parent,text,fn):
        w=Button(text=text,size_hint_y=None,height=dp(46),background_normal='',background_color=NAVY,color=WHITE); w.bind(on_release=lambda *_:fn()); parent.add_widget(w)
    def change_category(self,*_):
        units=list(UNITS[self.category.text]); self.source.values=units; self.target.values=units; self.source.text=units[0]; self.target.text=units[1]; self.update()
    def update(self,*_):
        try:
            self.answer=format_result(convert(self.value.text,self.category.text,self.source.text,self.target.text)); self.result.text=self.answer; self.status.text=self.target.text
        except (ValueError,KeyError,OverflowError): self.answer=None; self.result.text='--'; self.status.text='Enter a valid value and units.'
    def swap(self): self.source.text,self.target.text=self.target.text,self.source.text; self.update()
    def reset(self): self.category.text='Length'; self.source.text='Meter'; self.target.text='Centimeter'; self.value.text='1'; self.update()
    def copy(self):
        if self.answer is not None: Clipboard.copy(self.answer); self.status.text='Result copied'
    def persist(self):
        try: self.history_file.parent.mkdir(parents=True,exist_ok=True); self.history_file.write_text(json.dumps(self.history))
        except OSError: self.status.text='Could not save history.'
    def save(self):
        if self.answer is not None:
            self.history.insert(0,f'{self.value.text} {self.source.text} = {self.answer} {self.target.text}'); self.history=self.history[:20]; self.persist(); self.show_history()
    def show_history(self): self.history_label.text='\n'.join(self.history[:5]) or 'No saved conversions yet.'
    def clear_history(self): self.history=[]; self.persist(); self.show_history()
if __name__=='__main__': Converter().run()

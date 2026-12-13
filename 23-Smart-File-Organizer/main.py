from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserListView
from kivy.core.window import Window
from kivy.metrics import dp
from organizer import scan, organize, undo
from collections import Counter
from pathlib import Path
Window.clearcolor=(.045,.07,.11,1)
class FileStudio(App):
    def build(self):
        self.title='File Studio'; root=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(10))
        def label(text,height=40): return Label(text=text,size_hint_y=None,height=dp(height),color=(.65,.85,1,1))
        root.add_widget(label('FILE STUDIO  /  Smart Organizer',55))
        self.path=TextInput(text=self.user_data_dir,multiline=False,size_hint_y=None,height=dp(48)); root.add_widget(self.path)
        def button(text,fn,parent=root):
            b=Button(text=text,size_hint_y=None,height=dp(46),background_normal='',background_color=(.08,.32,.57,1)); b.bind(on_release=lambda *_:fn()); parent.add_widget(b)
        button('Choose folder',self.choose); button('Scan / Preview',self.preview)
        self.status=label('Choose a folder to begin',48); root.add_widget(self.status)
        scroll=ScrollView(); self.results=Label(text='',size_hint_y=None,halign='left',valign='top'); self.results.bind(width=lambda w,v:setattr(w,'text_size',(v,None)),texture_size=lambda w,v:setattr(w,'height',v[1]+dp(20))); scroll.add_widget(self.results); root.add_widget(scroll)
        button('Copy into categories',lambda:self.execute(False)); button('Move into categories',self.confirm); button('Undo last batch',lambda:self.action(lambda:undo(self.path.text),'Undo complete'))
        return root
    def choose(self):
        layout=BoxLayout(orientation='vertical'); chooser=FileChooserListView(path=self.path.text if Path(self.path.text).is_dir() else self.user_data_dir,dirselect=True); layout.add_widget(chooser); popup=Popup(title='Select folder',content=layout,size_hint=(.95,.9)); b=Button(text='Use this folder',size_hint_y=None,height=dp(48)); layout.add_widget(b)
        def select(*_): self.path.text=chooser.selection[0] if chooser.selection and Path(chooser.selection[0]).is_dir() else chooser.path; popup.dismiss(); self.preview()
        b.bind(on_release=select); popup.open()
    def preview(self):
        try:
            rows=scan(self.path.text); self.status.text=f'{len(rows)} files | '+', '.join(f'{k}: {v}' for k,v in Counter(g for _,g in rows).items()); self.results.text='\n'.join(f'{g}  /  {p.name}' for p,g in rows)
        except Exception as e: self.status.text=str(e)
    def action(self,fn,message):
        try: fn(); self.preview(); self.status.text=message
        except Exception as e: self.status.text=str(e)
    def execute(self,move): self.action(lambda:organize(self.path.text,move),'Organization complete')
    def confirm(self):
        layout=BoxLayout(orientation='vertical'); layout.add_widget(Label(text='Move original files into Organized?')); popup=Popup(title='Confirm move',content=layout,size_hint=(.9,.4)); b=Button(text='Confirm move'); layout.add_widget(b); b.bind(on_release=lambda *_:(popup.dismiss(),self.execute(True))); c=Button(text='Cancel'); layout.add_widget(c); c.bind(on_release=popup.dismiss); popup.open()
if __name__=='__main__': FileStudio().run()

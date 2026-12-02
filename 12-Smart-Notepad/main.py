from kivy.app import App
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup
from kivy.core.window import Window
from note_logic import Notes, stats
from pathlib import Path
import json

class SmartNotepad(App):
    def build(self):
        self.title='Smart Notepad'; self.store=Notes(Path(self.user_data_dir)/'notes'); self.current=None; self.loading=False
        self.settings=Path(self.user_data_dir)/'settings.json'
        try: self.prefs=json.loads(self.settings.read_text())
        except (OSError,ValueError): self.prefs={}
        self.dark=bool(self.prefs.get('dark',False)); self.size=18
        self.rootbox=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(10))
        self.heading=Label(text='SMART NOTEPAD  |  WORKSPACE 12',bold=True,size_hint_y=None,height=dp(42),font_size=dp(20)); self.rootbox.add_widget(self.heading)
        bar=BoxLayout(size_hint_y=None,height=dp(46),spacing=dp(6)); self.rootbox.add_widget(bar)
        for name,fn in [('New',self.new),('Save',self.save),('Rename',self.rename),('Delete',self.delete)]: bar.add_widget(self.btn(name,fn))
        bar2=BoxLayout(size_hint_y=None,height=dp(44),spacing=dp(6)); self.rootbox.add_widget(bar2)
        self.search=TextInput(hint_text='Search notes',multiline=False,size_hint_x=.45); self.search.bind(text=lambda *_:self.refresh()); bar2.add_widget(self.search)
        self.selector=Spinner(text='Open note',values=(),size_hint_x=.55); self.selector.bind(text=self.open_note); bar2.add_widget(self.selector)
        self.editor=TextInput(hint_text='Start writing...',font_size=dp(self.size),padding=[dp(16),dp(16)],disabled=True); self.editor.bind(text=self.changed); self.rootbox.add_widget(self.editor)
        tools=BoxLayout(size_hint_y=None,height=dp(42),spacing=dp(6)); self.rootbox.add_widget(tools)
        for name,fn in [('A-',lambda:self.font(-2)),('A+',lambda:self.font(2)),('Theme',self.theme)]: tools.add_widget(self.btn(name,fn))
        self.status=Label(text='Create or open a note',size_hint_y=None,height=dp(32),font_size=dp(13)); self.rootbox.add_widget(self.status)
        self.refresh(); self.apply_theme(); Clock.schedule_interval(lambda dt:self.save(quiet=True),2); return self.rootbox
    def btn(self,text,fn):
        b=Button(text=text,background_normal='',background_color=(.12,.23,.39,1)); b.bind(on_release=lambda *_:fn()); return b
    def refresh(self): self.selector.values=self.store.list(self.search.text)
    def changed(self,*_):
        if not self.loading: self.update_status()
    def update_status(self):
        w,c,l=stats(self.editor.text); self.status.text=f'{self.current or "No note"} | {w} words | {c} chars | {l} lines'
    def save(self,quiet=False):
        if self.current:
            try: self.store.save(self.current,self.editor.text); self.update_status()
            except OSError as e: self.status.text=str(e)
    def open_note(self,_,name):
        if name not in self.store.list() or name==self.current:return
        self.save(); self.current=name; self.loading=True; self.editor.disabled=False; self.editor.text=self.store.read(name); self.loading=False; self.update_status()
    def dialog(self,title,action,confirm=False):
        box=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8)); field=TextInput(multiline=False,hint_text='Note name'); msg=Label(text='Confirm deletion?' if confirm else '',size_hint_y=None,height=dp(48)); box.add_widget(msg)
        if not confirm: box.add_widget(field)
        p=Popup(title=title,content=box,size_hint=(.9,None),height=dp(220)); row=BoxLayout(size_hint_y=None,height=dp(44)); box.add_widget(row)
        def go():
            try: action(field.text.strip()); p.dismiss()
            except (ValueError,OSError) as e: msg.text=str(e)
        row.add_widget(self.btn('Cancel',p.dismiss)); row.add_widget(self.btn('Confirm',go)); p.open()
    def new(self):
        def create(name):
            if self.store.path(name).exists(): raise ValueError('Name already exists')
            self.save(); self.store.save(name,''); self.refresh(); self.selector.text=name
        self.dialog('New note',create)
    def rename(self):
        if not self.current:return
        def action(name):
            self.save(); self.store.rename(self.current,name); self.current=name; self.refresh(); self.selector.text=name; self.update_status()
        self.dialog('Rename note',action)
    def delete(self):
        if not self.current:return
        def action(_):
            self.store.delete(self.current); self.current=None; self.editor.text=''; self.editor.disabled=True; self.selector.text='Open note'; self.refresh(); self.update_status()
        self.dialog('Delete note',action,True)
    def font(self,delta): self.size=max(12,min(32,self.size+delta)); self.editor.font_size=dp(self.size)
    def theme(self):
        self.dark=not self.dark; self.apply_theme(); self.settings.write_text(json.dumps({'dark':self.dark}))
    def apply_theme(self):
        bg=(.07,.10,.16,1) if self.dark else (.94,.96,.98,1); fg=(.9,.94,1,1) if self.dark else (.08,.15,.25,1)
        Window.clearcolor=bg; self.heading.color=fg; self.status.color=fg; self.editor.background_color=(.13,.18,.25,1) if self.dark else (1,1,1,1); self.editor.foreground_color=fg; self.editor.cursor_color=fg
    def on_pause(self): self.save(); return True
    def on_stop(self): self.save()
if __name__=='__main__': SmartNotepad().run()

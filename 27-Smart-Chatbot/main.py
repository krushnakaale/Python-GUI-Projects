from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from chatbot import reply, load, save

class ChatStudio(App):
    def build(self):
        self.title = 'Chat Studio'
        Window.clearcolor = (.04,.07,.13,1)
        self.path = Path(self.user_data_dir)/'history.json'
        self.messages = load(self.path)
        root = BoxLayout(orientation='vertical', padding=dp(12), spacing=dp(8))
        root.add_widget(Label(text='CHAT STUDIO | Offline assistant', size_hint_y=None,height=dp(48),font_size='20sp'))
        self.scroll = ScrollView()
        self.feed = BoxLayout(orientation='vertical',size_hint_y=None,spacing=dp(8))
        self.feed.bind(minimum_height=self.feed.setter('height'))
        self.scroll.add_widget(self.feed); root.add_widget(self.scroll)
        quick = BoxLayout(size_hint_y=None,height=dp(42),spacing=dp(5))
        for text in ('Hello','Python','Time'):
            b=Button(text=text,background_normal='',background_color=(.23,.24,.48,1)); b.bind(on_release=lambda _,t=text:self.send(t)); quick.add_widget(b)
        root.add_widget(quick)
        self.entry=TextInput(hint_text='Type a message...',multiline=False,size_hint_y=None,height=dp(48)); self.entry.bind(on_text_validate=lambda _:self.send(self.entry.text)); root.add_widget(self.entry)
        actions=BoxLayout(size_hint_y=None,height=dp(46),spacing=dp(8))
        for text,fn in [('Send',lambda _:self.send(self.entry.text)),('Clear chat',self.confirm)]:
            b=Button(text=text,background_normal='',background_color=(.29,.25,.65,1)); b.bind(on_release=fn); actions.add_widget(b)
        root.add_widget(actions); self.status=Label(text='Local history only',size_hint_y=None,height=dp(26)); root.add_widget(self.status); self.render(); return root
    def render(self):
        self.feed.clear_widgets()
        for m in self.messages:
            label=Label(text=m['role']+'  |  '+m['text'],size_hint_y=None,halign='left',valign='middle',color=(.72,.8,1,1) if m['role']=='You' else (1,1,1,1))
            label.bind(width=lambda w,v:setattr(w,'text_size',(max(1,v-dp(16)),None)))
            label.bind(texture_size=lambda w,v:setattr(w,'height',max(dp(48),v[1]+dp(16))))
            self.feed.add_widget(label)
        self.scroll.scroll_y=0
    def persist(self):
        try: save(self.path,self.messages); self.status.text='Local history saved'
        except OSError: self.status.text='Could not save history'
    def send(self,text):
        text=text.strip()[:2000]
        if not text:return
        self.messages=(self.messages+[{'role':'You','text':text},{'role':'Bot','text':reply(text)}])[-200:]; self.entry.text=''; self.persist(); self.render()
    def confirm(self,_):
        box=BoxLayout(orientation='vertical'); box.add_widget(Label(text='Clear local chat history?')); popup=Popup(title='Confirm',content=box,size_hint=(.85,.35))
        for title,fn in [('Cancel',lambda _:popup.dismiss()),('Clear',lambda _:self.clear(popup))]:
            b=Button(text=title); b.bind(on_release=fn); box.add_widget(b)
        popup.open()
    def clear(self,popup):
        self.messages=[]; self.persist(); self.render(); popup.dismiss()

if __name__=='__main__': ChatStudio().run()

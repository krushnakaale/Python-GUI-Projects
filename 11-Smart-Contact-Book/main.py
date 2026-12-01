from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle
from contact_logic import ContactBook
NAVY=(.08,.16,.29,1); INK=(.12,.20,.32,1); MUTED=(.35,.42,.52,1)
def panel(**kw):
    b=BoxLayout(**kw)
    with b.canvas.before:
        Color(1,1,1,1); r=RoundedRectangle(pos=b.pos,size=b.size,radius=[dp(12)])
    b.bind(pos=lambda *_:setattr(r,'pos',b.pos),size=lambda *_:setattr(r,'size',b.size)); return b
def label(text,size=15,color=INK,**kw):
    l=Label(text=text,font_size=dp(size),color=color,halign='left',valign='middle',**kw); l.bind(size=lambda *_:setattr(l,'text_size',l.size)); return l
def button(text,fn,**kw):
    b=Button(text=text,background_normal='',background_color=NAVY,color=(1,1,1,1),font_size=dp(13),**kw); b.bind(on_release=lambda *_:fn()); return b
class ContactApp(App):
    def build(self):
        self.title='Smart Contact Book'; Window.clearcolor=(.94,.96,.98,1)
        self.book=ContactBook(Path(self.user_data_dir)/'contacts.json')
        root=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(10))
        root.add_widget(label('WORKSPACE / PROJECT 11',12,MUTED,size_hint_y=None,height=dp(24)))
        root.add_widget(label('Smart Contact Book',26,size_hint_y=None,height=dp(45)))
        self.stats=label('',16,size_hint_y=None,height=dp(40)); root.add_widget(self.stats)
        root.add_widget(button('+ New contact',lambda:self.editor(),size_hint_y=None,height=dp(44)))
        self.query=TextInput(hint_text='Search name, phone or email',multiline=False,size_hint_y=None,height=dp(44)); root.add_widget(self.query)
        self.filter=Spinner(text='All',values=('All','Favorites','Personal','Work','Other'),size_hint_y=None,height=dp(42),background_normal='',background_color=NAVY); root.add_widget(self.filter)
        scroll=ScrollView(); self.rows=BoxLayout(orientation='vertical',spacing=dp(10),size_hint_y=None); self.rows.bind(minimum_height=self.rows.setter('height')); scroll.add_widget(self.rows); root.add_widget(scroll)
        root.add_widget(button('Export CSV',self.export,size_hint_y=None,height=dp(44)))
        self.status=label('',12,MUTED,size_hint_y=None,height=dp(38)); root.add_widget(self.status)
        self.query.bind(text=lambda *_:self.refresh()); self.filter.bind(text=lambda *_:self.refresh()); self.refresh(); return root
    def refresh(self):
        self.stats.text=f'{len(self.book.contacts)} contacts   |   {sum(c["favorite"] for c in self.book.contacts)} favorites'; self.rows.clear_widgets()
        for c in self.book.search(self.query.text,self.filter.text):
            card=panel(orientation='vertical',padding=dp(12),spacing=dp(4),size_hint_y=None,height=dp(154))
            card.add_widget(label(c['name'],19)); card.add_widget(label(c['phone']+'  |  '+c['category'],13,MUTED)); card.add_widget(label(c['email'],13,MUTED))
            actions=BoxLayout(spacing=dp(6),size_hint_y=None,height=dp(36)); actions.add_widget(button('Unfavorite' if c['favorite'] else 'Favorite',lambda c=c:self.toggle(c))); actions.add_widget(button('Edit',lambda c=c:self.editor(c))); actions.add_widget(button('Delete',lambda c=c:self.confirm(c))); card.add_widget(actions); self.rows.add_widget(card)
        if not self.rows.children:self.rows.add_widget(label('No contacts found.',15,MUTED,size_hint_y=None,height=dp(60)))
    def toggle(self,c): self.book.favorite(c['id']); self.refresh()
    def confirm(self,c):
        b=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8)); p=Popup(title='Delete contact?',content=b,size_hint=(.9,None),height=dp(200)); b.add_widget(label(c['name'],color=(1,1,1,1))); b.add_widget(button('Delete',lambda:(self.book.delete(c['id']),p.dismiss(),self.refresh()))); b.add_widget(button('Cancel',p.dismiss)); p.open()
    def editor(self,c=None):
        c=c or {}; b=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8)); p=Popup(title='Edit contact' if c else 'New contact',content=b,size_hint=(.94,.85)); fields={}
        for k in ('name','phone','email'):
            fields[k]=TextInput(text=c.get(k,''),hint_text=k.title(),multiline=False); b.add_widget(fields[k])
        cat=Spinner(text=c.get('category','Personal'),values=('Personal','Work','Other')); b.add_widget(cat); error=label('',12,(1,.65,.65,1)); b.add_widget(error)
        def save():
            try:self.book.put(*(fields[k].text for k in ('name','phone','email')),category=cat.text,id=c.get('id'))
            except (ValueError,OSError) as e:error.text=str(e); return
            p.dismiss(); self.refresh()
        b.add_widget(button('Save contact',save)); b.add_widget(button('Cancel',p.dismiss)); p.open()
    def export(self):
        path=Path(self.user_data_dir)/'contacts.csv'
        try:self.book.export(path); self.status.text='Saved: '+str(path)
        except OSError as e:self.status.text=str(e)
if __name__=='__main__': ContactApp().run()

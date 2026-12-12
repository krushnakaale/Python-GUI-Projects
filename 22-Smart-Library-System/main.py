from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from library_logic import Library
Window.clearcolor=(.035,.065,.11,1)
class Studio(App):
    def build(self):
        self.lib=Library(str(Path(self.user_data_dir)/'library.db'))
        self.rootbox=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(8))
        self.rootbox.add_widget(Label(text='LIBRARY STUDIO',font_size='24sp',size_hint_y=None,height=dp(48),color=(.4,1,.75,1)))
        self.stats=Label(size_hint_y=None,height=dp(52)); self.rootbox.add_widget(self.stats)
        nav=BoxLayout(size_hint_y=None,height=dp(44),spacing=dp(5))
        for name in ['Books','Members','Loans']:
            b=Button(text=name,background_normal='',background_color=(.08,.32,.27,1)); b.bind(on_release=lambda _,n=name:self.page(n)); nav.add_widget(b)
        self.rootbox.add_widget(nav)
        scroll=ScrollView(); self.body=BoxLayout(orientation='vertical',spacing=dp(8),size_hint_y=None); self.body.bind(minimum_height=self.body.setter('height')); scroll.add_widget(self.body); self.rootbox.add_widget(scroll)
        self.status=Label(size_hint_y=None,height=dp(55)); self.status.bind(size=lambda w,s:setattr(w,'text_size',s)); self.rootbox.add_widget(self.status)
        self.page('Books'); return self.rootbox
    def field(self,h):
        w=TextInput(hint_text=h,multiline=False,size_hint_y=None,height=dp(44)); self.body.add_widget(w); return w
    def button(self,t,fn):
        b=Button(text=t,size_hint_y=None,height=dp(44),background_normal='',background_color=(.08,.38,.30,1)); b.bind(on_release=lambda _:self.run_action(fn)); self.body.add_widget(b)
    def run_action(self,fn):
        try: fn(); self.status.text='Done'; self.page(self.current)
        except Exception as e: self.status.text=str(e)
    def line(self,t):
        w=Label(text=t,size_hint_y=None,height=dp(62),halign='left',valign='middle'); w.bind(size=lambda w,s:setattr(w,'text_size',s)); self.body.add_widget(w)
    def page(self,n):
        self.current=n; self.body.clear_widgets(); self.stats.text='  |  '.join(f'{k.title()}: {v}' for k,v in self.lib.stats().items())
        if n=='Books':
            search=self.field('Search title or author'); self.button('Search',lambda:self.show_search(search.text))
            title=self.field('Title'); author=self.field('Author'); copies=self.field('Copies'); id=self.field('Book ID (edit/delete)')
            self.button('Add book',lambda:self.lib.add_book(title.text,author.text,copies.text)); self.button('Update book',lambda:self.lib.edit(int(id.text),title.text,author.text,copies.text)); self.button('Delete unused book by ID',lambda:self.lib.delete(int(id.text)))
            for r in self.lib.books(): self.line(f"#{r['id']}  {r['title']} — {r['author']}\nAvailable: {r['available']}/{r['copies']}")
        elif n=='Members':
            name=self.field('Member name'); self.button('Register member',lambda:self.lib.member(name.text))
            for r in self.lib.db.execute('SELECT * FROM members'): self.line(f"#{r['id']}  {r['name']}")
        else:
            book=self.field('Book ID'); member=self.field('Member ID'); loan=self.field('Loan ID for return'); self.button('Issue for 14 days',lambda:self.lib.issue(int(book.text),int(member.text))); self.button('Return book',lambda:self.lib.return_book(int(loan.text)))
            for r in self.lib.history(): self.line(f"#{r['id']} {r['title']} / {r['name']}\nDue: {r['due']} | {r['returned'] or 'Active'}")
    def show_search(self,q):
        from kivy.uix.popup import Popup
        from kivy.uix.textinput import TextInput
        text='\n'.join(f"#{r['id']} {r['title']} — {r['author']}" for r in self.lib.books(q)) or 'No matches'
        Popup(title='Search results',content=TextInput(text=text,readonly=True),size_hint=(.9,.7)).open()
if __name__=='__main__': Studio().run()

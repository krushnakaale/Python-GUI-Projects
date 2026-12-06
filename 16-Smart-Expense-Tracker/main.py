from pathlib import Path
from datetime import date
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.progressbar import ProgressBar
from kivy.metrics import dp
from kivy.graphics import Color,RoundedRectangle
from expense_logic import Ledger,CATEGORIES
Window.clearcolor=(.045,.075,.12,1)
def panel():
    b=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8),size_hint_y=None)
    b.bind(minimum_height=b.setter('height'))
    with b.canvas.before:
        Color(.09,.14,.21,1); rect=RoundedRectangle(pos=b.pos,size=b.size,radius=[dp(12)])
    b.bind(pos=lambda *_:setattr(rect,'pos',b.pos),size=lambda *_:setattr(rect,'size',b.size)); return b
def label(text,size=16,height=36,color=(.9,.94,.98,1)):
    return Label(text=text,font_size=dp(size),size_hint_y=None,height=dp(height),color=color)
def button(text,fn):
    b=Button(text=text,size_hint_y=None,height=dp(44),background_normal='',background_color=(.08,.42,.34,1)); b.bind(on_release=lambda *_:fn()); return b
class ExpenseApp(App):
    def build(self):
        self.title='Smart Expense Tracker'; self.ledger=Ledger(Path(self.user_data_dir)/'ledger.json')
        root=BoxLayout(orientation='vertical',padding=dp(14),spacing=dp(8)); root.add_widget(label('FINANCE / PROJECT 16',13,25)); root.add_widget(label('Smart Expense Tracker',25,48))
        self.month=TextInput(hint_text='Filter month: YYYY-MM (blank = all)',multiline=False,size_hint_y=None,height=dp(44)); self.month.bind(text=lambda *_:self.refresh()); root.add_widget(self.month)
        actions=BoxLayout(size_hint_y=None,height=dp(44),spacing=dp(8)); actions.add_widget(button('+ Transaction',lambda:self.edit())); actions.add_widget(button('Export CSV',self.export)); root.add_widget(actions)
        scroll=ScrollView(); self.content=BoxLayout(orientation='vertical',spacing=dp(10),size_hint_y=None); self.content.bind(minimum_height=self.content.setter('height')); scroll.add_widget(self.content); root.add_widget(scroll); self.refresh(); return root
    def refresh(self):
        self.content.clear_widgets(); month=self.month.text.strip(); i,e,b=self.ledger.summary(month); p=panel(); p.add_widget(label('AVAILABLE BALANCE',13)); p.add_widget(label(f'INR {b:,.2f}',30,55,(.35,.9,.7,1))); p.add_widget(label(f'Income {i:,.2f}   |   Expenses {e:,.2f}',14)); self.content.add_widget(p)
        p=panel(); p.add_widget(label('Spending by category',19)); cats=self.ledger.categories(month)
        for c,v in cats.items():
            p.add_widget(label(f'{c}: INR {v:,.2f}',14,28)); p.add_widget(ProgressBar(max=float(e) or 1,value=float(v),size_hint_y=None,height=dp(12)))
        self.content.add_widget(p); self.content.add_widget(label('Transaction history',20))
        for r in self.ledger.filtered(month):
            p=panel(); p.add_widget(label(r['title'][:48],18)); p.add_widget(label(f"{r['date']} | {r['category']} | {r['kind']} INR {r['amount']}",13)); a=BoxLayout(size_hint_y=None,height=dp(44),spacing=dp(8)); a.add_widget(button('Edit',lambda r=r:self.edit(r))); a.add_widget(button('Delete',lambda r=r:self.confirm(r))); p.add_widget(a); self.content.add_widget(p)
    def confirm(self,r):
        p=panel(); p.add_widget(label('Delete this transaction?')); pop=Popup(title='Confirm',content=p,size_hint=(.85,None),height=dp(220)); p.add_widget(button('Delete',lambda:(self.ledger.delete(r['id']),pop.dismiss(),self.refresh()))); p.add_widget(button('Cancel',pop.dismiss)); pop.open()
    def edit(self,r=None):
        r=r or {}; p=BoxLayout(orientation='vertical',padding=dp(12),spacing=dp(8)); fields=[]
        for key,hint in [('title','Description'),('amount','Amount (INR)'),('date','YYYY-MM-DD')]:
            t=TextInput(text=r.get(key,date.today().isoformat() if key=='date' else ''),hint_text=hint,multiline=False,size_hint_y=None,height=dp(44)); fields.append(t); p.add_widget(t)
        kind=Spinner(text=r.get('kind','Expense'),values=('Expense','Income'),size_hint_y=None,height=dp(44)); cat=Spinner(text=r.get('category','Other'),values=CATEGORIES,size_hint_y=None,height=dp(44)); p.add_widget(kind); p.add_widget(cat); status=label('',13,48); p.add_widget(status); pop=Popup(title='Transaction',content=p,size_hint=(.92,None),height=dp(430))
        def save():
            try: self.ledger.put(fields[0].text,fields[1].text,kind.text,cat.text,fields[2].text,r.get('id')); pop.dismiss(); self.refresh()
            except (ValueError,OSError) as exc: status.text=str(exc)
        p.add_widget(button('Save transaction',save)); pop.open()
    def export(self):
        path=Path(self.user_data_dir)/'transactions.csv'; self.ledger.export(path,self.month.text.strip()); Popup(title='CSV saved in app storage',content=Label(text=str(path),text_size=(dp(250),None)),size_hint=(.9,.4)).open()
if __name__=='__main__': ExpenseApp().run()

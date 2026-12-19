from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from banking import Bank

class BankStudio(App):
    def build(self):
        self.title='Bank Studio | Simulation'; Window.clearcolor=(.04,.08,.14,1)
        self.bank=Bank(str(Path(self.user_data_dir)/'bank.sqlite'))
        root=BoxLayout(orientation='vertical',padding=dp(16),spacing=dp(8))
        root.add_widget(Label(text='BANK STUDIO',font_size='26sp',size_hint_y=None,height=dp(48),color=(.4,1,.8,1)))
        root.add_widget(Label(text='Virtual money only | Local simulator',size_hint_y=None,height=dp(30)))
        self.holder=self.field(root,'New account name'); self.button(root,'Create account',lambda:self.execute(lambda:self.bank.create(self.holder.text)))
        self.account=self.field(root,'Account number'); self.amount=self.field(root,'Amount (INR)'); self.target=self.field(root,'Transfer destination account')
        row=BoxLayout(size_hint_y=None,height=dp(46),spacing=dp(6)); root.add_widget(row)
        self.button(row,'Deposit',lambda:self.execute(lambda:self.bank.deposit(int(self.account.text),self.amount.text)))
        self.button(row,'Withdraw',lambda:self.execute(lambda:self.bank.withdraw(int(self.account.text),self.amount.text)))
        self.button(root,'Transfer',lambda:self.execute(lambda:self.bank.transfer(int(self.account.text),int(self.target.text),self.amount.text)))
        self.button(root,'Refresh / History',lambda:self.execute(lambda:None))
        self.status=Label(text='',size_hint_y=None,height=dp(42)); root.add_widget(self.status)
        scroll=ScrollView(); self.output=Label(text='',size_hint_y=None,halign='left',valign='top'); self.output.bind(width=lambda w,v:setattr(w,'text_size',(v,None)),texture_size=lambda w,v:setattr(w,'height',v[1]+dp(12))); scroll.add_widget(self.output); root.add_widget(scroll); self.refresh(); return root
    def field(self,root,hint):
        w=TextInput(hint_text=hint,multiline=False,size_hint_y=None,height=dp(44)); root.add_widget(w); return w
    def button(self,root,text,fn):
        w=Button(text=text,size_hint_y=None,height=dp(44),background_normal='',background_color=(.06,.40,.32,1)); w.bind(on_release=lambda *_:fn()); root.add_widget(w)
    def execute(self,fn):
        try: fn(); self.status.text='Operation successful'
        except (ValueError,OverflowError) as e: self.status.text=str(e)
        self.refresh()
    def refresh(self):
        lines=['ACCOUNTS']+[f'{a:06d} | {n} | INR {b/100:,.2f}' for a,n,b in self.bank.accounts()]
        try:
            a=int(self.account.text); lines+=['','TRANSACTIONS']+[f'{k}: INR {v/100:+,.2f} | {t[:10]}' for k,v,t in self.bank.history(a)]
        except (ValueError,OverflowError): pass
        self.output.text='\n'.join(lines)
    def on_stop(self): self.bank.close()
if __name__=='__main__': BankStudio().run()

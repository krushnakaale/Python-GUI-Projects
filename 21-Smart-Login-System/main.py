from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from auth_logic import Auth

class Studio(App):
    def build(self):
        Window.clearcolor=(.045,.075,.13,1)
        self.title='Auth Studio'
        self.auth=Auth(str(Path(self.user_data_dir)/'accounts.sqlite3'))
        self.user=None
        self.rootbox=BoxLayout(orientation='vertical',padding=dp(18))
        self.scroll=ScrollView(do_scroll_x=False)
        self.rootbox.add_widget(self.scroll)
        self.show('login')
        return self.rootbox
    def show(self, mode):
        self.scroll.clear_widgets()
        self.panel=BoxLayout(orientation='vertical',spacing=dp(12),size_hint_y=None)
        self.panel.bind(minimum_height=self.panel.setter('height'))
        self.scroll.add_widget(self.panel)
        self.label('AUTH STUDIO',32,65)
        self.label({'login':'Welcome back','register':'Create your account','profile':'Your workspace','change':'Change password'}[mode],22,48)
        self.fields={}
        if mode in ('login','register'):
            self.field('Username')
            if mode=='register': self.field('Email')
            self.field('Password',True)
            self.button('Sign in' if mode=='login' else 'Create account',lambda: self.submit(mode))
            self.button('Create account' if mode=='login' else 'Back to login',lambda:self.show('register' if mode=='login' else 'login'))
        elif mode=='profile':
            self.label('Username: '+self.user[0],18,48)
            self.label('Email: '+self.user[1],16,48)
            self.button('Change password',lambda:self.show('change'))
            self.button('Sign out',self.logout)
        else:
            self.field('Current password',True); self.field('New password',True)
            self.button('Save password',lambda:self.submit(mode))
            self.button('Back',lambda:self.show('profile'))
        if any(f.password for f in self.fields.values()): self.button('Show / hide passwords',self.toggle)
        self.status=self.label('',15,72)
        self.label('LOCAL ACCOUNT SYSTEM  /  PROJECT 21',12,42)
    def label(self,text,size,height):
        w=Label(text=text,font_size=dp(size),size_hint_y=None,height=dp(height),color=(.8,.87,1,1))
        w.bind(width=lambda obj,val:setattr(obj,'text_size',(val,None)))
        w.halign='center'; self.panel.add_widget(w); return w
    def field(self,name,secret=False):
        self.label(name,14,25)
        f=TextInput(multiline=False,password=secret,size_hint_y=None,height=dp(48),background_normal='',background_color=(.12,.18,.27,1),foreground_color=(1,1,1,1),cursor_color=(1,1,1,1),padding=[dp(12),dp(12)])
        self.fields[name]=f; self.panel.add_widget(f)
    def button(self,text,action):
        b=Button(text=text,size_hint_y=None,height=dp(48),background_normal='',background_color=(.16,.35,.65,1)); b.bind(on_release=lambda *_:action()); self.panel.add_widget(b)
    def toggle(self):
        for name,f in self.fields.items():
            if 'password' in name.lower(): f.password=not f.password
    def submit(self,mode):
        v={k:f.text for k,f in self.fields.items()}
        try:
            if mode=='register':
                self.auth.register(v['Username'],v['Email'],v['Password']); self.show('login'); self.status.text='Account created. Sign in.'
            elif mode=='login':
                self.user=self.auth.login(v['Username'],v['Password'])
                if not self.user: raise ValueError('Invalid username or password')
                self.show('profile')
            else:
                self.auth.change_password(self.user[0],v['Current password'],v['New password']); self.show('profile'); self.status.text='Password updated.'
        except ValueError as e: self.status.text=str(e)
    def logout(self):
        self.user=None; self.show('login')
    def on_stop(self): self.auth.db.close()

if __name__=='__main__': Studio().run()

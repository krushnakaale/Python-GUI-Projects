from pathlib import Path
from threading import Thread
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from email_logic import bulk,check_mx,export

class EmailStudio(App):
    def build(self):
        self.title='Email Studio'; Window.clearcolor=(.04,.08,.14,1)
        root=BoxLayout(orientation='vertical',padding=18,spacing=12)
        root.add_widget(Label(text='EMAIL STUDIO',font_size=28,bold=True,size_hint_y=None,height=54,color=(.3,.95,.75,1)))
        root.add_widget(Label(text='Local email format verification',size_hint_y=None,height=32))
        self.entry=TextInput(hint_text='One email per line',multiline=True,background_color=(.12,.19,.28,1),foreground_color=(1,1,1,1),hint_text_color=(.7,.75,.8,1))
        root.add_widget(self.entry)
        bar=BoxLayout(size_hint_y=None,height=48,spacing=8)
        for title,fn in [('Validate',self.validate_entries),('Check MX',self.mx),('Export CSV',self.save)]:
            b=Button(text=title,background_normal='',background_color=(.08,.42,.36,1)); b.bind(on_release=fn); bar.add_widget(b)
        root.add_widget(bar)
        self.result=TextInput(readonly=True,background_color=(.08,.13,.2,1),foreground_color=(.8,1,.9,1)); root.add_widget(self.result)
        self.status=Label(text='Ready | Format checks do not verify mailboxes',size_hint_y=None,height=44,font_size=12); root.add_widget(self.status)
        self.rows=[]; return root
    def validate_entries(self,*args):
        self.rows=bulk(self.entry.text); self.result.text='\n'.join(' | '.join(r) for r in self.rows); self.status.text=f'{len(self.rows)} entries checked'
    def mx(self,*args):
        lines=self.entry.text.strip().splitlines()
        if len(lines)!=1: self.status.text='Enter one email for DNS check'; return
        self.status.text='Checking domain DNS...'
        def work():
            result=check_mx(lines[0]); Clock.schedule_once(lambda dt:setattr(self.status,'text',result))
        Thread(target=work,daemon=True).start()
    def save(self,*args):
        self.validate_entries(); p=Path(self.user_data_dir)/'email-report.csv'
        try: export(self.rows,p); self.status.text='Saved: '+str(p)
        except OSError as e: self.status.text=str(e)
if __name__=='__main__': EmailStudio().run()

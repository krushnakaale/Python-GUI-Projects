import csv
from pathlib import Path
from datetime import datetime
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from grade_logic import calculate

NAVY=(.08,.15,.27,1); BLUE=(.15,.34,.65,1); INK=(.12,.19,.29,1); MUTED=(.35,.42,.52,1); WHITE=(1,1,1,1)
class Card(BoxLayout):
    def __init__(self, color=WHITE, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            Color(*color); self.bg=RoundedRectangle(pos=self.pos,size=self.size,radius=[dp(14)])
        self.bind(pos=self.update,size=self.update)
    def update(self,*_): self.bg.pos=self.pos; self.bg.size=self.size

def label(text,size=15,color=INK,height=30):
    w=Label(text=text,font_size=dp(size),color=color,size_hint_y=None,height=dp(height),halign='left',valign='middle')
    w.bind(size=lambda obj,v:setattr(obj,'text_size',v)); return w

def field(hint): return TextInput(hint_text=hint,multiline=False,size_hint_y=None,height=dp(44),padding=[dp(10),dp(10)],background_normal='',background_active='',background_color=(.93,.95,.98,1),foreground_color=INK)
def button(text,callback,color=BLUE):
    b=Button(text=text,size_hint_y=None,height=dp(44),background_normal='',background_down='',background_color=color,font_size=dp(14)); b.bind(on_release=callback); return b

class GradeApp(App):
    title='Smart Student Grade Calculator'
    def build(self):
        Window.clearcolor=(.92,.94,.97,1)
        root=ScrollView(do_scroll_x=False); self.body=BoxLayout(orientation='vertical',padding=dp(18),spacing=dp(12),size_hint_y=None); self.body.bind(minimum_height=self.body.setter('height')); root.add_widget(self.body)
        self.body.add_widget(label('ACADEMIC WORKSPACE  /  PROJECT 10',12,MUTED))
        self.body.add_widget(label('Student Grade Calculator',24,INK,42))
        self.body.add_widget(label('Enter marks out of 100 for each subject.',14,MUTED))
        self.student_name=field('Student name'); self.roll=field('Roll number'); self.body.add_widget(self.student_name); self.body.add_widget(self.roll)
        self.body.add_widget(label('SUBJECT MARKS',13,MUTED)); self.subjects=BoxLayout(orientation='vertical',spacing=dp(8),size_hint_y=None); self.subjects.bind(minimum_height=self.subjects.setter('height')); self.body.add_widget(self.subjects); self.rows=[]
        for n in ['English','Mathematics','Science']: self.add_subject(n)
        self.body.add_widget(button('+ Add subject',lambda *_:self.add_subject()))
        self.body.add_widget(button('Calculate result',self.show_result,NAVY))
        card=Card(color=NAVY,orientation='vertical',padding=dp(16),spacing=dp(4),size_hint_y=None); card.bind(minimum_height=card.setter('height')); self.body.add_widget(card)
        card.add_widget(label('RESULT SUMMARY',12,(.75,.82,.94,1))); self.result=label('Enter marks to begin',22,WHITE,50); card.add_widget(self.result); self.detail=label('Total | Grade | Status',14,WHITE,44); card.add_widget(self.detail)
        self.breakdown=BoxLayout(orientation='vertical',size_hint_y=None); self.breakdown.bind(minimum_height=self.breakdown.setter('height')); self.body.add_widget(self.breakdown)
        self.status=label('',13,MUTED,64); self.body.add_widget(self.status); self.body.add_widget(button('Export CSV',self.export)); self.body.add_widget(button('Reset',self.reset,NAVY)); return root
    def add_subject(self,name=''):
        row=BoxLayout(spacing=dp(8),size_hint_y=None,height=dp(44)); n=field('Subject'); n.text=name; m=field('Marks'); m.size_hint_x=.45; b=button('Remove',lambda *_:self.remove(row),NAVY); b.size_hint_x=.45
        for w in (n,m,b): row.add_widget(w)
        self.rows.append((row,n,m)); self.subjects.add_widget(row)
    def remove(self,row):
        self.rows=[r for r in self.rows if r[0]!=row]; self.subjects.remove_widget(row)
    def get_result(self): return calculate([(n.text,m.text) for _,n,m in self.rows])
    def show_result(self,*_):
        self.breakdown.clear_widgets()
        try: r=self.get_result()
        except ValueError as e: self.result.text='Invalid input'; self.detail.text=''; self.status.text=str(e); return
        self.result.text=f"{r['percentage']:.2f}%   |   Grade {r['grade']}"; self.detail.text=f"Total: {r['total']:g}/{r['maximum']}  |  {'PASS' if r['passed'] else 'FAIL'}"; self.status.text='Result calculated successfully.'
        for n,m,p in r['rows']: self.breakdown.add_widget(label(f"{n}: {m:g}/100  |  {'PASS' if p else 'FAIL'}"))
    def export(self,*_):
        try:
            r=self.get_result(); path=Path(self.user_data_dir)/f"result-{datetime.now():%Y%m%d-%H%M%S-%f}.csv"
            def safe(s): return "'"+s if s.lstrip().startswith(('=','+','-','@')) or s.startswith(('\t','\r','\n')) else s
            with path.open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f); w.writerow(['Student',safe(self.student_name.text),'Roll',safe(self.roll.text)]); w.writerow(['Subject','Marks','Status']); w.writerows((safe(n),m,'PASS' if p else 'FAIL') for n,m,p in r['rows']); w.writerow(['Percentage',r['percentage'],'Grade',r['grade']])
            self.status.text=f'Saved: {path}'
        except (ValueError,OSError) as e: self.status.text=str(e)
    def reset(self,*_):
        self.student_name.text=self.roll.text=''; self.subjects.clear_widgets(); self.rows=[]
        for n in ['English','Mathematics','Science']: self.add_subject(n)
        self.result.text='Enter marks to begin'; self.detail.text='Total | Grade | Status'; self.breakdown.clear_widgets(); self.status.text=''
if __name__=='__main__': GradeApp().run()

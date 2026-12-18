from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.spinner import Spinner
from pdf_logic import page_count, merge

class PDFStudio(App):
    def build(self):
        self.title = 'PDF Studio'
        Window.clearcolor = (.045,.075,.13,1)
        self.paths = []
        root = BoxLayout(orientation='vertical', padding=12, spacing=8)
        root.add_widget(Label(text='PDF STUDIO | Merge workspace', size_hint_y=None,height=48,font_size=22))
        self.chooser = FileChooserListView(path=str(Path.home()), filters=['*.pdf','*.PDF'], multiselect=True)
        root.add_widget(self.chooser)
        self.add_button(root,'Add selected PDFs',self.add)
        self.order = Spinner(text='Select a document', values=[],size_hint_y=None,height=44)
        root.add_widget(self.order)
        row=BoxLayout(size_hint_y=None,height=44,spacing=6)
        for title,fn in [('Up',lambda: self.move(-1)),('Down',lambda: self.move(1)),('Remove',self.remove)]: self.add_button(row,title,fn)
        root.add_widget(row)
        self.output_name=TextInput(text='merged.pdf',multiline=False,size_hint_y=None,height=44)
        root.add_widget(self.output_name)
        self.add_button(root,'Merge PDFs',self.run_merge)
        self.status=Label(text='Choose PDFs to begin',size_hint_y=None,height=70)
        self.status.bind(size=lambda w,s:setattr(w,'text_size',s))
        root.add_widget(self.status)
        return root
    def add_button(self,parent,title,fn):
        b=Button(text=title,size_hint_y=None,height=44,background_normal='',background_color=(.65,.16,.23,1)); b.bind(on_release=lambda *_:fn()); parent.add_widget(b)
    def refresh(self,index=0):
        self.order.values=[f'{i+1}. {p.name} ({n} pages)' for i,(p,n) in enumerate(self.paths)]
        self.order.text=self.order.values[min(index,len(self.paths)-1)] if self.paths else 'Select a document'
        self.status.text=f'{len(self.paths)} files | {sum(n for p,n in self.paths)} pages'
    def add(self):
        errors=[]
        for s in self.chooser.selection:
            p=Path(s).resolve()
            if p not in [x[0] for x in self.paths]:
                try: self.paths.append((p,page_count(p)))
                except Exception as e: errors.append(f'{p.name}: {e}')
        self.refresh()
        if errors: self.status.text='; '.join(errors)
    def index(self):
        return self.order.values.index(self.order.text) if self.order.text in self.order.values else -1
    def move(self,d):
        i=self.index(); j=i+d
        if i>=0 and 0<=j<len(self.paths): self.paths[i],self.paths[j]=self.paths[j],self.paths[i]; self.refresh(j)
    def remove(self):
        i=self.index()
        if i>=0: self.paths.pop(i); self.refresh()
    def run_merge(self):
        try:
            name=self.output_name.text.strip()
            if not name or Path(name).name!=name or '/' in name or '\\' in name: raise ValueError('Enter a filename only')
            folder=Path(self.user_data_dir)/'exports'; folder.mkdir(parents=True,exist_ok=True)
            output=folder/name
            n=merge([p for p,_ in self.paths],output)
            self.status.text=f'Saved {n} pages: {output}'
        except Exception as e: self.status.text=str(e)

if __name__=='__main__': PDFStudio().run()

from pathlib import Path
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.checkbox import CheckBox
from kivy.uix.image import Image as Preview
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.popup import Popup
from PIL import Image, ImageOps
from image_logic import resize_image

class PixelStudio(App):
    def build(self):
        Window.clearcolor=(.055,.08,.11,1)
        root=BoxLayout(orientation='vertical',padding=16,spacing=9)
        def label(t): return Label(text=t,size_hint_y=None,height=34)
        def button(t,fn):
            b=Button(text=t,size_hint_y=None,height=46,background_normal='',background_color=(.08,.43,.53,1)); b.bind(on_release=fn); return b
        root.add_widget(label('PIXEL STUDIO  /  IMAGE RESIZER'))
        root.add_widget(button('Open image',self.choose))
        previews=BoxLayout(spacing=10)
        self.before=Preview(); self.after=Preview(); previews.add_widget(self.before); previews.add_widget(self.after); root.add_widget(previews)
        self.info=label('Original / Output'); root.add_widget(self.info)
        row=BoxLayout(size_hint_y=None,height=44,spacing=8)
        self.w=TextInput(hint_text='Width',multiline=False,input_filter='int'); self.h=TextInput(hint_text='Height',multiline=False,input_filter='int'); row.add_widget(self.w); row.add_widget(self.h); root.add_widget(row)
        row=BoxLayout(size_hint_y=None,height=42); self.keep=CheckBox(active=True,size_hint_x=.2); row.add_widget(self.keep); row.add_widget(Label(text='Maintain aspect ratio')); root.add_widget(row)
        row=BoxLayout(size_hint_y=None,height=44,spacing=8); self.percent=TextInput(hint_text='Scale %',input_filter='int',multiline=False); row.add_widget(self.percent); row.add_widget(button('Apply %',self.scale)); root.add_widget(row)
        row=BoxLayout(size_hint_y=None,height=44,spacing=8); self.fmt=Spinner(text='PNG',values=('PNG','JPG','WEBP')); self.quality=TextInput(text='90',hint_text='Quality 1-100',input_filter='int',multiline=False); row.add_widget(self.fmt); row.add_widget(self.quality); root.add_widget(row)
        root.add_widget(button('Resize and save',self.save)); self.status=label('Select an image to begin'); self.status.text_size=(None,None); root.add_widget(self.status); return root
    def choose(self,*_):
        box=BoxLayout(orientation='vertical'); chooser=FileChooserListView(path=str(Path.home()),filters=['*.png','*.jpg','*.jpeg','*.webp','*.PNG','*.JPG']); box.add_widget(chooser); b=Button(text='Open selected',size_hint_y=None,height=48); box.add_widget(b); pop=Popup(title='Choose image',content=box,size_hint=(.95,.9))
        def load(*_):
            if not chooser.selection:return
            try:
                p=chooser.selection[0]
                with Image.open(p) as im: self.original=ImageOps.exif_transpose(im).size
                self.source=p; self.w.text,self.h.text=map(str,self.original); self.before.source=p; self.after.source=''; self.info.text=f'Original: {self.original[0]} x {self.original[1]}'; pop.dismiss()
            except Exception as e:self.status.text=str(e)[:90]
        b.bind(on_release=load); pop.open()
    def scale(self,*_):
        try:
            p=int(self.percent.text); assert p>0
            self.w.text,self.h.text=[str(max(1,round(x*p/100))) for x in self.original]
        except Exception:self.status.text='Select an image and enter a positive percentage'
    def save(self,*_):
        try:
            folder=Path(self.user_data_dir)/'exports'; folder.mkdir(parents=True,exist_ok=True)
            from uuid import uuid4
            out=folder/f'{Path(self.source).stem}_{uuid4().hex[:8]}.{self.fmt.text.lower()}'
            w,h=resize_image(self.source,out,int(self.w.text),int(self.h.text),self.keep.active,int(self.quality.text)); self.after.source=str(out); self.info.text=f'{self.original[0]} x {self.original[1]}  /  {w} x {h}'; self.status.text=f'{Path(self.source).stat().st_size/1024:.1f} KB -> {out.stat().st_size/1024:.1f} KB'; print('Saved:',out)
        except Exception as e:self.status.text=str(e)[:100]
if __name__=='__main__': PixelStudio().run()

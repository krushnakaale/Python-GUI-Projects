from kivy.app import App
from kivy.lang import Builder
from kivy.utils import platform
from kivy.clock import Clock
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window
from speech_logic import prepare, counts
import threading
import queue

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: dp(20)
    spacing: dp(12)
    canvas.before:
        Color:
            rgba: .07,.08,.13,1
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: 'VOICE STUDIO'
        color: .76,.64,1,1
        font_size: '28sp'
        size_hint_y: None
        height: dp(48)
    Label:
        text: 'TEXT TO SPEECH / PROJECT 18'
        size_hint_y: None
        height: dp(24)
    TextInput:
        id: editor
        hint_text: 'Enter text to speak...'
        background_color: .16,.17,.24,1
        foreground_color: 1,1,1,1
        cursor_color: .8,.7,1,1
        padding: dp(12),dp(12)
        on_text: app.update_count(self.text)
    Label:
        id: counter
        text: '0 words | 0 characters'
        size_hint_y: None
        height: dp(24)
    Spinner:
        id: voice
        text: 'System default'
        values: ['System default']
        size_hint_y: None
        height: dp(44)
    Label:
        text: 'Speed: %d WPM' % speed.value
        size_hint_y: None
        height: dp(24)
    Slider:
        id: speed
        min: 80
        max: 300
        value: 160
        size_hint_y: None
        height: dp(36)
    Label:
        text: 'Pitch: %.1f (Android only)' % pitch.value
        size_hint_y: None
        height: dp(24)
    Slider:
        id: pitch
        min: .5
        max: 2
        step: .1
        value: 1
        size_hint_y: None
        height: dp(36)
    BoxLayout:
        size_hint_y: None
        height: dp(48)
        spacing: dp(8)
        Button:
            text: 'Speak'
            background_normal: ''
            background_color: .42,.26,.78,1
            on_release: app.speak()
        Button:
            text: 'Stop'
            on_release: app.stop_speech()
        Button:
            text: 'Copy'
            on_release: app.copy_text()
        Button:
            text: 'Clear'
            on_release: editor.text = ''
    Label:
        id: status
        text: 'Initializing speech engine...'
        text_size: self.width, None
        halign: 'center'
        size_hint_y: None
        height: dp(48)
'''
class VoiceStudio(App):
    def build(self):
        self.title = 'Voice Studio'
        self.commands = queue.Queue()
        self.ready = False
        self.voices = {}
        self.engine = None
        return Builder.load_string(KV)
    def status(self, message):
        Clock.schedule_once(lambda dt: setattr(self.root.ids.status, 'text', message))
    def update_count(self, text):
        if self.root:
            w,c = counts(text)
            self.root.ids.counter.text = f'{w} words | {c} characters'
    def on_start(self):
        if platform == 'android':
            from jnius import autoclass, PythonJavaClass, java_method
            app = self
            class Listener(PythonJavaClass):
                __javainterfaces__ = ['android/speech/tts/TextToSpeech$OnInitListener']
                __javacontext__ = 'app'
                @java_method('(I)V')
                def onInit(self, status):
                    Clock.schedule_once(lambda dt: app.android_ready(status))
            self.listener = Listener()
            self.engine = autoclass('android.speech.tts.TextToSpeech')(autoclass('org.kivy.android.PythonActivity').mActivity, self.listener)
        else:
            threading.Thread(target=self.worker, daemon=True).start()
    def android_ready(self, status):
        self.ready = status == 0
        if self.ready:
            try:
                it = self.engine.getVoices().iterator()
                while it.hasNext():
                    v = it.next()
                    if not v.isNetworkConnectionRequired(): self.voices[str(v.getName())] = v
                self.root.ids.voice.values = ['System default'] + sorted(self.voices)
            except Exception: pass
        self.status('Ready' if self.ready else 'Speech engine unavailable')
    def worker(self):
        try:
            import pyttsx3
            e = pyttsx3.init()
            self.voices = {str(v.name)+' ['+str(i)+']':v.id for i,v in enumerate(e.getProperty('voices'))}
            default = e.getProperty('voice')
            Clock.schedule_once(lambda dt: setattr(self.root.ids.voice,'values',['System default']+list(self.voices)))
            e.startLoop(False)
            self.ready = True
            self.status('Ready')
            while True:
                try:
                    cmd, args = self.commands.get(timeout=.02)
                    if cmd == 'quit': break
                    e.stop()
                    if cmd == 'speak':
                        text, rate, pitch, voice = args
                        e.setProperty('rate',rate)
                        e.setProperty('voice',self.voices.get(voice,default))
                        e.say(text)
                except queue.Empty: pass
                e.iterate()
            e.stop(); e.endLoop()
        except Exception as exc:
            self.ready = False
            self.status('Speech engine error: '+str(exc))
    def speak(self):
        if not self.ready: self.status('Speech engine not ready'); return
        ids = self.root.ids
        try: text,rate,pitch = prepare(ids.editor.text,ids.speed.value,ids.pitch.value)
        except ValueError as exc: self.status(str(exc)); return
        voice = ids.voice.text
        if platform == 'android':
            from jnius import autoclass
            if voice in self.voices: self.engine.setVoice(self.voices[voice])
            else: self.engine.setVoice(self.engine.getDefaultVoice())
            self.engine.setSpeechRate(rate/160)
            self.engine.setPitch(pitch)
            result = self.engine.speak(text,0,autoclass('android.os.Bundle')(),'voice-studio')
            self.status('Speech requested' if result == 0 else 'Speech failed')
        else:
            self.commands.put(('speak',(text,rate,pitch,voice)))
            self.status('Speech requested')
    def stop_speech(self):
        if self.ready:
            if platform == 'android': self.engine.stop()
            else: self.commands.put(('stop',None))
        self.status('Stop requested')
    def copy_text(self): Clipboard.copy(self.root.ids.editor.text)
    def on_stop(self):
        if platform == 'android' and self.engine: self.engine.stop(); self.engine.shutdown()
        else: self.commands.put(('quit',None))
if __name__ == '__main__': VoiceStudio().run()

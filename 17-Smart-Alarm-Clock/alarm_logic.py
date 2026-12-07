import json
from datetime import datetime, timedelta
from pathlib import Path
from uuid import uuid4

class Alarms:
    def __init__(self, path):
        self.path = Path(path)
        self.items = json.loads(self.path.read_text()) if self.path.exists() else []
    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix('.tmp')
        temp.write_text(json.dumps(self.items, indent=2))
        temp.replace(self.path)
    def add(self, time, label):
        time = datetime.strptime(time.strip(), '%H:%M').strftime('%H:%M')
        item = dict(id=uuid4().hex, time=time, label=label.strip() or 'Alarm', enabled=True, last='', snooze='')
        self.items.append(item); self.save(); return item
    def toggle(self, id):
        for a in self.items:
            if a['id']==id:
                a['enabled']=not a['enabled']; a['snooze']=''
        self.save()
    def delete(self, id):
        self.items=[a for a in self.items if a['id']!=id]; self.save()
    def snooze(self, id, now):
        for a in self.items:
            if a['id']==id: a['snooze']=(now+timedelta(minutes=5)).isoformat()
        self.save()
    def due(self, now):
        result=[]
        for a in self.items:
            if not a['enabled']: continue
            regular=a['time']==now.strftime('%H:%M') and a['last']!=now.date().isoformat()
            snoozed=bool(a['snooze']) and now>=datetime.fromisoformat(a['snooze'])
            if regular or snoozed:
                a['last']=now.date().isoformat(); a['snooze']=''; result.append(a)
        if result: self.save()
        return result

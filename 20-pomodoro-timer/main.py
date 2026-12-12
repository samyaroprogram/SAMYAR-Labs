import tkinter as tk
from tkinter import ttk

class Pomodoro:
    def __init__(self, root):
        self.root=root; root.title('Pomodoro Timer'); root.resizable(False,False)
        self.work=tk.IntVar(value=25); self.rest=tk.IntVar(value=5); self.remaining=1500; self.running=False; self.mode='Work'; self.job=None
        box=ttk.Frame(root,padding=22); box.pack()
        self.phase=ttk.Label(box,text='Work session',font=('Segoe UI',15)); self.phase.pack(pady=5)
        self.clock=ttk.Label(box,text='25:00',font=('Segoe UI',42,'bold')); self.clock.pack(pady=8)
        controls=ttk.Frame(box); controls.pack(pady=8)
        ttk.Button(controls,text='Start',command=self.start).pack(side='left',padx=4); ttk.Button(controls,text='Pause',command=self.pause).pack(side='left',padx=4); ttk.Button(controls,text='Reset',command=self.reset).pack(side='left',padx=4)
        settings=ttk.Frame(box); settings.pack(pady=8)
        ttk.Label(settings,text='Work min').grid(row=0,column=0); ttk.Spinbox(settings,from_=1,to=120,width=5,textvariable=self.work).grid(row=0,column=1,padx=5)
        ttk.Label(settings,text='Break min').grid(row=0,column=2); ttk.Spinbox(settings,from_=1,to=60,width=5,textvariable=self.rest).grid(row=0,column=3,padx=5)
        self.draw()
    def draw(self): self.clock.config(text=f'{self.remaining//60:02d}:{self.remaining%60:02d}'); self.phase.config(text=f'{self.mode} session')
    def start(self):
        if self.running:return
        if self.remaining<=0:self.reset()
        self.running=True; self.tick()
    def pause(self): self.running=False; self.draw()
    def reset(self):
        self.running=False
        if self.job:self.root.after_cancel(self.job); self.job=None
        self.remaining=max(1,self.work.get())*60 if self.mode=='Work' else max(1,self.rest.get())*60; self.draw()
    def tick(self):
        if not self.running:return
        if self.remaining>0:self.remaining-=1;self.draw();self.job=self.root.after(1000,self.tick)
        else:
            self.running=False;self.mode='Break' if self.mode=='Work' else 'Work';self.remaining=max(1,self.rest.get())*60 if self.mode=='Break' else max(1,self.work.get())*60;self.draw();self.root.bell()

if __name__=='__main__': Pomodoro(tk.Tk()).root.mainloop()

import tkinter as tk
from tkinter import ttk
import math

W, H = 900, 560

class PhysicsSandbox:
    def __init__(self, root):
        self.root = root; root.title('2D Physics Sandbox'); root.geometry('960x650')
        bar = ttk.Frame(root, padding=8); bar.pack(fill='x')
        ttk.Button(bar, text='Add ball', command=self.add_ball).pack(side='left')
        ttk.Button(bar, text='Clear', command=self.clear).pack(side='left', padx=8)
        ttk.Label(bar, text='Gravity').pack(side='left', padx=(20, 4))
        self.gravity = tk.DoubleVar(value=500)
        ttk.Scale(bar, from_=0, to=1200, variable=self.gravity, length=180).pack(side='left')
        self.canvas = tk.Canvas(root, bg='#101b2b', highlightthickness=0); self.canvas.pack(fill='both', expand=True, padx=8, pady=8)
        self.balls=[]; self.canvas.bind('<Button-1>', self.spawn_at); self.add_ball(); self.tick()
    def add_ball(self): self.spawn(W/2, 60, 18)
    def spawn_at(self, event): self.spawn(event.x, event.y, 12 + len(self.balls)%12)
    def spawn(self,x,y,r): self.balls.append({'x':x,'y':y,'vx':(len(self.balls)%3-1)*65.0,'vy':0.0,'r':r,'id':None})
    def clear(self): self.balls.clear(); self.canvas.delete('all')
    def tick(self):
        dt=1/60; w=max(1,self.canvas.winfo_width()); h=max(1,self.canvas.winfo_height()); g=self.gravity.get()
        for b in self.balls:
            b['vy'] += g*dt; b['x'] += b['vx']*dt; b['y'] += b['vy']*dt
            r=b['r']
            if b['x']<r: b['x']=r; b['vx']=abs(b['vx'])*.82
            if b['x']>w-r: b['x']=w-r; b['vx']=-abs(b['vx'])*.82
            if b['y']>h-r: b['y']=h-r; b['vy']=-abs(b['vy'])*.78; b['vx']*=.995
            if b['y']<r: b['y']=r; b['vy']=abs(b['vy'])*.8
        # Equal-mass, elastic-ish impulse for overlapping balls.
        for i,a in enumerate(self.balls):
            for b in self.balls[i+1:]:
                dx=b['x']-a['x']; dy=b['y']-a['y']; d=math.hypot(dx,dy); minimum=a['r']+b['r']
                if 0<d<minimum:
                    nx,ny=dx/d,dy/d; overlap=(minimum-d)/2
                    a['x']-=nx*overlap; a['y']-=ny*overlap; b['x']+=nx*overlap; b['y']+=ny*overlap
                    rel=(b['vx']-a['vx'])*nx+(b['vy']-a['vy'])*ny
                    if rel<0:
                        impulse=-rel*.88/2; a['vx']-=impulse*nx; a['vy']-=impulse*ny; b['vx']+=impulse*nx; b['vy']+=impulse*ny
        self.canvas.delete('ball')
        for b in self.balls:
            x,y,r=b['x'],b['y'],b['r']; self.canvas.create_oval(x-r,y-r,x+r,y+r,fill='#50b6e8',outline='#d7f4ff',width=2,tags='ball')
        self.root.after(16,self.tick)

if __name__=='__main__': PhysicsSandbox(tk.Tk()).root.mainloop()

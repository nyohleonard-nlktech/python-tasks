"""
╔══════════════════════════════════════════════════════════════╗
║          MISSION PONG — Full Python Tkinter Edition          ║
║          Built with Tkinter (zero external dependencies)     ║
║          By Nyoh Leonard                                     ║
╚══════════════════════════════════════════════════════════════╝

Controls:
  W / S  or  ↑ / ↓  — Move paddle
  Mouse             — Aim paddle
  ESC               — Pause / Resume
  Enter             — Confirm / Continue
"""

import tkinter as tk
import math
import random
import time

# ─────────────────────────────────────────────
#  CONSTANTS
# ─────────────────────────────────────────────
W, H         = 900, 560
FPS          = 60
FRAME_MS     = 1000 // FPS

PAD_W, PAD_H = 14, 110
BALL_R       = 8
MAX_LIVES    = 3
MAX_BALL_SPD = 25

C_BG     = "#031003"
C_GRID   = "#207413"
C_CYAN   = "#00f5ff"
C_GREEN  = "#39ff14"
C_ORANGE = "#ff6b00"
C_PINK   = "#ff0080"
C_PURPLE = "#b000ff"
C_WHITE  = "#ffffff"
C_DIM    = "#1a3040"
C_PANEL  = "#061c0a"
C_BORDER = "#103f0d"

# (sector_name, num_obstacles, ball_speed, obs_speed, score_target)
LEVELS = [
    ("BASIC FIELD",   0,  15.0, 0.0,  250),
    ("DRIFT ZONE",    2,  10.8, 1.4,  550),
    ("HAZARD FIELD",  3,  15.5, 2.0,  900),
    ("STORM SECTOR",  5,  15.2, 2.6, 1300),
    ("CRITICAL ZONE", 6,  15.2, 3.2, 1800),
    ("APEX PROTOCOL", 7,  15.0, 3.8, 2500),
]

   
# ─────────────────────────────────────────────
#  PARTICLE
# ─────────────────────────────────────────────
class Particle:
    __slots__ = ("x","y","vx","vy","life","decay","r","color")
    def __init__(self, x, y, color):
        angle      = random.uniform(0, 2*math.pi)
        speed      = random.uniform(1.5, 5.0)
        self.x     = x;  self.y  = y
        self.vx    = math.cos(angle)*speed
        self.vy    = math.sin(angle)*speed
        self.life  = 1.0
        self.decay = random.uniform(0.025, 0.055)
        self.r     = random.uniform(1.5, 3.5)
        self.color = color
    def update(self):
        self.x += self.vx;  self.y += self.vy
        self.vx *= 0.93;    self.vy *= 0.93
        self.life -= self.decay
        return self.life > 0


# ─────────────────────────────────────────────
#  OBSTACLE
# ─────────────────────────────────────────────
class Obstacle:
    def __init__(self, speed):
        self.w  = random.uniform(16, 34)
        self.h  = random.uniform(16, 34)
        self.x  = random.uniform(W*0.28+80, W*0.72-80)
        self.y  = random.uniform(20, H-20-self.h)
        side    = random.choice([-1, 1])
        self.vx = random.uniform(0.5, 1.0)*speed*side
        self.vy = random.uniform(0.5, 1.0)*speed*random.choice([-1,1])
        self.color = random.choice([C_PINK, C_PURPLE, C_ORANGE])
        self.pulse = random.uniform(0, 2*math.pi)
    def update(self):
        self.x += self.vx;  self.y += self.vy
        self.pulse += 0.06
        if self.x < 55 or self.x+self.w > W-55: self.vx *= -1
        if self.y < 0  or self.y+self.h > H:    self.vy *= -1
    def rect(self):
        return (self.x, self.y, self.x+self.w, self.y+self.h)


# ─────────────────────────────────────────────
#  GAME
# ─────────────────────────────────────────────
class MissionPong:

    def __init__(self, root):
        self.root   = root
        self.canvas = tk.Canvas(root, width=W, height=H,
                                bg=C_BG, highlightthickness=0, cursor="none")
        self.canvas.pack()

        self.fn_title = ("Courier", 32, "bold")
        self.fn_mid   = ("Courier", 18, "bold")
        self.fn_small = ("Courier", 11, "bold")
        self.fn_tiny  = ("Courier",  9)
        self.fn_hud   = ("Courier", 14, "bold")
        self.fn_score = ("Courier", 22, "bold")

        self.screen      = "entry"
        self.player_name = "AGENT"
        self.score = 0;  self.lives = MAX_LIVES
        self.level = 1;  self.rally = 0
        self.particles  = []
        self.obstacles  = []
        self.respawn_timer = 0

        self.pad_y = H//2 - PAD_H//2
        self.ai_y  = H//2 - PAD_H//2
        self.ball_x = W//2;  self.ball_y = H//2
        self.ball_vx = 0.0;  self.ball_vy = 0.0
        self.ball_trail = []
        self.mouse_y    = H//2

        self.keys  = set()
        self.stars = [(random.randint(0,W), random.randint(0,H),
                       random.uniform(0.3,1.0)) for _ in range(60)]

        self._build_entry_ui()

        root.bind("<KeyPress>",   self._key_down)
        root.bind("<KeyRelease>", self._key_up)
        self.canvas.bind("<Motion>", self._mouse_move)

        self._last = time.perf_counter()
        self.root.after(FRAME_MS, self._loop)

    # ── Entry UI
    def _build_entry_ui(self):
        self.entry_frame = tk.Frame(self.root, bg=C_PANEL,
                                    highlightthickness=1,
                                    highlightbackground=C_CYAN)
        tk.Label(self.entry_frame, text="▸ AGENT IDENTIFICATION ◂",
                 bg=C_PANEL, fg=C_ORANGE,
                 font=("Courier",10,"bold")).pack(pady=(18,4))
        tk.Label(self.entry_frame, text="MISSION PONG",
                 bg=C_PANEL, fg=C_CYAN,
                 font=("Courier",28,"bold")).pack()
        tk.Label(self.entry_frame,
                 text="Obstacles · AI Opponent · 6 Sectors · Full Mission",
                 bg=C_PANEL, fg=C_DIM,
                 font=("Courier",9)).pack(pady=(4,18))
        tk.Label(self.entry_frame, text="ENTER YOUR CALLSIGN:",
                 bg=C_PANEL, fg=C_CYAN,
                 font=("Courier",11,"bold")).pack()
        self.name_var   = tk.StringVar()
        self.name_entry = tk.Entry(
            self.entry_frame, textvariable=self.name_var,
            bg="#010a14", fg=C_GREEN, insertbackground=C_GREEN,
            font=("Courier",16,"bold"), width=14, justify="center",
            bd=0, highlightthickness=1,
            highlightcolor=C_GREEN, highlightbackground=C_CYAN)
        self.name_entry.pack(pady=10, ipady=6)
        self.name_entry.bind("<Return>", lambda e: self._start_game())
        self.name_entry.focus_set()
        tk.Button(
            self.entry_frame, text="▶  LAUNCH MISSION",
            command=self._start_game,
            bg=C_BG, fg=C_GREEN,
            activebackground=C_GREEN, activeforeground=C_BG,
            font=("Courier",11,"bold"),
            bd=0, padx=20, pady=8, cursor="hand2",
            highlightthickness=1, highlightbackground=C_GREEN
        ).pack(pady=(6,10))
        tk.Label(self.entry_frame,
                 text="W/S or ↑/↓ — Move   |   Mouse — Aim   |   ESC — Pause",
                 bg=C_PANEL, fg="#1a4a5a",
                 font=("Courier",8)).pack(pady=(0,14))
        self.entry_frame.place(relx=0.5, rely=0.5, anchor="center")

    # ── Game init
    def _start_game(self):
        nm = self.name_var.get().strip().upper()
        self.player_name = nm if nm else "AGENT"
        self.entry_frame.place_forget()
        self.score = 0; self.lives = MAX_LIVES
        self.level = 1; self.rally = 0
        self.screen = "game"
        self._init_round()

    def _init_round(self):
        lv = LEVELS[min(self.level-1, len(LEVELS)-1)]
        self.ball_trail = []; self.particles = []
        self.pad_y = H//2 - PAD_H//2
        self.ai_y  = H//2 - PAD_H//2
        self.respawn_timer = 0
        self._launch_ball(lv[2])
        self.obstacles = [Obstacle(lv[3]) for _ in range(lv[1])]

    def _launch_ball(self, speed=None):
        if speed is None:
            speed = LEVELS[min(self.level-1, len(LEVELS)-1)][2]
        angle = math.radians(random.uniform(-35, 35))
        sign  = random.choice([-1, 1])
        self.ball_x = W/2;  self.ball_y = H/2
        self.ball_vx = speed*math.cos(angle)*sign
        self.ball_vy = speed*math.sin(angle)
        self.ball_trail = []

    def _restart(self):
        self.score = 0; self.lives = MAX_LIVES
        self.level = 1; self.rally = 0
        self.screen = "game"
        self._init_round()

    # ── Input
    def _key_down(self, e):
        self.keys.add(e.keysym)
        k = e.keysym
        if k == "Escape":
            if self.screen == "game":  self.screen = "pause"
            elif self.screen == "pause": self.screen = "game"
        if k == "Return":
            if self.screen in ("dead","win"): self._restart()
            if self.screen == "level":        self._next_level()

    def _key_up(self, e):
        self.keys.discard(e.keysym)

    def _mouse_move(self, e):
        self.mouse_y = e.y

    # ── Loop
    def _loop(self):
        if self.screen == "game":
            self._update()
        self._render()
        self.root.after(FRAME_MS, self._loop)

    # ── Update
    def _update(self):
        lv = LEVELS[min(self.level-1, len(LEVELS)-1)]
        _, _, ball_spd, obs_spd, score_target = lv

        if self.respawn_timer > 0:
            self.respawn_timer -= 1
            self.particles = [p for p in self.particles if p.update()]
            return

        # Player paddle
        spd = 8
        if "w" in self.keys or "W" in self.keys or "Up" in self.keys:
            self.pad_y = max(0, self.pad_y - spd)
        if "s" in self.keys or "S" in self.keys or "Down" in self.keys:
            self.pad_y = min(H-PAD_H, self.pad_y + spd)
        diff = (self.mouse_y - PAD_H/2) - self.pad_y
        if abs(diff) > 2: self.pad_y += diff * 0.20
        self.pad_y = max(0, min(H-PAD_H, self.pad_y))

        # AI paddle
        lag = 0.058 + self.level*0.004
        if self.ball_vx > 0:
            target = self.ball_y - PAD_H/2 + random.uniform(-4,4)
            self.ai_y += (target - self.ai_y)*lag
        self.ai_y = max(0, min(H-PAD_H, self.ai_y))

        # Ball trail + move
        self.ball_trail.append((self.ball_x, self.ball_y))
        if len(self.ball_trail) > 12: self.ball_trail.pop(0)
        self.ball_x += self.ball_vx
        self.ball_y += self.ball_vy

        # Wall bounce
        if self.ball_y - BALL_R <= 0:
            self.ball_y = BALL_R; self.ball_vy = abs(self.ball_vy)
            self._sparks(self.ball_x, 0, C_CYAN, 5)
        if self.ball_y + BALL_R >= H:
            self.ball_y = H-BALL_R; self.ball_vy = -abs(self.ball_vy)
            self._sparks(self.ball_x, H, C_CYAN, 5)

        # Player paddle hit
        px1, py1 = 30, self.pad_y
        px2, py2 = 30+PAD_W, self.pad_y+PAD_H
        if (self.ball_vx < 0 and
                px1 <= self.ball_x-BALL_R <= px2 and
                py1 <= self.ball_y <= py2):
            rel  = (self.ball_y-(py1+PAD_H/2))/(PAD_H/2)
            ang  = math.radians(rel*60)
            spd2 = min(self._bspeed()+0.18, MAX_BALL_SPD)
            self.ball_vx = spd2*math.cos(ang)
            self.ball_vy = spd2*math.sin(ang)
            self.ball_x  = px2+BALL_R
            self.rally  += 1
            self.score  += 10 + self.rally*3
            self._sparks(self.ball_x, self.ball_y, C_GREEN, 10)

        # AI paddle hit
        ax1, ax2 = W-30-PAD_W, W-30
        ay1, ay2 = self.ai_y, self.ai_y+PAD_H
        if (self.ball_vx > 0 and
                ax1 <= self.ball_x+BALL_R <= ax2 and
                ay1 <= self.ball_y <= ay2):
            rel  = (self.ball_y-(ay1+PAD_H/2))/(PAD_H/2)
            ang  = math.radians(rel*55)
            spd2 = min(self._bspeed()+0.05, MAX_BALL_SPD)
            self.ball_vx = -spd2*math.cos(ang)
            self.ball_vy = spd2*math.sin(ang)
            self.ball_x  = ax1-BALL_R
            self._sparks(self.ball_x, self.ball_y, C_ORANGE, 8)

        # Obstacle collisions
        for obs in self.obstacles:
            obs.update()
            ox1,oy1,ox2,oy2 = obs.rect()
            bx,by = self.ball_x, self.ball_y
            if bx+BALL_R>ox1 and bx-BALL_R<ox2 and by+BALL_R>oy1 and by-BALL_R<oy2:
                sides = [abs(bx+BALL_R-ox1), abs(bx-BALL_R-ox2),
                         abs(by+BALL_R-oy1), abs(by-BALL_R-oy2)]
                m = min(sides)
                if sides.index(m) < 2: self.ball_vx *= -1
                else:                  self.ball_vy *= -1
                self.score += 5
                self._sparks(bx, by, obs.color, 12)

        # Ball out left (player missed)
        if self.ball_x+BALL_R < 0:
            self.rally = 0; self.lives -= 1
            self._sparks(0, self.ball_y, C_PINK, 25)
            if self.lives <= 0:
                self.screen = "dead"; return
            self.ball_vx = 0; self.ball_vy = 0
            self.respawn_timer = FPS
            self.root.after(FPS*FRAME_MS, lambda: self._launch_ball())

        # Ball out right (AI missed)
        if self.ball_x-BALL_R > W:
            self.rally = 0; self.score += 60
            self._sparks(W, self.ball_y, C_GREEN, 25)
            self._launch_ball()

        # Level advance
        if self.score >= score_target:
            self.screen = "win" if self.level >= len(LEVELS) else "level"

        # Particles
        self.particles = [p for p in self.particles if p.update()]

    def _bspeed(self):
        return math.hypot(self.ball_vx, self.ball_vy)

    def _sparks(self, x, y, color, n):
        for _ in range(n):
            self.particles.append(Particle(x, y, color))

    def _next_level(self):
        self.level += 1; self.screen = "game"
        self._init_round()

    # ─────────────────────────────────────────
    #  RENDER
    # ─────────────────────────────────────────
    def _render(self):
        c = self.canvas; c.delete("all")
        self._bg()
        if self.screen == "entry":
            pass  # Tkinter widgets handle entry screen
        elif self.screen in ("game","pause","level","dead","win"):
            self._draw_game()
            if self.screen == "pause": self._panel("⏸  PAUSED", C_CYAN,
                [("GAME SUSPENDED", C_CYAN),(f"SCORE: {self.score:05d}", C_WHITE)],
                "[ ESC ] RESUME  |  [ ENTER ] RESTART")
            elif self.screen == "level":
                nxt = min(self.level+1, len(LEVELS))
                self._panel(f"✔  SECTOR {self.level} CLEARED", C_GREEN,
                    [(f"ADVANCING TO SECTOR {nxt}", C_CYAN),
                     (LEVELS[nxt-1][0], C_ORANGE),
                     (f"SCORE: {self.score:05d}", C_WHITE)],
                    "[ ENTER ] — CONTINUE MISSION")
            elif self.screen == "dead":
                self._panel("✖  MISSION FAILED", C_PINK,
                    [(f"AGENT: {self.player_name}", C_CYAN),
                     (f"FINAL SCORE: {self.score:05d}", C_WHITE),
                     (f"REACHED SECTOR {self.level}", C_ORANGE)],
                    "[ ENTER ] — RETRY")
            elif self.screen == "win":
                self._panel("★  MISSION COMPLETE", C_GREEN,
                    [(f"AGENT: {self.player_name}", C_CYAN),
                     (f"FINAL SCORE: {self.score:05d}", C_WHITE),
                     ("ALL SECTORS CLEARED", C_GREEN)],
                    "[ ENTER ] — PLAY AGAIN")

    def _bg(self):
        c = self.canvas
        for sx,sy,a in self.stars:
            b = int(a*80)
            b = min(b,255)
            col = f"#{b:02x}{b:02x}{min(b+30,255):02x}"
            c.create_oval(sx-1,sy-1,sx+1,sy+1, fill=col, outline="")
        for gx in range(0,W,50):
            c.create_line(gx,0,gx,H, fill=C_GRID, width=1)
        for gy in range(0,H,50):
            c.create_line(0,gy,W,gy, fill=C_GRID, width=1)
        for gy in range(0,H,24):
            c.create_line(W//2,gy,W//2,gy+12, fill="#0d2535", width=1)
        for bx,by,dx,dy in [(6,6,1,1),(W-6,6,-1,1),(6,H-6,1,-1),(W-6,H-6,-1,-1)]:
            sz=22
            c.create_line(bx,by,bx+dx*sz,by, fill=C_CYAN, width=1)
            c.create_line(bx,by,bx,by+dy*sz, fill=C_CYAN, width=1)

    def _draw_game(self):
        c = self.canvas
        lv = LEVELS[min(self.level-1, len(LEVELS)-1)]
        lv_name, _, _, _, score_target = lv

        # HUD top bar
        c.create_rectangle(0,0,W,44, fill="#020b14", outline=C_BORDER)
        c.create_line(0,44,W,44, fill=C_BORDER, width=1)
        c.create_text(16,10, text="AGENT", anchor="nw", fill=C_CYAN, font=self.fn_tiny)
        c.create_text(16,22, text=self.player_name[:12], anchor="nw",
                      fill=C_GREEN, font=self.fn_hud)
        c.create_text(W//2,8, text=f"MISSION  0{self.level}", anchor="n",
                      fill=C_ORANGE, font=self.fn_tiny)
        c.create_text(W//2,18, text=f"{self.score:05d}", anchor="n",
                      fill=C_WHITE, font=self.fn_score)
        c.create_text(W-14,10, text="SHIELDS", anchor="ne",
                      fill=C_CYAN, font=self.fn_tiny)
        for i in range(MAX_LIVES):
            cx = W-14-i*20; cy=30
            alive = i < self.lives
            col = C_PINK if alive else "#2a0a18"
            out = C_PINK if alive else "#3a0a1e"
            c.create_oval(cx-7,cy-7,cx+7,cy+7, fill=col, outline=out, width=1)

        # Progress bar bottom
        prev_t = LEVELS[self.level-2][4] if self.level > 1 else 0
        prog   = min((self.score-prev_t)/max(score_target-prev_t,1), 1.0)
        bw     = W-40
        c.create_rectangle(20,H-14,20+bw,H-6, fill="#020b14", outline=C_BORDER)
        if prog > 0:
            c.create_rectangle(20,H-14,20+int(bw*prog),H-6, fill=C_CYAN, outline="")
        c.create_text(W//2,H-24, text=f"SECTOR {self.level} · {lv_name}",
                      anchor="s", fill="#1a4a5a", font=self.fn_tiny)

        # Particles
        for p in self.particles:
            r = max(1, p.r*p.life)
            c.create_oval(p.x-r,p.y-r,p.x+r,p.y+r, fill=p.color, outline="")

        # Ball trail
        for i,(tx,ty) in enumerate(self.ball_trail):
            af = (i+1)/max(len(self.ball_trail),1)
            r  = max(1, BALL_R*af*0.6)
            sh = min(int(af*180), 255)
            col = f"#00{sh:02x}{sh:02x}"
            c.create_oval(tx-r,ty-r,tx+r,ty+r, fill=col, outline="")

        # Ball
        if self.respawn_timer == 0 or self.screen != "game":
            bx,by = self.ball_x, self.ball_y
            c.create_oval(bx-BALL_R-4,by-BALL_R-4,bx+BALL_R+4,by+BALL_R+4,
                          fill="", outline="#003a40", width=2)
            c.create_oval(bx-BALL_R,by-BALL_R,bx+BALL_R,by+BALL_R,
                          fill=C_WHITE, outline=C_CYAN, width=1)

        # Player paddle
        self._paddle(30, self.pad_y, C_CYAN, C_GREEN)
        # AI paddle
        self._paddle(W-30-PAD_W, self.ai_y, C_ORANGE, C_PINK)

        # Obstacles
        for obs in self.obstacles:
            ox,oy,ow,oh = obs.x, obs.y, obs.w, obs.h
            c.create_rectangle(ox-3,oy-3,ox+ow+3,oy+oh+3,
                                fill="", outline=obs.color, width=2)
            c.create_rectangle(ox,oy,ox+ow,oy+oh,
                                fill=obs.color, outline=C_WHITE, width=1)
            cx2,cy2 = ox+ow/2, oy+oh/2
            c.create_line(cx2-4,cy2,cx2+4,cy2, fill="#aaaaaa", width=1)
            c.create_line(cx2,cy2-4,cx2,cy2+4, fill="#aaaaaa", width=1)

    def _paddle(self, x, y, ca, cb):
        c = self.canvas
        c.create_rectangle(x-3,y-3,x+PAD_W+3,y+PAD_H+3,
                            fill="", outline=ca, width=3)
        c.create_rectangle(x,y,x+PAD_W,y+PAD_H, fill=cb, outline=ca, width=1)
        mx = x+PAD_W//2
        c.create_line(mx,y+6,mx,y+PAD_H-6, fill="#888888", width=2)
        c.create_rectangle(x,y,x+PAD_W,y+5, fill=ca, outline="")
        c.create_rectangle(x,y+PAD_H-5,x+PAD_W,y+PAD_H, fill=ca, outline="")

    def _panel(self, title, color, lines, hint):
        c = self.canvas
        pw,ph = 440,290
        px,py = (W-pw)//2, (H-ph)//2
        c.create_rectangle(0,0,W,H, fill="#030810")
        c.create_rectangle(px-4,py-4,px+pw+4,py+ph+4,
                            fill="", outline=color, width=3)
        c.create_rectangle(px,py,px+pw,py+ph, fill="#020c18", outline=color, width=2)
        c.create_rectangle(px,py,px+pw,py+38, fill=C_PANEL, outline="")
        c.create_line(px,py+38,px+pw,py+38, fill=color, width=1)
        c.create_text(px+pw//2,py+19, text=title, anchor="center",
                      fill=color, font=self.fn_mid)
        for i,(txt,col) in enumerate(lines):
            c.create_text(px+pw//2, py+72+i*38, text=txt, anchor="center",
                          fill=col, font=self.fn_small)
        c.create_text(px+pw//2,py+ph-20, text=hint, anchor="center",
                      fill="#1a4a5a", font=self.fn_tiny)


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
def main():
    root = tk.Tk()
    root.title("MISSION PONG — Python Nyoh Leonard K")
    root.configure(bg=C_BG)
    root.resizable(False, False)
    root.update_idletasks()
    xo = (root.winfo_screenwidth()  - W) // 2
    yo = (root.winfo_screenheight() - H) // 2
    root.geometry(f"{W}x{H}+{xo}+{yo}")
    MissionPong(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    
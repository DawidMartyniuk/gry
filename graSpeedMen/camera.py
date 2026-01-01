#from cmath import rect
import math as match


class Camera: 
    def __init__(self, screen_size, world_size, deadzone_frac=0.3, smoothing=5.0):
        self.sw, self.sh = screen_size
        self.ww, self.wh = world_size
        dz_w, dz_h =  self.sw * deadzone_frac, self.sh * deadzone_frac
        self.deadzone = ( self.sw - dz_w) /2 , (self.sh - dz_h) /2, dz_w, dz_h
        self.smoothing = smoothing

        self.x = ( self.ww - self.sw ) / 2
        self.y = ( self.wh - self.sh ) / 2

        self.min_x = min(0, self.ww - self.sw)
        self.max_x = max(0, self.ww - self.sw)
        self.min_y = min(0, self.wh - self.sh)
        self.max_y = max(0, self.wh - self.sh)
        

        self.x = max(min(self.x, self.max_x), self.min_x)
        self.y = max(min(self.y, self.max_y), self.min_y)
        
    def update(self, player_pos, dt):
        px, py = player_pos #pozycja postacji
        dz_x, dz_y, dz_w, dz_h = self.deadzone
        # pozycja gracza względem kamery (współrzędne ekranowe)
        px_screen = px - self.x
        py_screen = py - self.y

        target_x = self.x
        target_y = self.y

        #deadzone x
        if px_screen <dz_x:
            target_x = px - dz_x
        elif px_screen > dz_x + dz_w:
            target_x = px - (dz_x + dz_w)
        #deadzone y
        if py_screen < dz_y:
            target_y = py - dz_y
        elif py_screen > dz_y + dz_h:
            target_y = py - (dz_y + dz_h)
         # płynny ruch (smoothing)
        t = 1 - match.exp(-self.smoothing * dt) if dt > 0 else 1
        self.x += (target_x - self.x) * t
        self.y += (target_y - self.y) * t

        # ograniczenia kamery do rozmiarów świata (obsługa world < screen)
        self.x = max(min(self.x, self.max_x), self.min_x)
        self.y = max(min(self.y, self.max_y), self.min_y)

    def apply(self,  word_pos):
        wx, wy = word_pos
        return (wx - self.x, wy - self.y)
        
    def apply_rect(self, rect):
        return rect.move(-int(self.x), -int(self.y))
            
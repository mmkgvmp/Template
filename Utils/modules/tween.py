import math

class Ease:
    @staticmethod
    def linear(t): return t
    def out_quad(t): return t*t
    
    def out_elastic(t):
        c4 = (2 * math.pi) / 3
        
        if t == 0:   return 0
        elif t == 1: return 1
        else: return    math.pow(2, -10*t) * math.sin((t*10 - 0.75) * c4)+1
    
    def out_back(t):
        c1 = 1.70158
        c3 = c1 + 1

        return 1 + c3 * math.pow(t - 1, 3) + c1 * math.pow(t - 1, 2);    
            
class Tween:
    def __init__(self, target, attr, end_val, duration):
        self._target = target
        self._attr = attr
        self._start_val = self._get_val()
        self._end_val = end_val
        self._elapsed = 0
        self._duration = duration
        self._ease_fn = Ease.linear
        self._onCompleteCB = None
        self._paused = False
        
    def _get_val(self):
        if isinstance(self._target, dict):
            return self._target[self._attr]    
        return getattr(self._target, self._attr)
    
    def _set_val(self, value):
        if isinstance(self._target, dict):
            self._target[self._attr] = value    
        else:
            setattr(self._target, self._attr, value)
    
    def pause(self): self._paused = True
    def resume(self): self._paused = False
    
    def onComplete(self, action):
        self._onCompleteCB = action
        return self
    
    def ease(self, easingFn):
        self._ease_fn = easingFn
        return self
        
    def update(self, dt):
        if self._paused: return False
        
        self._elapsed += dt 
        t = min(self._elapsed/self._duration, 1)
        eased = self._ease_fn(t)
        
        current_val = self._start_val + (self._end_val - self._start_val) * eased
        self._set_val(current_val)
        
        if t >= 1:
            if self._onCompleteCB:
                self._onCompleteCB()
            return True
        return False
                
class TweenManager:
    def __init__(self):
        self.tweens : list[Tween] = []
        
    def to(self, target, attr, end_val, duration):
        tween = Tween(target, attr, end_val, duration)
        self.tweens.append(tween)
        return tween
    
    def update(self, dt):
        for i in range(len(self.tweens)-1, -1, -1):
            if self.tweens[i].update(dt):
                self.tweens.pop(i)
        
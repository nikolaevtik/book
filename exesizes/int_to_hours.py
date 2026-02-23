class TimeDuration:
    def __init__(self, seconds):
        self.seconds = seconds
    
    def __divmod__(self, other):
        minutes, seconds = divmod(self.seconds, 60)
        hours, minutes = divmod(minutes, 60)
        days, hours = divmod(hours, 24)
        
        if isinstance(other, int):
            # Делим duration на число
            return (TimeDuration(self.seconds // other), 
                    TimeDuration(self.seconds % other))
        else:
            # Делим duration на другой duration
            return (self.seconds // other.seconds, 
                    self.seconds % other.seconds)
    
    def __repr__(self):
        return f"TimeDuration({self.seconds}s)"

t = TimeDuration(3665)  # 1 час 1 минута 5 секунд
quotient, remainder = divmod(t, 2)
print(quotient, remainder)  # TimeDuration(1832s) TimeDuration(1s)
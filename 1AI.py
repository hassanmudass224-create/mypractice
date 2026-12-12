# good morning ,good afternoon, good evening
import time
time=time.strftime('%H:%M %p')
print(time)
goodmorning_start="5:00 AM"
goodmorning_end="12:00 PM"
goodafternoon_start="13:01 PM"
goodafternoon_end="18:00 PM"
goodevening_start="18:00 PM"
goodevening_end="21:00 PM"
goodnight_start="21:00 PM"
goodnight_end="24:00 AM"

if goodmorning_start <= time < goodmorning_end and goodmorning_start=="AM":
    print("Good Morning Sir!")
elif goodafternoon_start <= time < goodafternoon_end:
    print("Good Afternoon Sir!")
elif goodevening_start <= time < goodevening_end:
    print("Good Evening Sir!")
elif goodnight_start <= time < goodnight_end:
    print("Good Night Sir!")
else:
    print("Sir Please take rest your healt is important than work!")                   

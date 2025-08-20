import time
t = time.ctime()
timestamps = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))


if(hour>12 and hour<17):
    print(" Good afternoon your current time is ",t)
elif(hour>17 and hour<21):
    print(" Good evening  your current time is ",t)
elif(hour>5 and hour<12):
    print(" Good morning  your current time is ",t)
else:
    print(" it is past midnight ")
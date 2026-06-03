hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
duration = int(input("Event duration (minutes): "))

# Write your code here.

event_end_mins = duration + mins
new_hour = hour
time_invalid = True

while time_invalid:
    if event_end_mins >= 60:
        if new_hour > 23:
            new_hour = 0
        event_end_mins -= 60
        new_hour += 1
    else:
        time_invalid = False
        print(f"This event will end at {new_hour} : {event_end_mins}")




print( 1 // 2 *3)
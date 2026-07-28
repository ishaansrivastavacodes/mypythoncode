#Ask for color ("red", "yellow", "green"). Print "STOP", "SLOW", or "GO". If invalid, print "Signal Broken!".
color = input("Enter color: ").strip().lower()

if color == "red":
    print("STOP")
elif color == "yellow":
    print("SLOW")
elif color == "green":
    print("GO")
else:
    print("Signal Broken!")

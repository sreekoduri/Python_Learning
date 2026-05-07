import pywhatkit

pywhatkit.sendwhatmsg(
    "+91xxxxxxxxxx",
    "Hello from Python!",
    19,
    30,
    wait_time=20,
    tab_close=True,
    close_time=5
)

print("Message scheduled successfully!")
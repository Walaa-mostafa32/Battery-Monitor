import psutil
import time
from winotify import Notification

notified = False 
#  اللوب هنا هتفضل شغالة باستمرار لحد ما اليوزر يوقفها
while True:
    battery = psutil.sensors_battery()

    percent = battery.percent
    plugged = battery.power_plugged

    print(f"Battery:{percent}% | charger: {plugged}")

    if percent <= 30 and not plugged:

        if not notified:
            notification = Notification(
                app_id = "Battery Monitor",
                title = "Battery Low",
                msg = f"{percent}% Battery remaining!"
            )

            notification.show()
            notified = True

    else:
        notified = False

    time.sleep(60)


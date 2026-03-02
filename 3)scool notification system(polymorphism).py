#3)SCHOOL NOTIFICATION SYSTEM(POLYMORPHISM)
class notification:
    def send_message(self):
        pass
class emailnotification(notification):
    def send_message(self):
        print("Message sent via Email.")
class smsnotification(notification):
    def send_message(self):
       print("Notification sent via SMS.")
class Appnotification(notification):
    def send_message(self):
        print("Notifiction sent via Mobile App.")
notifications=[emailnotification(),smsnotification(),Appnotification()]
for n in notifications:
    n.send_message()
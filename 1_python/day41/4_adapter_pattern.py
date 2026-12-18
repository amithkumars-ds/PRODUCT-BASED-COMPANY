"""
Imagine your application expects every notification provider to have this interface:
class NotificationService:    
    def send(self, message):        
        pass


But an external SMS library exposes:
class ThirdPartySMS:    
    def send_sms(self, phone_number, text):        
        print(f"SMS sent to {phone_number}: {text}")

You cannot directly substitute one for the other.

So, we introduce an adapter
"""
class NotificationService:
    def send(self, message):
        pass

class ThirdPartySMS:
    def send_sms(self, phone_number, text):
        print(f"SMS sent to {phone_number}: {text}")

class SMSAdapter:
    def __init__(self, sms_service, phone_number):
        self.sms_service = sms_service
        self.phone_number = phone_number

    def send(self, message):
        self.sms_service.send_sms(self.phone_number, message)


if __name__ == "__main__":
    sms = ThirdPartySMS()
    adapter = SMSAdapter(sms, "+911234567890")
    adapter.send("Your order has shipped!")

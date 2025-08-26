from twilio.rest import Client
import os

# Use environment variables instead of hardcoding
account_sid = os.getenv('TWILIO_ACCOUNT_SID', 'YOUR_ACCOUNT_SID_HERE')
auth_token = os.getenv('TWILIO_AUTH_TOKEN', 'YOUR_AUTH_TOKEN_HERE')

client = Client(account_sid, auth_token)

message = client.messages.create(
    to='+919370321080', 
    from_='+13343779631', 
    body='Hello I am SR.'
)

print(f"SMS sent with message SID: {message.sid}")

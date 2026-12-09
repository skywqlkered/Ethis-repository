from gcsa.google_calendar import GoogleCalendar

calendar = GoogleCalendar(
    credentials_path=r"C:\Users\User\Documents\GitHub\Ethis-repository\discord-agenda\.credentials\client_secret_896889624185-esshq4s267ano7flu6t86psb9c7v3e35.apps.googleusercontent.com.json",
    authentication_flow_host="localhost",
    authentication_flow_port=8080,
)

for event in calendar:
    print(event)
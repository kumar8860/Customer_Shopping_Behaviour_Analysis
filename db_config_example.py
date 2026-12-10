from urllib.parse import quote_plus

USERNAME = "postgres"
PASSWORD = quote_plus("YOUR_PASSWORD_HERE")
HOST = "localhost"
PORT = "5432"
DATABASE = "customer_behaviour"

CONNECTION_URL = f"postgresql+pg8000://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
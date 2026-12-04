
from api import fetch_weather
from database import init_db, save_weather, get_weather


def main():
    # Ludhiana coordinates (change if required)
    latitude = 30.9010
    longitude = 75.8573

    # Initialize database
    init_db()

    # Fetch API data
    weather = fetch_weather(latitude, longitude)

    # Save data
    record_id = save_weather(weather)

    print("\nWeather data fetched successfully!")
    print(weather)

    print("\nSaved record ID:", record_id)

    # Display database records
    print("\nStored Weather Records:")

    records = get_weather()

    for record in records:
        print(record)


if __name__ == "__main__":
    main()

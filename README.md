# Weather Report from a Public API

## Objective
Fetch weather information for any city using the free Open-Meteo public API.

## Features
- Accepts a city name from the user.
- Finds city coordinates using Open-Meteo Geocoding API.
- Fetches today's weather forecast.
- Displays maximum and minimum temperature.
- Displays chance of rain and wind speed.
- Handles unknown cities, internet errors and timeouts.

## Requirements
Install the requests library:

```bash
pip install requests
```

## How to Run

```bash
python weather_report.py
```

## Sample Output

```text
Enter city name: Hyderabad

===== WEATHER REPORT =====
City: Hyderabad
Country: India
Maximum Temperature: 30.0 °C
Minimum Temperature: 20.0 °C
Chance of Rain: 10 %
Wind Speed: 15.0 km/h
==========================
```

*Note: Sample values are illustrative. Actual weather values will vary.*

## API Used
- https://geocoding-api.open-meteo.com/
- https://api.open-meteo.com/

## Error Handling
The program handles unknown cities, connection errors, request timeouts and invalid API responses.





---

# Task 5: File Organiser Automation Script

## Objective
Automatically organise files into different folders based on their file extensions using Python.

## Features
- Organises Images, Documents, Videos, Audio and Other files.
- Uses pathlib to manage file paths.
- Provides a dry-run option to preview file movements.
- Creates a log file named organiser.log.
- Handles errors and existing files safely.

## Requirements
Python 3 (standard library only).

## How to Run

Preview file movements without moving files:

```bash
python file_organiser.py "practice_folder" --dry-run
```

Organise the files:

```bash
python file_organiser.py "practice_folder"
```

## Sample Output

```text
Would move: photo.jpg -> Images/
Would move: notes.pdf -> Documents/
Would move: video.mp4 -> Videos/
Would move: song.mp3 -> Audio/
```

## Sample Log

```text
Moved: photo.jpg -> Images
Moved: notes.pdf -> Documents
Moved: video.mp4 -> Videos
Moved: song.mp3 -> Audio
```

## Safety
Always test using a copy of a practice folder. Use the dry-run option before moving files.

## Concepts Used
- Python pathlib
- shutil
- logging
- argparse
- File handling and automation

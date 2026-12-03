# 🔋 Battery Monitor

A simple Python application that monitors your laptop's battery level and sends a Windows desktop notification when the battery drops to 30% or below while the charger is unplugged.

## Features

- Monitors battery percentage continuously.
- Detects whether the charger is connected.
- Sends a desktop notification when the battery level reaches 30% or below.
- Prevents repeated notifications while the battery remains low.
- Checks the battery status every 60 seconds.

## Technologies Used

- Python
- psutil – To retrieve battery information.
- winotify – To display Windows desktop notifications.
- time – To control the monitoring interval.

## Requirements

- Windows OS
- Python 3.x

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/Battery-Monitor.git
   ```

2. Navigate to the project folder:

   ```bash
   cd Battery-Monitor
   ```

3. Install the required libraries:

   ```bash
   pip install psutil winotify
   ```

## Usage

Run the Python script:

```bash
python battery_monitor.py
```

The program will continuously monitor your battery and notify you when the battery level is 30% or below and the charger is disconnected.

## How It Works

The application uses `psutil.sensors_battery()` to get the current battery percentage and charging status.

It checks the battery every 60 seconds and uses a notification flag to avoid sending repeated alerts.

## License

This project is open-source and available under the MIT License.

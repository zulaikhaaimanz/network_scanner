# Network Scanner

A simple network scanning tool developed using Python and Flask. The application scans a local network, identifies active devices, and displays their IP addresses and device names through a user-friendly web interface.

---

## Features

- Scan a local network for active devices
- Display active IP addresses
- Detect available device names (hostnames)
- Show the currently connected Wi-Fi network
- Display total number of active devices found
- Clean and responsive user interface

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Socket Programming
- Subprocess Module

---

## How It Works

The application sends ping requests to devices within a specified local network range. If a device responds, it is marked as active. The scanner then attempts to retrieve the device name and displays the results in a web-based dashboard.

---

## Project Structure

```
network_scanner
│
├── app.py
├── index.html
├── style.css
├── requirements.txt
└── README.md
```

---

## Installation

1. Clone the repository

```bash
git clone https://github.com/zulaikhaaimanz/network_scanner.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```

4. Open your browser and visit

```text
http://127.0.0.1:5000
```

---

## Sample Output

The application displays:

- Connected Wi-Fi Network
- Total Devices Found
- IP Address
- Device Name
- Online Status

---

## Challenges Faced

- Understanding network scanning concepts
- Detecting active devices reliably
- Retrieving device hostnames
- Designing a clean and responsive user interface

---

## Future Improvements

- MAC address detection
- Export scan results to CSV
- Faster scanning using multithreading
- Improved device identification
- Custom network range input

---

## Author

**Zulaikha Aiman**

B.Tech Computer Science Engineering  
CMR University, Bengaluru

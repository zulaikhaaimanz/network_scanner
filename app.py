from flask import Flask, render_template, request
import subprocess
import socket

app = Flask(__name__)

def scan_network():
    devices = []

    for i in range(1, 21):
        ip = f"192.168.1.{i}"

        result = subprocess.run(
            ["ping", "-n", "1", ip],
            capture_output=True,
            text=True
        )

        if "TTL=" in result.stdout:
          try:
               hostname = socket.gethostbyaddr(ip)[0]
               if hostname == ip:
                 hostname = "Unknown Device"
          except:
                hostname = "Unknown Device"
          devices.append ({
              "ip": ip,
              "hostname": hostname
        })
    return devices

def get_wifi_name():

    try:
        output = subprocess.check_output(
            "netsh wlan show interfaces",
            shell=True
        ).decode()

        for line in output.split("\n"):

            if "SSID" in line and "BSSID" not in line:

                return line.split(":")[1].strip()

    except:

        return "Unknown Network"

    return "Unknown Network"

@app.route('/', methods=['GET', 'POST'])
def home():

    devices = []

    wifi_name = get_wifi_name()

    if request.method == 'POST':
        devices = scan_network()

    return render_template(
        "index.html",
        devices=devices,
        wifi_name=wifi_name
    )

if __name__ == "__main__":
    app.run(debug=True)
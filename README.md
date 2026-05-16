# brick

A Raspberry Pi media player appliance with GPIO button control and UPS power monitoring.

## Hardware

- Raspberry Pi (any model with GPIO)
- ILI9341 or ST7789 SPI display (`fbcp-ili9341` / `st7789-python` submodules)
- UPS HAT with INA219 power monitor chip (I2C address `0x43`)
- Up to 4 momentary push buttons wired to GPIO pins

## Components

| File | Description |
|---|---|
| `start_vlc.sh` | Main launch script — plays media from `/media/`, shows `lilith.JPG` as fallback |
| `button_control.py` | GPIO button handler for VLC (play/pause, next, previous, stop) |
| `UPS_HAT_C/INA219.py` | INA219 I2C driver for bus voltage, current, and power readings |

## Setup

1. Install system packages:
   ```
   sudo apt install vlc fbi alsa-utils python3-pip
   ```
2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Enable I2C in `raspi-config` (Interface Options → I2C).

## Usage

Start the media player (plays files from a USB drive mounted at `/media/`):
```
./start_vlc.sh
```

Start the GPIO button controller (run alongside `start_vlc.sh`):
```
python button_control.py
```

Read UPS power stats:
```
python UPS_HAT_C/INA219.py
```

## Button Mapping

| Button | GPIO Pin | Action |
|--------|----------|--------|
| 1 | 5 | Play / Pause |
| 2 | 6 | Next Track |
| 3 | 16 | Previous Track |
| 4 | 24 | Stop |

# Inky Frame XKCD 1190 "Time" Display

Display XKCD 1190 "Time" comic frames sequentially on a Pimoroni Inky Frame 7.3" with Pico 2W, updating every 20 minutes.

## Overview

This project displays the XKCD 1190 "Time" webcomic (all 3,099 frames) on a Pimoroni Inky Frame 7.3" e-ink display. The images are loaded from a microSD card and update every 20 minutes, creating a slow-motion time-lapse experience. After displaying the last frame (time3099.jpg), it loops back to the first frame (time1.jpg).

## Hardware Requirements

- **Pimoroni Inky Frame 7.3"** with Pico 2W onboard
- **MicroSD card** (formatted as FAT32)
- **Power source**: USB-C, AA/AAA batteries, or LiPo battery
- JPEG files of XKCD 1190 "Time" frames (time1.jpg through time3099.jpg)

## SD Card Setup

### 1. Format the SD Card

The microSD card must be formatted as **FAT32**:

- **Windows**: Right-click the SD card in File Explorer → Format → Select FAT32
- **macOS**: Use Disk Utility → Select the SD card → Erase → Format: MS-DOS (FAT)
- **Linux**: Use `sudo mkfs.vfat -F 32 /dev/sdX1` (replace sdX1 with your SD card device)

### 2. Download and Prepare JPEG Files

1. Download all 3,099 JPEG frames of XKCD 1190 "Time"
2. Ensure files are named sequentially: `time1.jpg`, `time2.jpg`, ..., `time3099.jpg`
3. Copy all JPEG files to the **root directory** of the microSD card

**Important**: 
- File names must be exactly `time1.jpg` through `time3099.jpg` (lowercase, no leading zeros)
- All files should be in the root directory of the SD card, not in a subdirectory
- Recommended JPEG resolution: 800x480 pixels (native Inky Frame 7.3" resolution)

### 3. Insert SD Card

Insert the microSD card into the spring-loaded slot on the back of the Inky Frame.

## Software Installation

### 1. Install MicroPython Firmware

1. Download the latest **Inky Frame 7.3" Pico 2W** firmware (UF2 file) from [Pimoroni's GitHub releases](https://github.com/pimoroni/pimoroni-pico/releases)
2. Hold the **BOOTSEL** button on the Pico 2W while pressing the **RESET** button
3. The device will appear as a USB drive named "RPI-RP2"
4. Drag and drop the UF2 file onto the drive
5. The device will automatically reboot with MicroPython installed

### 2. Upload the Script

1. Install [Thonny IDE](https://thonny.org/) on your computer
2. Connect the Inky Frame to your computer via USB-C
3. Open Thonny and select "MicroPython (Raspberry Pi Pico)" as the interpreter
4. Open `main.py` from this repository
5. Save the file to the Pico as `main.py` (it will run automatically on boot)

Alternatively, you can use `rshell`, `mpremote`, or `ampy` to upload the file.

## Usage

Once `main.py` is uploaded and the SD card is inserted:

1. **Power on** the Inky Frame (or press the RESET button)
2. The script will start automatically and display the first image
3. Every **20 minutes**, the display will update to the next frame
4. After frame 3099, it will loop back to frame 1

### Status Indicators

The script prints status messages to the serial console:
- Current image being loaded
- Update interval countdown
- Errors (if SD card or images are missing)

To view status messages, connect via Thonny or use a serial monitor at 115200 baud.

### State Persistence

The current frame number is saved to `/state.txt` on the Pico's flash storage. If the device loses power, it will resume from the last displayed frame when powered back on.

## Configuration

You can modify the following constants in `main.py`:

```python
IMAGE_PREFIX = "time"           # Prefix for image filenames
IMAGE_EXTENSION = ".jpg"        # File extension
TOTAL_IMAGES = 3099             # Total number of images
UPDATE_INTERVAL = 1200          # Update interval in seconds (20 minutes)
SD_PATH = "/sd"                 # SD card mount point
```

## Troubleshooting

### SD Card Not Detected

- Ensure the SD card is formatted as FAT32
- Try reformatting the card
- Check that the card is fully inserted (spring-loaded slot)
- Clean the SD card contacts

### Images Not Displaying

- Verify files are named exactly `time1.jpg` through `time3099.jpg` (lowercase)
- Ensure files are in the root directory of the SD card, not in a subfolder
- Check file size and format (JPEG images should be 800x480 or similar)
- View the serial console for specific error messages

### Display Not Updating

- Check power source (batteries may be depleted)
- Verify the script is running (connect via Thonny to see console output)
- Ensure the device hasn't gone into an error state

## Power Considerations

The Inky Frame can be powered by:
- **USB-C**: For continuous operation
- **AA/AAA batteries**: For portable/battery operation (4× AA or AAA in the battery pack)
- **LiPo battery**: Via JST-PH connector (no onboard charging)

E-ink displays only consume power during updates, making this project very battery-efficient for the 20-minute update interval.

## About XKCD 1190 "Time"

"Time" is a webcomic by Randall Munroe that was originally published on XKCD. It consists of 3,099 frames that were released over several months in 2013, telling a story of two stick figures on a beach who embark on an epic journey.

## License

This project code is provided under the MIT License. See [LICENSE](LICENSE) for details.

XKCD 1190 "Time" comic frames are copyright Randall Munroe and licensed under CC BY-NC 2.5.

## Credits

- Comic: [XKCD 1190 "Time"](https://xkcd.com/1190/) by Randall Munroe
- Hardware: [Pimoroni Inky Frame 7.3"](https://shop.pimoroni.com/products/inky-frame-7-3)
- Inspired by the original XKCD "Time" community

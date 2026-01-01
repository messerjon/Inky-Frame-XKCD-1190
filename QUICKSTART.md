# Quick Start Guide

## What You Need

1. Pimoroni Inky Frame 7.3" with Pico 2W
2. MicroSD card (any size, formatted as FAT32)
3. 3,099 JPEG files named `time1.jpg` through `time3099.jpg`
4. USB-C cable for programming
5. Power source (USB, batteries, or LiPo)

## Step-by-Step Setup

### 1. Prepare the JPEG Files

Download all 3,099 frames of XKCD 1190 "Time" comic. The files must be:
- Named: `time1.jpg`, `time2.jpg`, ... `time3099.jpg` (lowercase, no leading zeros)
- Recommended size: 800×480 pixels (matches display resolution)
- Format: JPEG

**Where to get the images:**
- Search for "XKCD 1190 Time all frames download"
- Various fan archives host the complete collection
- Ensure you have all 3,099 frames

### 2. Prepare the SD Card

1. Format a microSD card as **FAT32**
   - Windows: Right-click in File Explorer → Format → FAT32
   - Mac: Disk Utility → Erase → MS-DOS (FAT)
   - Linux: `sudo mkfs.vfat -F 32 /dev/sdX1`

2. Copy all 3,099 JPEG files to the **root directory** of the SD card

3. Safely eject the SD card

### 3. Install MicroPython on Inky Frame

1. Download firmware from [Pimoroni GitHub](https://github.com/pimoroni/pimoroni-pico/releases)
   - Look for: "Inky Frame 7.3" Pico 2W" UF2 file

2. Put Inky Frame in bootloader mode:
   - Hold **BOOTSEL** button
   - Press and release **RESET** button
   - Release **BOOTSEL**
   - Device appears as "RPI-RP2" USB drive

3. Copy the UF2 file to the drive
   - Device will reboot automatically

### 4. Upload the Script

**Option A: Using Thonny (Recommended for beginners)**

1. Install [Thonny IDE](https://thonny.org/)
2. Connect Inky Frame via USB-C
3. In Thonny: Tools → Options → Interpreter
4. Select "MicroPython (Raspberry Pi Pico)"
5. Open `main.py` from this repository
6. Click "File" → "Save As" → "Raspberry Pi Pico"
7. Save as `main.py`

**Option B: Using command line tools**

```bash
# Using mpremote (install with: pip install mpremote)
mpremote cp main.py :main.py

# Or using rshell (install with: pip install rshell)
rshell
cp main.py /pyboard/main.py
```

### 5. Insert SD Card and Power On

1. Insert the microSD card into the slot on the back of the Inky Frame
2. Connect power (USB-C or batteries)
3. The display will show the first image
4. It will update every 20 minutes

## Monitoring Status

To see what's happening:

1. Connect via USB-C to your computer
2. Open Thonny or a serial terminal (115200 baud)
3. Press the RESET button on the Inky Frame
4. You'll see status messages like:
   ```
   XKCD 1190 Time Display Starting...
   SD card check passed
   Loading image: /sd/time1.jpg
   Successfully displayed image 1
   Next update in 1200 seconds...
   ```

## Testing

To test without waiting 20 minutes:

1. Open `main.py` in Thonny
2. Change `UPDATE_INTERVAL = 1200` to `UPDATE_INTERVAL = 30` (30 seconds)
3. Save and run
4. The display will update every 30 seconds
5. Once verified, change it back to 1200 and save

## Troubleshooting

**"SD card not found or no images"**
- Remove and reinsert SD card
- Check formatting (must be FAT32)
- Verify files are named correctly
- Ensure files are in root directory, not a subfolder

**Display shows error or nothing happens**
- Check USB power or battery charge
- View serial console in Thonny for error messages
- Verify MicroPython firmware is installed correctly

**Images look wrong or corrupted**
- Ensure JPEGs are 800×480 or similar resolution
- Try redownloading the XKCD frames
- Check that files aren't corrupted

## Next Steps

Once everything is working:
- Disconnect from computer and use battery power for portability
- The device will automatically resume from the last frame after power loss
- Enjoy the slow-motion time-lapse of XKCD 1190 "Time"!

## Need Help?

- Check the main [README.md](README.md) for detailed information
- Review error messages in the serial console
- Verify SD card and file setup carefully
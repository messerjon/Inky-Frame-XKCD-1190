"""
XKCD 1190 "Time" Display for Pimoroni Inky Frame 7.3" with Pico 2W

This script displays XKCD 1190 "Time" comic frames sequentially on an
Inky Frame 7.3" display, loading JPEG files from an SD card every 20 minutes.

Requirements:
- Pimoroni Inky Frame 7.3" with Pico 2W
- MicroSD card formatted as FAT32
- JPEG files named time1.jpg through time3099.jpg stored in /sd/ directory
"""

import os
import time
import machine
from picographics import PicoGraphics, DISPLAY_INKY_FRAME_7 as DISPLAY
from jpegdec import JPEG

# Configuration
IMAGE_PREFIX = "time"
IMAGE_EXTENSION = ".jpg"
TOTAL_IMAGES = 3099
UPDATE_INTERVAL = 1200  # 20 minutes in seconds (20 * 60)
SD_PATH = "/sd"
STATE_FILE = "/state.txt"  # Store current index in flash

class XKCDTimeDisplay:
    def __init__(self):
        """Initialize the display and JPEG decoder."""
        self.graphics = PicoGraphics(DISPLAY)
        self.jpeg = JPEG(self.graphics)
        self.current_index = self.load_state()
        
    def load_state(self):
        """Load the last displayed image index from persistent storage."""
        try:
            with open(STATE_FILE, 'r') as f:
                index = int(f.read().strip())
                if 1 <= index <= TOTAL_IMAGES:
                    print(f"Resuming from image {index}")
                    return index
        except (OSError, ValueError):
            print("No valid state found, starting from image 1")
        return 1
    
    def save_state(self, index):
        """Save the current image index to persistent storage."""
        try:
            with open(STATE_FILE, 'w') as f:
                f.write(str(index))
        except OSError as e:
            print(f"Warning: Could not save state: {e}")
    
    def get_image_path(self, index):
        """Get the full path for an image by index."""
        filename = f"{IMAGE_PREFIX}{index}{IMAGE_EXTENSION}"
        return f"{SD_PATH}/{filename}"
    
    def display_image(self, index):
        """Load and display a JPEG image from the SD card."""
        image_path = self.get_image_path(index)
        
        try:
            print(f"Loading image: {image_path}")
            
            # Clear the display
            self.graphics.set_pen(1)  # White background
            self.graphics.clear()
            
            # Open and decode the JPEG
            self.jpeg.open_file(image_path)
            self.jpeg.decode()
            
            # Update the display
            self.graphics.update()
            
            print(f"Successfully displayed image {index}")
            return True
            
        except Exception as e:
            print(f"Error displaying image {index}: {e}")
            self.display_error_message(f"Error loading {IMAGE_PREFIX}{index}{IMAGE_EXTENSION}")
            return False
    
    def display_error_message(self, message):
        """Display an error message on the screen."""
        try:
            self.graphics.set_pen(1)  # White background
            self.graphics.clear()
            self.graphics.set_pen(0)  # Black text
            self.graphics.text(message, 10, 10, scale=3)
            self.graphics.update()
        except Exception as e:
            print(f"Could not display error message: {e}")
    
    def check_sd_card(self):
        """Check if SD card is mounted and contains images."""
        try:
            # Check if SD path exists
            if SD_PATH not in os.listdir('/'):
                print(f"SD card not mounted at {SD_PATH}")
                return False
            
            # Check if at least the first image exists
            first_image = self.get_image_path(1)
            try:
                os.stat(first_image)
                print("SD card check passed")
                return True
            except OSError:
                print(f"Image not found: {first_image}")
                return False
                
        except Exception as e:
            print(f"Error checking SD card: {e}")
            return False
    
    def run(self):
        """Main loop to display images sequentially."""
        print("XKCD 1190 Time Display Starting...")
        print(f"Update interval: {UPDATE_INTERVAL} seconds ({UPDATE_INTERVAL//60} minutes)")
        
        # Check SD card
        if not self.check_sd_card():
            self.display_error_message("SD card not found or no images")
            print("Please ensure:")
            print("1. SD card is inserted and formatted as FAT32")
            print(f"2. JPEG files are in {SD_PATH}/ directory")
            print(f"3. Files are named {IMAGE_PREFIX}1{IMAGE_EXTENSION} through {IMAGE_PREFIX}{TOTAL_IMAGES}{IMAGE_EXTENSION}")
            return
        
        while True:
            try:
                # Display current image
                success = self.display_image(self.current_index)
                
                if success:
                    # Save state
                    self.save_state(self.current_index)
                    
                    # Move to next image
                    self.current_index += 1
                    if self.current_index > TOTAL_IMAGES:
                        print("Reached end of sequence, looping back to image 1")
                        self.current_index = 1
                    
                    # Sleep until next update
                    print(f"Next update in {UPDATE_INTERVAL} seconds...")
                    time.sleep(UPDATE_INTERVAL)
                else:
                    # If image failed to load, wait a bit and try next image
                    print("Skipping to next image in 10 seconds...")
                    time.sleep(10)
                    self.current_index += 1
                    if self.current_index > TOTAL_IMAGES:
                        self.current_index = 1
                        
            except KeyboardInterrupt:
                print("\nStopping display...")
                self.save_state(self.current_index)
                break
            except Exception as e:
                print(f"Unexpected error: {e}")
                time.sleep(60)  # Wait a minute before retrying

def main():
    """Entry point for the script."""
    display = XKCDTimeDisplay()
    display.run()

if __name__ == "__main__":
    main()

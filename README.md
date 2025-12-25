# Trail Cam - v1

We are excited to announce the release of **Trail Cam - v1**, a unique tool designed for educational purposes, offering a novel way to manage and secure your trail camera images. This release focuses on providing a seamless experience for users who frequently check trail cameras in areas without internet connectivity, ensuring images are securely stored and transmitted when a connection becomes available.

## Key Features

### Offline Image Handling
- **RAM Storage**: When users are in remote locations without Wi-Fi or mobile service, Trail Cam will store images temporarily in the RAM of the user's device. This ensures that all captured images are preserved until they can be safely transmitted.
- **Automatic Transmission**: Once an internet connection is detected, Trail Cam automatically sends all stored images to a specified Discord webhook. This feature ensures that you receive your images as soon as connectivity is restored, without any manual intervention.

### Secure Image Transmission
- **Discord Webhook Integration**: Users need to configure their own Discord webhook by building the application, allowing for personalized and secure image transmission. This integration enables real-time notifications and image access through Discord, a platform familiar to many users.

### Theft Deterrence
- **Instant Image Capture and Transmission**: In the unfortunate event of a trail camera theft, Trail Cam ensures that images of the potential perpetrator are captured and transmitted securely to the owner's Discord channel. This feature helps in identifying and potentially recovering stolen equipment.

## Important Usage Note

Trail Cam - v1 is designed solely for educational purposes. Users are encouraged to use this tool responsibly and ethically. The creators of Trail Cam explicitly state that they are not responsible for any consequences arising from its use, especially in situations that may infringe on privacy or local laws.

## Getting Started

To begin using Trail Cam - v1:
1. **Build the Application**: Users must compile the application themselves to input their Discord webhook URL. This customization step is essential for personalizing the image transmission process.
2. **Deploy on Device**: Once built, deploy the executable on your device to start capturing and managing your trail camera images efficiently.

## Conclusion

Trail Cam - v1 is a powerful educational tool that simplifies the management of trail camera images, especially in remote areas. By combining offline image storage with secure, automatic transmission to Discord, Trail Cam provides an innovative approach to trail camera monitoring and security. We hope you find this tool both useful and educational.

For questions, feedback, or contributions, please visit our GitHub repository's issue section. Thank you for using Trail Cam - v1!


# Discord SD Card Image Uploader

A Python command-line tool that automatically uploads all image files from a folder or drive to a Discord webhook. Perfect for clearing out SD cards by backing up images to Discord.

## Features

- Recursively scans folders/drives for image files
- Uploads images to Discord webhook
- Progress tracking with detailed status updates
- Handles Discord file size limits gracefully
- Continues processing even if individual files fail
- Can be compiled to a standalone Windows executable

## Supported Image Formats

- JPG/JPEG
- PNG
- GIF
- BMP
- WebP
- TIFF/TIF
- SVG
- ICO

## Prerequisites

- Python 3.7 or higher
- Internet connection
- A Discord webhook URL

### Getting a Discord Webhook URL

1. Open Discord and go to your server
2. Go to Server Settings → Integrations → Webhooks
3. Click "New Webhook" or select an existing webhook
4. Copy the Webhook URL

## Installation

### Option 1: Run as Python Script

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the script:
```bash
python sd_card_uploader.py -f "E:\" -w "YOUR_WEBHOOK_URL"
```

### Option 2: Build Executable (Windows)

1. Install PyInstaller (if not already installed):
```bash
pip install pyinstaller
```

2. Run the build script:
```bash
build_exe.bat
```

3. The executable will be created in the `dist` folder as `SDCardUploader.exe`

## Usage

### Basic Usage

```bash
python sd_card_uploader.py -f "E:\" -w "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
```

Or with the executable:

```bash
SDCardUploader.exe -f "E:\" -w "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
```

### Command-Line Arguments

- `-f, --folder`: Path to folder/drive to scan for images (required)
- `-w, --webhook`: Discord webhook URL (required)
- `-r, --recursive`: Recursively scan subdirectories (default: True)
- `--no-recursive`: Do not recursively scan subdirectories

### Examples

Upload all images from SD card (E: drive):
```bash
SDCardUploader.exe -f "E:\" -w "https://discord.com/api/webhooks/..."
```

Upload images from a specific folder (non-recursive):
```bash
SDCardUploader.exe -f "C:\Photos" -w "https://discord.com/api/webhooks/..." --no-recursive
```

## Important Notes

- **File Size Limit**: Discord free tier has an 8MB file size limit per file. Files larger than this will be skipped with a warning.
- **Rate Limiting**: The script includes a small delay between uploads to avoid Discord rate limiting.
- **Original Files**: This tool does NOT delete your original files. It only uploads copies to Discord.
- **Privacy**: Make sure you trust the Discord webhook URL. All files will be sent to that webhook.

## Troubleshooting

### "No image files found"
- Verify the folder path is correct
- Check that the folder contains image files with supported extensions
- Try using the full path (e.g., `E:\` instead of `E:`)

### "Network error" or "Request timed out"
- Check your internet connection
- Verify the webhook URL is correct
- Try again - Discord may be experiencing issues

### "File too large"
- Discord free tier limits files to 8MB
- Consider compressing images or using Discord Nitro (25MB limit)

### Build Issues
- Make sure Python is installed and in your PATH
- Ensure pip is up to date: `python -m pip install --upgrade pip`
- Try installing PyInstaller manually: `pip install pyinstaller`

## License

This tool is provided as-is for personal use.


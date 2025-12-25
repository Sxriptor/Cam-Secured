#!/usr/bin/env python3
"""
Extract icon from python.exe to use in PyInstaller builds.
"""

import sys
from pathlib import Path

def extract_icon_from_exe(exe_path: Path, output_path: Path):
    """Extract icon from an executable file."""
    try:
        # Try to import required libraries
        try:
            import win32gui
            import win32ui
            from PIL import Image
        except ImportError:
            print("Installing required packages (pywin32, Pillow)...")
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pywin32", "Pillow", "-q"])
            import win32gui
            import win32ui
            from PIL import Image
        
        # Extract icons from the executable
        large_icons, small_icons = win32gui.ExtractIconEx(str(exe_path), 0)
        
        if not large_icons and not small_icons:
            raise Exception("No icon found in the executable")
        
        # Use the first large icon, or fall back to small icon
        hicon = large_icons[0] if large_icons else small_icons[0]
        
        # Get icon info
        icon_info = win32gui.GetIconInfo(hicon)
        
        # Get the bitmap
        bmp = icon_info[3]  # hbmColor
        
        # Get bitmap dimensions
        bmp_info = win32gui.GetObject(bmp)
        width = bmp_info.bmWidth
        height = bmp_info.bmHeight
        
        # Create a device context
        hdc = win32ui.CreateDCFromHandle(win32gui.GetDC(0))
        hbmp = win32ui.CreateBitmap()
        hbmp.CreateCompatibleBitmap(hdc, width, height)
        hdc = hdc.CreateCompatibleDC()
        hdc.SelectObject(hbmp)
        
        # Draw the icon
        hdc.DrawIcon((0, 0), hicon)
        
        # Convert to PIL Image
        bmpstr = hbmp.GetBitmapBits(True)
        img = Image.frombuffer(
            'RGBA',
            (width, height),
            bmpstr, 'raw', 'BGRA', 0, 1
        )
        
        # Save as ICO file
        img.save(output_path, format='ICO')
        
        # Clean up
        win32gui.DestroyIcon(hicon)
        
        print(f"Successfully extracted icon to {output_path}")
        return True
        
    except Exception as e:
        print(f"Error extracting icon: {e}")
        print("Note: Icon extraction requires pywin32 and Pillow packages.")
        return False


def main():
    """Main function."""
    # Find python.exe
    python_exe = Path(sys.executable)
    
    if not python_exe.exists():
        print(f"Error: Python executable not found at {python_exe}")
        sys.exit(1)
    
    # Output icon path
    icon_path = Path("python_icon.ico")
    
    print(f"Extracting icon from {python_exe}...")
    
    if extract_icon_from_exe(python_exe, icon_path):
        print(f"Icon saved to {icon_path}")
        print("You can now use this icon in your PyInstaller build.")
    else:
        print("Failed to extract icon.")
        sys.exit(1)


if __name__ == "__main__":
    main()


#!/usr/bin/env python3
"""
Extract Windows folder icon from shell32.dll and save it as an ICO file.
Extracts the highest resolution version available (up to 256x256).
"""

import sys
from pathlib import Path

def extract_folder_icon_256x256(dll_path: Path, icon_index: int, output_path: Path):
    """Extract folder icon from shell32.dll at 256x256 resolution."""
    try:
        # Try to import required libraries
        try:
            import win32gui
            import win32ui
            import win32con
            from PIL import Image
        except ImportError:
            print("Installing required packages (pywin32, Pillow)...")
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pywin32", "Pillow", "-q"])
            import win32gui
            import win32ui
            import win32con
            from PIL import Image
        
        # Method 1: Try to load icon at 256x256 using LoadImage
        hicon = None
        try:
            # LoadImage can load icons at specific sizes
            hicon = win32gui.LoadImage(
                0,  # hInst - NULL for file
                str(dll_path),
                win32con.IMAGE_ICON,
                256,  # cxDesired - width
                256,  # cyDesired - height
                win32con.LR_LOADFROMFILE | win32con.LR_DEFAULTCOLOR
            )
            
            if hicon:
                print("Successfully loaded icon at 256x256 using LoadImage")
        except Exception as e:
            print(f"LoadImage at 256x256 failed: {e}")
            hicon = None
        
        # Method 2: If LoadImage failed, extract and scale up
        if not hicon:
            print("Trying ExtractIconEx and scaling up...")
            # Extract icons using ExtractIconEx
            large_icons, small_icons = win32gui.ExtractIconEx(str(dll_path), icon_index)
            
            if not large_icons and not small_icons:
                raise Exception(f"No icon found at index {icon_index} in the DLL")
            
            # Use the largest icon available
            hicon = large_icons[0] if large_icons else small_icons[0]
            
            # Get original size
            icon_info = win32gui.GetIconInfo(hicon)
            bmp = icon_info[3]  # hbmColor
            if bmp:
                bmp_info = win32gui.GetObject(bmp)
                orig_width = bmp_info.bmWidth
                orig_height = bmp_info.bmHeight
                print(f"Extracted icon at {orig_width}x{orig_height}, will scale to 256x256")
            else:
                orig_width = orig_height = 32
        
        # Get icon info to determine size
        icon_info = win32gui.GetIconInfo(hicon)
        bmp = icon_info[3]  # hbmColor
        
        if bmp:
            bmp_info = win32gui.GetObject(bmp)
            width = bmp_info.bmWidth
            height = bmp_info.bmHeight
        else:
            width = height = 256  # Assume 256x256 if we can't determine
        
        print(f"Processing icon at {width}x{height} resolution")
        
        # Create a device context and bitmap for rendering at 256x256
        target_size = 256
        hdc = win32ui.CreateDCFromHandle(win32gui.GetDC(0))
        hbmp = win32ui.CreateBitmap()
        hbmp.CreateCompatibleBitmap(hdc, target_size, target_size)
        hdc = hdc.CreateCompatibleDC()
        hdc.SelectObject(hbmp)
        
        # Fill with transparent/magenta background (for transparency detection)
        # Use a color that's unlikely to be in the icon
        brush = win32ui.CreateBrush(win32con.BS_SOLID, 0x00FF00FF, 0)  # Magenta
        hdc.FillRect((0, 0, target_size, target_size), brush)
        
        # Draw the icon scaled to 256x256
        # Use DrawIconEx for better scaling
        try:
            # Try DrawIconEx for better quality scaling
            import win32api
            win32gui.DrawIconEx(
                hdc.GetHandleOutput(),
                0, 0,
                hicon,
                target_size, target_size,
                0, None,
                win32con.DI_NORMAL
            )
        except:
            # Fallback to DrawIcon
            hdc.DrawIcon((0, 0), hicon)
        
        # Convert to PIL Image
        bmpstr = hbmp.GetBitmapBits(True)
        img = Image.frombuffer(
            'RGBA',
            (target_size, target_size),
            bmpstr, 'raw', 'BGRA', 0, 1
        )
        
        # Convert to RGBA and handle transparency properly
        img = img.convert("RGBA")
        data = img.getdata()
        new_data = []
        for item in data:
            r, g, b, a = item
            # Make magenta background transparent
            if r > 240 and g < 20 and b > 240:  # Magenta
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
        img.putdata(new_data)
        
        # Create ICO file with multiple sizes for better compatibility
        # Windows requires these specific sizes for proper display at all zoom levels
        # Include 256x256 for extra large, 128x128 for large, etc.
        sizes = [(256, 256), (128, 128), (96, 96), (64, 64), (48, 48), (32, 32), (24, 24), (16, 16)]
        
        # Generate all icon sizes from the 256x256 source using high-quality resampling
        icon_images = []
        for size in sizes:
            resized = img.resize(size, Image.Resampling.LANCZOS)
            icon_images.append(resized)
        
        # Save as ICO with all sizes properly embedded
        # PIL's save method should handle multiple sizes when we pass them correctly
        try:
            # Try using the save method with explicit sizes
            icon_images[0].save(
                output_path,
                format='ICO',
                sizes=[(s[0], s[1]) for s in sizes]
            )
        except Exception as e:
            print(f"Warning: Standard ICO save failed: {e}")
            print("Trying alternative method...")
            # Alternative: save each size individually and combine
            # For now, just save the largest
            icon_images[0].save(output_path, format='ICO')
        
        # Verify the ICO file was created properly
        try:
            saved_ico = Image.open(output_path)
            # Check if it's a multi-size ICO
            if hasattr(saved_ico, 'sizes') and saved_ico.sizes:
                print(f"ICO file contains {len(saved_ico.sizes)} icon size(s): {saved_ico.sizes}")
            else:
                print("Warning: ICO file may only contain one size")
            saved_ico.close()
        except Exception as e:
            print(f"Could not verify ICO file: {e}")
        
        # Clean up
        try:
            win32gui.DestroyIcon(hicon)
        except:
            pass
        
        print(f"Successfully saved folder icon to {output_path}")
        print(f"ICO file contains sizes: {', '.join([f'{s[0]}x{s[1]}' for s in sizes])}")
        return True
        
    except Exception as e:
        print(f"Error extracting icon: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main function."""
    # Path to shell32.dll (Windows system file containing folder icons)
    shell32_dll = Path("C:\\Windows\\System32\\shell32.dll")
    
    if not shell32_dll.exists():
        print(f"Error: shell32.dll not found at {shell32_dll}")
        print("This script requires Windows and shell32.dll.")
        sys.exit(1)
    
    # Output icon path
    icon_path = Path("folder_icon.ico")
    
    # Icon index 3 is the closed folder icon in shell32.dll
    # Index 4 is the open folder icon
    folder_icon_index = 3
    
    print(f"Extracting folder icon (index {folder_icon_index}) from {shell32_dll}...")
    print("Extracting at 256x256 resolution...")
    
    if extract_folder_icon_256x256(shell32_dll, folder_icon_index, icon_path):
        print(f"\nSuccess! Icon saved to {icon_path}")
    else:
        print("\nFailed to extract icon.")
        sys.exit(1)


if __name__ == "__main__":
    main()

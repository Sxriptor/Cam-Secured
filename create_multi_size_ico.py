#!/usr/bin/env python3
"""
Create a proper multi-size ICO file from an existing icon image.
This ensures all sizes are properly embedded for Windows display.
"""

import sys
from pathlib import Path
from PIL import Image

def create_multi_size_ico(input_path: Path, output_path: Path):
    """Create a multi-size ICO file from a source image."""
    try:
        # Open the source image
        img = Image.open(input_path)
        
        # Convert to RGBA if not already
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        # Ensure we have a 256x256 source
        if img.size != (256, 256):
            print(f"Resizing source image from {img.size} to 256x256...")
            img = img.resize((256, 256), Image.Resampling.LANCZOS)
        
        # Windows standard icon sizes (in order of preference)
        sizes = [
            (256, 256),  # Extra large icons
            (128, 128),  # Large icons
            (96, 96),    # Medium-large icons
            (64, 64),    # Medium icons
            (48, 48),    # Small icons
            (32, 32),    # Standard icons
            (24, 24),    # List view
            (16, 16),    # Small icons
        ]
        
        # Create all icon sizes
        icon_images = []
        for size in sizes:
            resized = img.resize(size, Image.Resampling.LANCZOS)
            icon_images.append(resized)
        
        # Save as ICO with all sizes
        # PIL should handle this, but we'll be explicit
        icon_images[0].save(
            output_path,
            format='ICO',
            sizes=[(s[0], s[1]) for s in sizes]
        )
        
        # Verify the ICO file
        try:
            verify_ico = Image.open(output_path)
            if hasattr(verify_ico, 'sizes'):
                print(f"Created ICO with {len(verify_ico.sizes)} sizes: {verify_ico.sizes}")
            verify_ico.close()
        except Exception as e:
            print(f"Warning: Could not verify ICO file: {e}")
        
        print(f"Successfully created multi-size ICO: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error creating ICO file: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main function."""
    # Check if folder_icon.ico exists
    icon_path = Path("folder_icon.ico")
    
    if not icon_path.exists():
        print(f"Error: {icon_path} not found.")
        print("Please run extract_folder_icon.py first.")
        sys.exit(1)
    
    # Create a new multi-size ICO
    output_path = Path("folder_icon_fixed.ico")
    
    print(f"Creating multi-size ICO from {icon_path}...")
    
    if create_multi_size_ico(icon_path, output_path):
        print(f"\nSuccess! New ICO file created: {output_path}")
        print("You can replace folder_icon.ico with this file.")
        
        # Ask if user wants to replace the original
        try:
            response = input("\nReplace folder_icon.ico with the new file? (y/n): ")
            if response.lower() == 'y':
                icon_path.unlink()  # Delete old file
                output_path.rename(icon_path)  # Rename new file
                print("Replaced folder_icon.ico with the new multi-size version.")
        except:
            pass
    else:
        print("\nFailed to create ICO file.")
        sys.exit(1)


if __name__ == "__main__":
    main()



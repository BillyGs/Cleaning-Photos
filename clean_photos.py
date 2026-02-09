#!/usr/bin/env python3
"""
Photo cleaning script to remove EXIF metadata
"""
import os
from PIL import Image
import piexif

def remove_exif(input_path, output_path):
    """Remove EXIF data from an image"""
    try:
        # Open the image
        image = Image.open(input_path)
        
        # Remove EXIF data by creating a new image without it
        data = list(image.getdata())
        image_without_exif = Image.new(image.mode, image.size)
        image_without_exif.putdata(data)
        
        # Save the cleaned image
        image_without_exif.save(output_path, quality=95)
        print(f"✓ Cleaned: {input_path} → {output_path}")
        return True
    except Exception as e:
        print(f"✗ Error processing {input_path}: {e}")
        return False

def clean_directory(input_dir, output_dir):
    """Clean all photos in a directory"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.tiff'}
    count = 0
    
    for filename in os.listdir(input_dir):
        if os.path.splitext(filename)[1].lower() in supported_formats:
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)
            if remove_exif(input_path, output_path):
                count += 1
    
    print(f"\nTotal photos cleaned: {count}")

if __name__ == "__main__":
    # Configure these paths:
    INPUT_FOLDER = "photos_original"
    OUTPUT_FOLDER = "photos_cleaned"
    
    clean_directory(INPUT_FOLDER, OUTPUT_FOLDER)
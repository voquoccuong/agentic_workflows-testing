
import os
import sys
from PIL import Image, ImageEnhance

def process_images(input_dir, output_dir, watermark_path):
    """
    Process images from input_dir and save them to output_dir.
    1. Resize to 1000x1000 (contain, no crop) with white background.
    2. Add watermark (centered, max 30% width, 60% opacity).
    3. Save as JPG quality 90.
    """
    
    # Constants
    CANVAS_SIZE = (1000, 1000)
    BG_COLOR = (255, 255, 255)
    WATERMARK_MAX_WIDTH_RATIO = 0.3
    WATERMARK_OPACITY = 0.6
    JPEG_QUALITY = 90
    
    # 1. Setup Output Directory
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory: {output_dir}")
    
    # 2. Prepare Watermark
    try:
        watermark = Image.open(watermark_path).convert("RGBA")
        
        # Adjust Opacity
        # Alpha is the 4th channel
        alpha = watermark.split()[3]
        alpha = ImageEnhance.Brightness(alpha).enhance(WATERMARK_OPACITY)
        watermark.putalpha(alpha)
        
        # Calculate max width for watermark
        max_wm_width = int(CANVAS_SIZE[0] * WATERMARK_MAX_WIDTH_RATIO)
        
        # Resize watermark if needed
        if watermark.width > max_wm_width:
            ratio = max_wm_width / float(watermark.width)
            new_height = int(watermark.height * ratio)
            watermark = watermark.resize((max_wm_width, new_height), Image.Resampling.LANCZOS)
            print(f"Watermark resized to: {watermark.size}")
        else:
            print(f"Watermark size: {watermark.size} (within limit)")
            
    except Exception as e:
        print(f"Error loading watermark: {e}")
        return

    # 3. Process Images
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    files = [f for f in os.listdir(input_dir) if f.lower().endswith(supported_extensions)]
    total_files = len(files)
    
    print(f"Found {total_files} images to process.")
    
    for i, filename in enumerate(files):
        try:
            file_path = os.path.join(input_dir, filename)
            
            # Open Image
            img = Image.open(file_path)
            
            # Convert to RGBA first to handle transparency during resize nicely
            img = img.convert("RGBA")
            
            # Smart Resize logic
            # Use thumbnail to resize in place maintaining aspect ratio
            img_copy = img.copy()
            img_copy.thumbnail(CANVAS_SIZE, Image.Resampling.LANCZOS)
            
            # Create new white canvas
            final_img = Image.new("RGB", CANVAS_SIZE, BG_COLOR)
            
            # Calculate center offset
            offset_x = (CANVAS_SIZE[0] - img_copy.width) // 2
            offset_y = (CANVAS_SIZE[1] - img_copy.height) // 2
            
            # Paste resized image onto canvas
            # Use img_copy as mask for transparency
            final_img.paste(img_copy, (offset_x, offset_y), img_copy)
            
            # Apply Watermark
            # Calculate center for watermark
            wm_x = (CANVAS_SIZE[0] - watermark.width) // 2
            wm_y = (CANVAS_SIZE[1] - watermark.height) // 2
            
            # Paste watermark with alpha composition
            # Use the watermark itself as the mask
            final_img.paste(watermark, (wm_x, wm_y), watermark)
            
            # Save Output
            output_filename = os.path.splitext(filename)[0] + ".jpg"
            output_path = os.path.join(output_dir, output_filename)
            
            final_img.save(output_path, "JPEG", quality=JPEG_QUALITY)
            
            print(f"Processed {i+1}/{total_files}: {filename}")
            
        except Exception as e:
            print(f"Error processing {filename}: {e}")

if __name__ == "__main__":
    # Define paths based on user request (relative to the script location or valid absolute paths)
    # Using absolute paths based on tool output context is safer
    
    base_dir = r"C:\Users\ADMIN\OneDrive\VibeCoding\ClaudeSandboxProjects\agentic-workflows-testing\_workflows\media-processor"
    
    input_directory = os.path.join(base_dir, "input")
    output_directory = os.path.join(base_dir, "output")
    watermark_file = os.path.join(base_dir, "watermark-sample", "watermark.png")
    
    print("Starting Media Processor...")
    print(f"Input: {input_directory}")
    print(f"Output: {output_directory}")
    print(f"Watermark: {watermark_file}")
    
    if not os.path.exists(input_directory):
        print(f"Error: Input directory not found: {input_directory}")
    elif not os.path.exists(watermark_file):
        print(f"Error: Watermark file not found: {watermark_file}")
    else:
        process_images(input_directory, output_directory, watermark_file)
        print("Done!")

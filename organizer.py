import os
import shutil
import magic # To detect file types
from tqdm import tqdm # To show progress bar

# ADD THIS FOR WINDOWS COMPATIBILITY
if os.name == 'nt':
    magic.MAGIC_MIME = magic.MAGIC_MIME_TYPE  # Fix Windows mime detection
# Configuration - CUSTOMIZE THESE PATHS FOR YOUR MACHINE
DOWNLOADS_FOLDER = os.path.expanduser("~/Downloads") #Change IF Needed
print(f"Using {DOWNLOADS_FOLDER} as downloads folder")
CATEGORIES = {
    "Documents": ["application/pdf", "application/msword", "text/plain"],
    "Images": ["image/jpeg", "image/png"],
    "Archives": ["application/zip", "application/x-tar"],
    "Others": [] # Fallback Category
}

def get_file_type(file_path):
    """Detect Real File Type using signatures (not extensions)"""
    try:
        return magic.from_file(file_path, mime=True)
    except Exception as e:
        print(f"Error detecting {file_path}: {str(e)}")
        return"Unknown"

def organize_files():
    """Main function - DO NOT MODIFY CORE LOGIC YET"""
    files = [f for f in os.listdir(DOWNLOADS_FOLDER) if os.path.isfile(os.path.join(DOWNLOADS_FOLDER, f))]

    print(f"Found {len(files)} files to organize...")

    for filename in tqdm(files, desc="Sorting files"):
        src_path = os.path.join(DOWNLOADS_FOLDER, filename)
        # ADD THIS BEFORE FILE TYPE DETECTION
        if filename == os.path.basename(__file__):
            continue  # Skip this script
        file_type = get_file_type(src_path)

        # Find matching category
        target_category = "Others"
        for category, mime_types in CATEGORIES.items():
            if file_type in mime_types:
                target_category = category
                break
        
        # Create category folder if missing
        dest_dir = os.path.join(DOWNLOADS_FOLDER, target_category)
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)

        # Move file (skip if source=destination)
        dest_path = os.path.join(dest_dir, filename)
        if src_path != dest_path:
            try:
                shutil.move(src_path, dest_path)
            except PermissionError:
                print(f"⚠️  Skipped locked file: {filename}")
        
if __name__ == "__main__":
    print("🚀 Starting Document Organizer")
    organize_files()
    print("✅  Organization Complete!")
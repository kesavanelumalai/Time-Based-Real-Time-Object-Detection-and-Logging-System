import os

CAPTURE_DIR = "captures"

# Delete all existing images in captures folder
if os.path.exists(CAPTURE_DIR):
    for file in os.listdir(CAPTURE_DIR):
        file_path = os.path.join(CAPTURE_DIR, file)
        if os.path.isfile(file_path):
            os.remove(file_path)

print("Old captured images deleted.")
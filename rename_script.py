import os
import shutil
import pandas as pd

# --- SETTINGS ---
# Folder containing the original images
image_folder = r"C:\path\to\source\images"

# Excel file containing the list of names
excel_file = r"C:\path\to\product_list.xlsx"

# Where to save the final renamed files
output_folder = r"C:\path\to\output_folder"

# Column number for the names (0=A, 1=B)
name_column_index = 1 
# ----------------

def clean_filename(name):
    # Keep only safe characters for filenames
    return "".join([c for c in str(name) if c.isalpha() or c.isdigit() or c in (' ', '-', '_')]).strip()

def main():
    # Make the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Get a sorted list of image files
    images = sorted([f for f in os.listdir(image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg'))])
    
    # Load names from Excel (skipping headers)
    df = pd.read_excel(excel_file, header=None)    
    names = df.iloc[:, name_column_index].tolist()

    print(f"Processing {len(images)} images against {len(names)} names...")
    
    # Stop at the shorter list length to avoid errors
    limit = min(len(images), len(names))
    
    for i in range(limit):
        old_path = os.path.join(image_folder, images[i])
        
        # specific name or fallback to generic if empty
        new_name = clean_filename(names[i])
        if not new_name:
            new_name = f"Item_{i+1}"
            
        extension = os.path.splitext(images[i])[1]
        new_filename = f"{new_name}{extension}"
        
        # Copy and rename
        shutil.copy2(old_path, os.path.join(output_folder, new_filename))
        print(f"Saved: {new_filename}")

    print("\nFinished! Files are in the output folder.")

if __name__ == "__main__":
    main()
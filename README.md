# Image Renamer From Excel

A simple Python script that automates renaming a batch of images using names from an Excel spreadsheet. This is perfect for organizing bulk downloads or product catalogs where images have generic names (e.g., `image001.jpg`) and need specific filenames.

## 🛠️ Requirements

You need **Python 3** installed. You also need the `pandas` library to read Excel files.

To install the necessary libraries, run:

pip install pandas openpyxl


## ⚙️ Configuration

Open `image_renamer.py` and update the **SETTINGS** section at the top:

- **image_folder**: The full path to the folder containing your original images.
- **excel_file**: The full path to your `.xlsx` file.
- **output_folder**: Where you want the new, renamed images to be saved.
- **name_column_index**: The column number in Excel that holds the new names.
  - Use `0` for Column A.
  - Use `1` for Column B.

## 🚀 How to Run

Once you have configured the paths, simply run the script:

python image_renamer.py


## ⚠️ Important Notes

- **Order Matters**: The script matches the 1st image in the folder to the 1st name in the Excel sheet. Ensure your images are sorted correctly (e.g., `image01`, `image02`) and align with the Excel rows.
- **Safe Execution**: The script copies files to a new folder. Your original images and Excel file are never modified.
- **Cleaning**: The script automatically removes illegal characters (like `/`, `\`, `*`) from names to prevent errors.

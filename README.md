🛠️ Tech Stack

    python-magic for bulletproof file detection
    tqdm for user-friendly progress tracking
    Standard library only (os, shutil) - no external services
# 📂 Smart Document Organizer

> **Problem:** My Downloads folder was a chaotic mess of PDFs, images, and ZIP files. I wasted 10+ minutes daily searching for files.  
> **Solution:** Python script that **auto-sorts files by actual content type** (not just filename extensions) using file signatures.

## ✅ Before & After
| Before | After |
|--------|-------|
| ![Messy Downloads](https://i.imgur.com/7G0BdKk.png) | ![Organized Downloads](https://i.imgur.com/VG5zR9L.png) |

## ⚙️ How It Works
1. Scans target folder (default: `~/Downloads`)
2. Detects **real file types** using magic numbers (e.g., identifies `.jpg` even if named `.txt`)
3. Moves files to categorized folders:
   - `Documents/` (PDFs, Word files)
   - `Images/` (JPG, PNG)
   - `Archives/` (ZIP, TAR)
   - `Others/` (uncategorized)

## 🚀 Installation
```bash
git clone https://github.com/[YOUR_GITHUB]/day1-document-organizer.git
cd day1-document-organizer
pip install -r requirements.txt
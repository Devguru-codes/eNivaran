# Argos Translate Installation Guide

## What Was Changed

The `/api/translate` endpoint now uses **Argos Translate** (offline, open-source) as the PRIMARY translation method, with Gemini AI as a fallback.

### Method Priority:
1. **Argos Translate** (offline, free, open-source) - USED FIRST
2. **Gemini AI** (online, API key required) - FALLBACK ONLY

---

## Installation Steps

### 1. Install Python Packages

Run this command in your terminal:

```bash
pip install argostranslate>=1.9.0 langdetect>=1.0.9
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

### 2. Install Language Packs

Argos Translate requires language packs to be downloaded. Here's how to install them:

#### For Hindi → English:

```python
import argostranslate.package

# Update package index
argostranslate.package.update_package_index()

# Get available packages
available_packages = argostranslate.package.get_available_packages()

# Find and install Hindi → English
hi_en_package = next(
    filter(
        lambda x: x.from_code == "hi" and x.to_code == "en",
        available_packages
    )
)
argostranslate.package.install_from_path(hi_en_package.download())
```

#### Quick Install Script (Multiple Languages):

Create a file `install_translation_packs.py`:

```python
import argostranslate.package

# Update package index
argostranslate.package.update_package_index()
available_packages = argostranslate.package.get_available_packages()

# Languages to install (from_code -> to_code)
languages_to_install = [
    ("hi", "en"),  # Hindi → English
    ("bn", "en"),  # Bengali → English
    ("ta", "en"),  # Tamil → English
    ("te", "en"),  # Telugu → English
    ("mr", "en"),  # Marathi → English
    ("gu", "en"),  # Gujarati → English
    ("kn", "en"),  # Kannada → English
    ("ml", "en"),  # Malayalam → English
    ("pa", "en"),  # Punjabi → English
]

for from_code, to_code in languages_to_install:
    try:
        package = next(
            filter(
                lambda x: x.from_code == from_code and x.to_code == to_code,
                available_packages
            )
        )
        print(f"Installing {from_code} → {to_code}...")
        argostranslate.package.install_from_path(package.download())
        print(f"✓ Installed {from_code} → {to_code}")
    except StopIteration:
        print(f"✗ Package {from_code} → {to_code} not found")
    except Exception as e:
        print(f"✗ Error installing {from_code} → {to_code}: {e}")

print("\nInstallation complete!")
```

Then run:

```bash
python install_translation_packs.py
```

---

## How It Works

1. **User speaks in any language** (e.g., Hindi, Bengali, Tamil)
2. **Web Speech API** captures the audio and converts to text
3. **langdetect** detects the language
4. **Argos Translate** translates to English (offline, no API calls)
5. If Argos fails or language pack not installed → **Gemini AI fallback**

---

## Checking What's Installed

To see installed language packs:

```python
import argostranslate.translate

installed = argostranslate.translate.get_installed_languages()
for lang in installed:
    print(f"{lang.name} ({lang.code})")
```

---

## Benefits of Argos Translate

✅ **Completely offline** - no internet required  
✅ **Free forever** - no API costs  
✅ **Privacy-friendly** - data never leaves your server  
✅ **Fast** - local processing  
✅ **Open-source** - MIT licensed  

---

## Logs to Monitor

The application logs will show which method was used:

- `"Argos Translate: hi -> en"` - Argos was used
- `"Translation via Gemini AI fallback"` - Gemini was used
- `"Argos Translate not installed, falling back to Gemini AI"` - Need to install packages
- `"Language pair hi->en not installed, falling back to Gemini"` - Need specific language pack

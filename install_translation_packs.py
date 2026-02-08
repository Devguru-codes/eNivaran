"""
Argos Translate Language Pack Installer
Installs translation packs for Indian languages → English
"""

import argostranslate.package

print("Updating Argos Translate package index...")
argostranslate.package.update_package_index()
available_packages = argostranslate.package.get_available_packages()

# Indian languages commonly used in civic complaints
languages_to_install = [
    ("hi", "en", "Hindi"),
    ("bn", "en", "Bengali"),
    ("ta", "en", "Tamil"),
    ("te", "en", "Telugu"),
    ("mr", "en", "Marathi"),
    ("gu", "en", "Gujarati"),
    ("kn", "en", "Kannada"),
    ("ml", "en", "Malayalam"),
    ("pa", "en", "Punjabi"),
    ("or", "en", "Odia"),
]

print(f"\nInstalling {len(languages_to_install)} language packs...\n")

for from_code, to_code, lang_name in languages_to_install:
    try:
        package = next(
            filter(
                lambda x: x.from_code == from_code and x.to_code == to_code,
                available_packages
            )
        )
        print(f"📥 Installing {lang_name} ({from_code}) → English...")
        argostranslate.package.install_from_path(package.download())
        print(f"✅ Installed {lang_name} → English\n")
    except StopIteration:
        print(f"❌ Package {lang_name} ({from_code} → {to_code}) not found\n")
    except Exception as e:
        print(f"❌ Error installing {lang_name}: {e}\n")

print("\n" + "="*50)
print("Installation Complete!")
print("="*50)

# Show installed languages
import argostranslate.translate
installed = argostranslate.translate.get_installed_languages()
print(f"\nInstalled languages ({len(installed)}):")
for lang in installed:
    print(f"  • {lang.name} ({lang.code})")

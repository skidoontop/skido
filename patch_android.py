import glob
import os
import shutil

manifest_path = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")
if os.path.isfile(manifest_path):
    with open(manifest_path, "r", encoding="utf-8") as f:
        xml = f.read()
    if 'usesCleartextTraffic' not in xml:
        xml = xml.replace('<application', '<application android:usesCleartextTraffic="true"', 1)
    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write(xml)
    print("[OK] Enabled Android HTTP cleartext traffic for live MT5 bridge.")

icon_src = "app_icon.png"
res_dir = os.path.join("android", "app", "src", "main", "res")
if os.path.isfile(icon_src) and os.path.isdir(res_dir):
    anydpi = os.path.join(res_dir, "mipmap-anydpi-v26")
    if os.path.isdir(anydpi):
        shutil.rmtree(anydpi)
    for folder in glob.glob(os.path.join(res_dir, "mipmap-*")):
        if os.path.isdir(folder):
            for target_name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
                target_path = os.path.join(folder, target_name)
                if os.path.isfile(target_path):
                    shutil.copy2(icon_src, target_path)
    print("[OK] Installed custom SKIDO PHANTOM launcher icon.")

=====================================================================
SKIDO PHANTOM v20.0 - FREE ($0) ANDROID APK GUIDE
=====================================================================

STEP 1: BUILD THE APK FOR FREE ($0) ON GITHUB
1. Create a free account at https://github.com and make a new repository
   (e.g. "skido-phantom-v20-apk").
2. Upload ALL files inside this "skido_android_apk" folder into that repo
   (make sure ".github/workflows/build-apk.yml" is included!).
3. Open the "Actions" tab -> wait ~2 minutes for the green checkmark.
4. Click the finished run -> download "SKIDO-PHANTOM-v20-APK" -> unzip
   and install "app-debug.apk" on your Android phone!

STEP 2: RUN REAL MT5 24/7 WITHOUT KEEPING YOUR HOME PC ON
Because MetaTrader 5 only runs on Windows, install MT5 +
`skido_mt5_server_v10.py` on a 24/7 Windows VPS (or cloud Windows trial):
  uvicorn skido_mt5_server_v10:app --host 0.0.0.0 --port 8000
Open TCP port 8000 in Windows Firewall, then in your Android APK go to:
  MT5 Bridge -> enter http://<YOUR-VPS-IP>:8000 -> SAVE & CONNECT

(For local Wi-Fi testing on your own PC first, use: http://192.168.1.11:8000)
=====================================================================

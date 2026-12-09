T8 - A4 WEBVIEW

1. Cai dat thu vien:
   pip install -r requirements.txt

2. Dam bao da cai va mo:
   - Android SDK / ADB
   - Appium Server
   - My Demo App tren emulator/may Android
   - ChromeDriver phu hop voi Chrome trong Android (co the bat autodownload)

3. Kiem tra thiet bi:
   adb devices

4. Mo Appium server:
   appium

5. Chay test:
   pytest -v

6. Xuat bao cao HTML:
   pytest -v --html=report.html --self-contained-html

Luu y:
- Appium server phai chay tai http://127.0.0.1:4723.
- App phai co package com.saucelabs.mydemoapp.android.
- Neu Accessibility ID hoac resource-id thay doi theo phien ban app,
  can kiem tra lai locator tren app thuc te.
- Test T8 la test Appium WebView tren Android, khong phai Selenium Web
  chay truc tiep tren may tinh.

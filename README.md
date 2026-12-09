# Tuần 11 – Tổ chức lại code theo Page Object (nhánh `week-11`)

Kiểm thử ứng dụng Android bằng Python, Appium và pytest. Toàn bộ code tuần 6, 7, 8, 9 được chuyển sang Page Object: locator chỉ nằm trong `locators.py`, mỗi màn hình một lớp Page kế thừa `BasePage`, file test không gọi `find_element`, chờ bằng `WebDriverWait` (không dùng `time.sleep`).

## 0. Đọc trước: phần chưa khớp, còn thiếu, chưa chạy thử

### 0.1 Chưa chạy thử trên thiết bị

**Chưa có test nào được chạy trên emulator/máy thật.** Nơi soạn code không có Appium server, Android SDK hay app. Đã kiểm tra được:

- `pytest --collect-only` thu thập đủ 12 test.
- Kiểm tra tĩnh: không có `find_element`/`AppiumBy` trong `tests/`, không có literal locator trong `pages/`, không có `time.sleep`, mọi test đều có `assert`.
- Chạy cả 12 test (và `run_3_lan.py`, 3 lần liên tiếp) trên **một driver Appium giả** dựng riêng để kiểm tra logic chờ và luồng gọi. Driver giả này không có trong zip và **không thay thế việc chạy trên thiết bị**.

Chưa kiểm chứng trên thiết bị:

- Hành vi thật của app (locator, thời gian tải, bàn phím ảo, WebView).
- Cấu hình phiên mới của Swag Labs (mục 0.3, điểm 1).
- Việc bấm bằng `find_visible` (chờ hiển thị) thay cho `find_element` trực tiếp ở T6/T7.
- Tiêu chí "ổn định 3 lần liên tiếp": nhóm cần tự chạy `python run_3_lan.py` trên thiết bị và nộp 3 báo cáo thật.

### 0.2 Code không khớp / thiếu file

| # | Vấn đề | Cách xử lý trong bài |
|---|--------|----------------------|
| 1 | **Tuần 10 là code WEB** (Selenium + Chrome, `the-internet.herokuapp.com`: login, dropdown, checkbox). README của chính file đó ghi "nhóm Web". Không phải app Android, và không có code app nào cho tuần 10. | **Không đưa vào bộ test Android** và không bịa chức năng/locator app thay thế. Vì vậy **chức năng tuần 10 của app đang thiếu**. Cần nhóm gửi code/chức năng T10 của app, hoặc xác nhận T10 chỉ tính phần web. |
| 2 | **Tuần 8 dùng app khác**: My Demo App (`com.saucelabs.mydemoapp.android`), trong khi T6, T7, T9 dùng Swag Labs (`com.swaglabsmobileapp`). | Hai fixture riêng: `driver` (Swag Labs) và `mydemo_driver` (My Demo App). Để chạy cả bộ, thiết bị phải cài **cả hai app**. |
| 3 | Tuần 9 có **đường dẫn cứng máy cá nhân** (`C:\appium\swaglabs.apk`, `C:\appium\checkout_info.png`) và `device_name = "emulator-5554"`. | Đã bỏ. APK, tên thiết bị lấy từ biến môi trường (mục 3). Ảnh chụp lưu vào `reports/screenshots/`. |
| 4 | Tuần 6 và 7 chạy `MainActivity`, tuần 9 chạy `SplashActivity` (kèm `app_wait_activity="*"`). | Dùng cấu hình của tuần 9 cho mọi test Swag Labs. Đổi được bằng `SWAGLABS_ACTIVITY`. **Chưa kiểm chứng trên thiết bị.** |
| 5 | Không có code đăng nhập sai (không có locator thông báo lỗi). | Chỉ có 1 test đăng nhập thành công. Không bịa test đăng nhập sai. |
| 6 | Tuần 8 phụ thuộc Internet và trang `the-internet.herokuapp.com`, cùng ChromeDriver tương thích (`chromedriverAutodownload`). | Giữ nguyên như code gốc. Nếu mạng hoặc trang bị chặn, T8 sẽ fail dù code đúng. |

### 0.3 Thay đổi so với test gốc

1. **Test mới (1):** `test_dang_nhap_thanh_cong`. Rút từ hàm `dang_nhap()` dùng ở T6, T7: nhập `standard_user`/`secret_sauce`, bấm LOGIN, thấy PRODUCTS. Không phải test gốc của nhóm.
2. **Thêm assert nhỏ:** T9 `test_login_keyboard_and_keys` kiểm tra thấy giỏ hàng bằng `is_displayed()`; T9 `test_checkout_with_device_keys` kiểm tra file ảnh chụp đã được lưu.
3. **`time.sleep` của T7** (vòng chờ giao diện ổn định) được viết lại thành `WebDriverWait` với `poll_frequency=0.5`, giữ nguyên ý: 3 lần đọc liên tiếp cùng chiều rộng.
4. **Thao tác bấm** nay chờ phần tử hiển thị (`visibility_of_element_located`). Ở T6/T7 code gốc chỉ chờ tồn tại rồi bấm.
5. **Điểm yếu giữ nguyên từ test gốc, chưa tự ý đổi ý nghĩa:**
   - T9 `test_checkout_with_device_keys`: sau khi bấm CONTINUE **không có assert** về màn hình kế tiếp, vì code gốc không có locator của màn hình đó. Test vẫn có assert ở các bước trước.
   - T9 `test_back_key`: không kiểm tra bàn phím đã hiện trước khi bấm BACK, nên có thể pass dù bàn phím chưa từng hiện.

## 1. Kiểm kê trước khi viết

### Màn hình đã kiểm thử

| App | Màn hình | Lớp Page |
|-----|----------|----------|
| Swag Labs | Đăng nhập | `LoginPage` |
| Swag Labs | PRODUCTS (danh sách, Toggle, giỏ hàng) | `ProductsPage` |
| Swag Labs | Menu | `MenuPage` |
| Swag Labs | Giỏ hàng | `CartPage` |
| Swag Labs | Nhập thông tin Checkout | `CheckoutInfoPage` |
| My Demo App | Màn hình có nút "open menu" | `MyDemoHomePage` |
| My Demo App | Menu | `MyDemoMenuPage` |
| My Demo App | WEBVIEW (ô URL, nút Go, context) | `WebViewPage` |
| My Demo App | Trang web trong WebView | `WebContentPage` |

Màn hình sau CONTINUE (Checkout Overview) có bấm tới nhưng không có locator nào trong code gốc, nên **chưa có Page**.

### Nguồn gốc test

| File gốc | Nội dung | File mới |
|----------|----------|----------|
| `tuần_6.py` | phiên Appium, menu, Back | `tests/test_t6_phien_menu_back.py` |
| `tuần_7.py` | Toggle đổi bố cục | `tests/test_t7_toggle_layout.py` |
| `tuan-08/test_webview_t8_a4.py` | WebView | `tests/test_t8_webview.py` |
| `tuần_9.py` | bàn phím, phím TAB/BACK | `tests/test_t9_keyboard_keys.py` |
| `tuan-10/` (web) | Selenium login/dropdown/checkbox | **không đưa vào** (mục 0.2, điểm 1) |
| (mới) | đăng nhập thành công | `tests/test_login.py` |

## 2. Cấu trúc thư mục

```
week-11/
├── locators.py        # 6.4 – nơi duy nhất chứa locator
├── config.py          # package, activity, dữ liệu test, timeout, biến môi trường
├── conftest.py        # fixture: driver, mydemo_driver, login_page, products_page
├── pytest.ini
├── requirements.txt
├── run_3_lan.py       # chạy 3 lần liên tiếp, xuất 3 báo cáo HTML
├── pages/             # 6.2 – các lớp Page
│   ├── base_page.py
│   ├── login_page.py  products_page.py  menu_page.py  cart_page.py  checkout_info_page.py
│   └── mydemo_home_page.py  mydemo_menu_page.py  webview_page.py  web_content_page.py
└── tests/             # 6.1 – test case
    ├── test_login.py  test_t6_phien_menu_back.py  test_t7_toggle_layout.py
    └── test_t8_webview.py  test_t9_keyboard_keys.py
```

## 3. Cách chạy

```bash
pip install -r requirements.txt
adb devices            # thiết bị/emulator phải hiện ra
appium                 # Appium server tại http://127.0.0.1:4723
```

Cần cài sẵn trên thiết bị: **Swag Labs** (`com.swaglabsmobileapp`) và **My Demo App** (`com.saucelabs.mydemoapp.android`).

Biến môi trường (tuỳ chọn, mặc định xem `config.py`):

| Biến | Ý nghĩa |
|------|---------|
| `APPIUM_URL` | mặc định `http://127.0.0.1:4723` |
| `ANDROID_DEVICE_NAME` | ví dụ `emulator-5554`; bỏ trống thì Appium tự chọn |
| `SWAGLABS_APK`, `MYDEMO_APK` | đường dẫn APK nếu muốn Appium tự cài; bỏ trống thì dùng app đã cài sẵn |
| `SWAGLABS_ACTIVITY` | đổi activity khởi động của Swag Labs (mặc định `SplashActivity`) |

Đặt biến: Windows CMD `set ANDROID_DEVICE_NAME=emulator-5554`; PowerShell `$env:ANDROID_DEVICE_NAME="emulator-5554"`; Linux/macOS `export ANDROID_DEVICE_NAME=emulator-5554`.

```bash
pytest -v                                              # chạy tất cả
pytest -v -m t7                                        # chạy theo tuần: login, t6, t7, t8, t9
pytest -v --html=reports/report.html --self-contained-html   # xuất báo cáo HTML
python run_3_lan.py                                    # chạy 3 lần liên tiếp -> reports/report_lan1..3.html
```

`run_3_lan.py` chạy cả 3 lần rồi in tổng kết (ghi vào `reports/tong_ket_3_lan.txt`). Mã thoát 0 chỉ khi cả 3 lần pass. Tham số thêm được chuyển cho pytest, ví dụ `python run_3_lan.py -m t6`.

---

## 6.1 Test case

| Mã | Test (file::hàm) | Tuần | Các bước chính | Kết quả mong đợi (assert) | Marker |
|----|------------------|------|----------------|---------------------------|--------|
| TC-LOGIN-01 | `test_login.py::test_dang_nhap_thanh_cong` **(mới)** | – | Nhập standard_user / secret_sauce, bấm LOGIN | Thấy tiêu đề PRODUCTS | `login` |
| TC-T6-01 | `test_t6_phien_menu_back.py::test_phien_appium` | 6 | Mở phiên, đọc session_id và capabilities | `session_id` có giá trị; `platformName` = android | `t6` |
| TC-T6-02 | `test_t6_phien_menu_back.py::test_menu_va_back` | 6 | Đăng nhập → mở menu → bấm ALL ITEMS | ALL ITEMS hiển thị; quay lại thấy PRODUCTS | `t6` |
| TC-T6-03 | `test_t6_phien_menu_back.py::test_nut_back` | 6 | Đăng nhập → mở menu → Back của Android | `test-PRODUCTS` hiển thị | `t6` |
| TC-T7-01 | `test_t7_toggle_layout.py::test_toggle_doi_bo_cuc` | 7 | Đợi giao diện ổn định → Toggle → đợi ổn định | Chiều rộng sản phẩm sau ≠ trước | `t7` |
| TC-T7-02 | `test_t7_toggle_layout.py::test_toggle_hai_lan_tro_ve` | 7 | Toggle 2 lần | Lần 1 đổi; lần 2 về đúng chiều rộng ban đầu | `t7` |
| TC-T8-01 | `test_t8_webview.py::test_webview_context_and_page` | 8 | Menu → WEBVIEW → nạp URL → chuyển context | Trước: NATIVE_APP; sau: đúng WEBVIEW; URL chứa `the-internet`; title ≠ rỗng | `t8` |
| TC-T8-02 | `test_t8_webview.py::test_click_link_by_text_and_return_native` | 8 | Bấm link "Form Authentication" rồi về NATIVE_APP | URL chứa `login`; title ≠ rỗng; context = NATIVE_APP | `t8` |
| TC-T8-03 | `test_t8_webview.py::test_webview_can_read_current_url` | 8 | Đọc `current_url` sau khi nạp | Bắt đầu `https://`; chứa `the-internet.herokuapp.com` | `t8` |
| TC-T9-01 | `test_t9_keyboard_keys.py::test_login_keyboard_and_keys` | 9 | Nhập username, TAB, nhập password, ẩn bàn phím, LOGIN | Bàn phím hiện; sau khi ẩn thì không hiện; thấy giỏ hàng | `t9` |
| TC-T9-02 | `test_t9_keyboard_keys.py::test_checkout_with_device_keys` | 9 | Thêm hàng → giỏ → checkout → điền thông tin bằng TAB → chụp ảnh → CONTINUE | Bàn phím hiện; file ảnh được lưu. **Không có assert sau CONTINUE** (mục 0.3) | `t9` |
| TC-T9-03 | `test_t9_keyboard_keys.py::test_back_key` | 9 | Bấm ô username → phím BACK | Bàn phím không còn hiện | `t9` |

Tuần 10: không có test app (mục 0.2, điểm 1).

## 6.2 Page object classes

| Lớp | File | Màn hình | Phương thức chính |
|-----|------|----------|-------------------|
| `BasePage` | `pages/base_page.py` | (chung) | `find`, `find_visible`, `find_all`, `count`, `is_displayed`, `click`, `type_text`, `session_id`, `capability`, `back`, `press_back_key`, `press_tab`, `type_into_active_element`, `is_keyboard_shown`, `hide_keyboard`, `hide_keyboard_safely`, `wait_keyboard_hidden`, `take_screenshot` |
| `LoginPage` | `pages/login_page.py` | Đăng nhập | `wait_loaded`, `tap_username`, `type_username`, `type_password`, `tap_login`, `login` |
| `ProductsPage` | `pages/products_page.py` | PRODUCTS | `wait_loaded`, `is_title_displayed`, `is_screen_displayed`, `is_cart_displayed`, `open_menu`, `add_first_item_to_cart`, `open_cart`, `tap_toggle`, `item_count`, `first_item_width`, `wait_width_changed`, `wait_width_stable`, `toggle_and_wait` |
| `MenuPage` | `pages/menu_page.py` | Menu | `wait_loaded`, `is_all_items_displayed`, `tap_all_items` |
| `CartPage` | `pages/cart_page.py` | Giỏ hàng | `tap_checkout` |
| `CheckoutInfoPage` | `pages/checkout_info_page.py` | Thông tin Checkout | `fill_info_with_tab`, `tap_continue` |
| `MyDemoHomePage` | `pages/mydemo_home_page.py` | My Demo App – có nút menu | `open_menu` |
| `MyDemoMenuPage` | `pages/mydemo_menu_page.py` | My Demo App – Menu | `open_webview` |
| `WebViewPage` | `pages/webview_page.py` | My Demo App – WEBVIEW | `load_url`, `current_context`, `wait_for_webview_context`, `switch_to_webview`, `switch_to_native`, `current_url`, `title`, `wait_url_contains` |
| `WebContentPage` | `pages/web_content_page.py` | Trang web trong WebView | `click_form_authentication_link` |

Tất cả (trừ `BasePage`) kế thừa `BasePage`. Page không trả về Page khác để tránh import vòng; test tự tạo Page cho màn hình kế tiếp.

## 6.3 Page elements

| Lớp Page | Phần tử | Hằng locator | Dùng trong test |
|----------|---------|--------------|-----------------|
| LoginPage | Ô username | `LoginLocators.USERNAME` | LOGIN-01, T9-01, T9-03, và fixture `products_page` |
| LoginPage | Ô password | `LoginLocators.PASSWORD` | LOGIN-01, T9-01, và fixture `products_page` |
| LoginPage | Nút LOGIN | `LoginLocators.LOGIN_BUTTON` | LOGIN-01, T9-01, và fixture `products_page` |
| ProductsPage | Tiêu đề PRODUCTS | `ProductsLocators.TITLE` | LOGIN-01, T6-02 |
| ProductsPage | Vùng màn hình PRODUCTS | `ProductsLocators.SCREEN` | T6-03 |
| ProductsPage | Nút menu | `ProductsLocators.MENU_BUTTON` | T6-02, T6-03 |
| ProductsPage | Nút Toggle | `ProductsLocators.TOGGLE` | T7-01, T7-02 |
| ProductsPage | Thẻ sản phẩm | `ProductsLocators.ITEM` | T7-01, T7-02 |
| ProductsPage | Nút ADD TO CART | `ProductsLocators.ADD_TO_CART` | T9-02 |
| ProductsPage | Biểu tượng giỏ hàng | `ProductsLocators.CART` | T9-01, T9-02 |
| MenuPage | Mục ALL ITEMS | `MenuLocators.ALL_ITEMS` | T6-02, T6-03 |
| CartPage | Nút CHECKOUT | `CartLocators.CHECKOUT_BUTTON` | T9-02 |
| CheckoutInfoPage | Ô First Name | `CheckoutInfoLocators.FIRST_NAME` | T9-02 |
| CheckoutInfoPage | Nút CONTINUE | `CheckoutInfoLocators.CONTINUE_BUTTON` | T9-02 |
| CheckoutInfoPage | Last Name, Zip | *(không có locator: nhập bằng TAB + phần tử đang focus)* | T9-02 |
| MyDemoHomePage | Nút "open menu" | `MyDemoHomeLocators.OPEN_MENU` | T8-01..03 |
| MyDemoMenuPage | Mục WEBVIEW | `MyDemoMenuLocators.WEBVIEW_ITEM` | T8-01..03 |
| WebViewPage | Ô nhập URL | `WebViewScreenLocators.URL_INPUT` | T8-01..03 |
| WebViewPage | Nút Go | `WebViewScreenLocators.GO_BUTTON` | T8-01..03 |
| WebContentPage | Link "Form Authentication" | `WebContentLocators.FORM_AUTH_LINK` | T8-02 |

## 6.4 Locators (toàn bộ nằm trong `locators.py`)

| Lớp | Hằng | Kiểu | Giá trị |
|-----|------|------|---------|
| LoginLocators | USERNAME | accessibility id | `test-Username` |
| LoginLocators | PASSWORD | accessibility id | `test-Password` |
| LoginLocators | LOGIN_BUTTON | accessibility id | `test-LOGIN` |
| ProductsLocators | TITLE | xpath | `//android.widget.TextView[@text="PRODUCTS"]` |
| ProductsLocators | SCREEN | accessibility id | `test-PRODUCTS` |
| ProductsLocators | MENU_BUTTON | accessibility id | `test-Menu` |
| ProductsLocators | TOGGLE | accessibility id | `test-Toggle` |
| ProductsLocators | ITEM | xpath | `//*[@content-desc="test-Item"]` |
| ProductsLocators | ADD_TO_CART | accessibility id | `test-ADD TO CART` |
| ProductsLocators | CART | accessibility id | `test-Cart` |
| MenuLocators | ALL_ITEMS | accessibility id | `test-ALL ITEMS` |
| CartLocators | CHECKOUT_BUTTON | accessibility id | `test-CHECKOUT` |
| CheckoutInfoLocators | FIRST_NAME | accessibility id | `test-First Name` |
| CheckoutInfoLocators | CONTINUE_BUTTON | accessibility id | `test-CONTINUE` |
| MyDemoHomeLocators | OPEN_MENU | accessibility id | `open menu` |
| MyDemoMenuLocators | WEBVIEW_ITEM | accessibility id | `menu item webview` |
| WebViewScreenLocators | URL_INPUT | id | `com.saucelabs.mydemoapp.android:id/urlET` |
| WebViewScreenLocators | GO_BUTTON | id | `com.saucelabs.mydemoapp.android:id/goBtn` |
| WebContentLocators | FORM_AUTH_LINK | link text | `Form Authentication` |

Tất cả giá trị lấy nguyên từ code tuần 6, 7, 8, 9; không có locator nào được thêm mới. Nếu app đổi phiên bản, chỉ cần sửa `locators.py`.

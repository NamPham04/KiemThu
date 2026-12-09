T10 - NHOM WEB: SELENIUM + PAGE OBJECT MODEL

Cac chuc nang minh hoa tren website The Internet:
1. Login thanh cong / sai mat khau.
2. Chon gia tri trong Dropdown.
3. Tick / bo tick Checkbox.

Cau truc:
- pages/: cac lop Page Object, gom locator va thao tac cua tung trang.
- tests/: cac test case.
- conftest.py: tao va dong Chrome WebDriver dung chung.
- pytest.ini: cau hinh pytest.

CAI DAT
1. Cai Python va Google Chrome.
2. Mo terminal tai thu muc T10.
3. Chay:
   pip install -r requirements.txt

CHAY TAT CA TEST BANG MOT LENH
   pytest -v

XUAT BAO CAO HTML
   pytest -v --html=report.html --self-contained-html

GHI CHU
- Selenium 4 co Selenium Manager, thuong tu tim/tai ChromeDriver phu hop.
- May can co ket noi Internet de truy cap the-internet.herokuapp.com.
- Cac test tren la bo test minh hoa theo cac chuc nang co tren website.
- Neu nhom da co bo test chuc nang khac tu cac tuan truoc, can thay cac test
  minh hoa nay bang dung cac chuc nang da duoc giao/da kiem thu.
- T10 theo bang yeu cau la nhom Web dung Selenium tren website; khong dung
  bo code Appium chay hai Android emulator lam phan demo Web.

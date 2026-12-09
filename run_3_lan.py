import os
import subprocess
import sys
ROOT = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR = os.path.join(ROOT, "reports")
SO_LAN = 3
def main():
    extra_args = sys.argv[1:]
    os.makedirs(REPORT_DIR, exist_ok=True)
    ket_qua = []
    for lan in range(1, SO_LAN + 1):
        report = os.path.join(REPORT_DIR, "report_lan%d.html" % lan)
        print("\n===== LAN CHAY %d/%d =====" % (lan, SO_LAN), flush=True)
        cmd = [sys.executable, "-m", "pytest", "-v",
               "--html=" + report, "--self-contained-html", *extra_args]
        code = subprocess.call(cmd, cwd=ROOT)
        ket_qua.append((lan, code, report))
    dong = ["", "===== TONG KET %d LAN CHAY LIEN TIEP =====" % SO_LAN]
    for lan, code, report in ket_qua:
        dong.append("Lan %d: %s (ma thoat %d) -> %s"
                    % (lan, "PASS" if code == 0 else "FAIL", code, report))
    on_dinh = all(code == 0 for _, code, _ in ket_qua)
    dong.append("KET LUAN: " + ("ON DINH - ca %d lan deu pass" % SO_LAN
                               if on_dinh else "CHUA ON DINH - co lan fail"))
    tong_ket = "\n".join(dong)
    print(tong_ket)
    with open(os.path.join(REPORT_DIR, "tong_ket_3_lan.txt"), "w", encoding="utf-8") as f:
        f.write(tong_ket + "\n")
    return 0 if on_dinh else 1
if __name__ == "__main__":
    sys.exit(main())

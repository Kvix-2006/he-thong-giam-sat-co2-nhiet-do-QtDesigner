"""
Giám sát nhiệt độ - CO2 và điều khiển quạt
Khung dự án: PySide6 + pyqtgraph, giao diện dựng từ main.ui (Qt Designer).

Chạy:  python main.py
Mỗi lần sửa main.ui phải chạy lại:  pyside6-uic main.ui -o ui_main.py
"""
import csv
import random
import sys
import time
from collections import deque
from pathlib import Path

import numpy as np
import pyqtgraph as pg
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QApplication, QFileDialog, QMainWindow, QMessageBox

from ui_main import Ui_MainWindow

SAMPLE_INTERVAL_MS = 1000      # 1 mẫu / giây
MAX_POINTS = 600               # chỉ giữ 600 điểm gần nhất (10 phút) để không bị chậm
FIT_WINDOW = 60                # dự đoán dựa trên 60 mẫu gần nhất


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # ---------- Dữ liệu ----------
        self.t0 = time.time()
        self.times = deque(maxlen=MAX_POINTS)   # giây kể từ lúc bắt đầu
        self.temps = deque(maxlen=MAX_POINTS)
        self.co2s = deque(maxlen=MAX_POINTS)
        self.fans = deque(maxlen=MAX_POINTS)

        # trạng thái mô phỏng (chỉ dùng khi tick mô phỏng)
        self._sim_temp = 28.0
        self._sim_co2 = 600.0

        # ---------- Biểu đồ ----------
        self._setup_plots()

        # ---------- Timer lấy mẫu ----------
        self.timer = QTimer(self)
        self.timer.setInterval(SAMPLE_INTERVAL_MS)
        self.timer.timeout.connect(self.on_tick)

        # ---------- Kết nối tín hiệu ----------
        ui = self.ui
        ui.sliderFan.valueChanged.connect(self.on_fan_changed)
        ui.radioManual.toggled.connect(self.on_mode_changed)
        ui.btnStart.clicked.connect(self.start)
        ui.btnStop.clicked.connect(self.stop)
        ui.btnClear.clicked.connect(self.clear_data)
        ui.btnExport.clicked.connect(self.export_csv)
        ui.btnConnect.clicked.connect(self.on_connect_clicked)
        ui.btnRefreshPort.clicked.connect(self.refresh_ports)
        ui.checkSimulation.toggled.connect(self.on_simulation_toggled)
        ui.spinTempMax.valueChanged.connect(self.update_threshold_lines)
        ui.spinCo2Max.valueChanged.connect(self.update_threshold_lines)
        ui.checkShowPrediction.toggled.connect(self.on_show_prediction_toggled)

        # ---------- Trạng thái ban đầu ----------
        ui.btnStop.setEnabled(False)
        self.on_simulation_toggled(ui.checkSimulation.isChecked())
        self.refresh_ports()
        self.on_fan_changed(ui.sliderFan.value())
        self.update_threshold_lines()
        self.load_avatar()
        ui.statusbar.showMessage("Sẵn sàng. Bấm 'Bắt đầu' để chạy.")

    # ================== ẢNH ĐẠI DIỆN ==================
    def load_avatar(self):
        """Hiển thị avatar.png và logo.png (đặt cạnh main.py) ở đầu cột trái."""
        self.load_image(self.ui.lblAvatar, "avatar.png")
        self.load_image(self.ui.lblLogo, "logo.png")

    def load_image(self, label, filename):
        pix = QPixmap(str(Path(__file__).parent / filename))
        if pix.isNull():
            label.setText(f"Chưa có ảnh\n({filename})")
            return
        h = label.maximumHeight() - 8
        label.setPixmap(pix.scaled(130, h, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    # ================== BIỂU ĐỒ ==================
    def _setup_plots(self):
        ui = self.ui
        pg.setConfigOptions(antialias=True)

        def style(plot, title, ylabel):
            plot.setBackground("w")
            plot.setTitle(title)
            plot.setLabel("left", ylabel)
            plot.setLabel("bottom", "Thời gian (s)")
            plot.showGrid(x=True, y=True, alpha=0.3)
            plot.getAxis("bottom").enableAutoSIPrefix(False)
            plot.getAxis("left").enableAutoSIPrefix(False)

        style(ui.plotTemp, "Nhiệt độ theo thời gian", "°C")
        style(ui.plotCo2, "Nồng độ CO2 theo thời gian", "ppm")
        style(ui.plotPredict, "Dự đoán CO2 (hồi quy tuyến tính đơn giản)", "ppm")

        self.curve_temp = ui.plotTemp.plot(pen=pg.mkPen("r", width=2))
        self.curve_co2 = ui.plotCo2.plot(pen=pg.mkPen("b", width=2))
        self.curve_pred_real = ui.plotPredict.plot(pen=pg.mkPen("b", width=2))
        self.curve_pred_fore = ui.plotPredict.plot(
            pen=pg.mkPen("orange", width=2, style=pg.QtCore.Qt.DashLine)
        )

        # đường ngưỡng nằm ngang
        self.line_temp_max = pg.InfiniteLine(
            angle=0, pen=pg.mkPen("darkred", style=pg.QtCore.Qt.DashLine))
        self.line_co2_max = pg.InfiniteLine(
            angle=0, pen=pg.mkPen("darkred", style=pg.QtCore.Qt.DashLine))
        ui.plotTemp.addItem(self.line_temp_max)
        ui.plotCo2.addItem(self.line_co2_max)

    def update_threshold_lines(self):
        self.line_temp_max.setValue(self.ui.spinTempMax.value())
        self.line_co2_max.setValue(self.ui.spinCo2Max.value())

    def on_show_prediction_toggled(self, checked):
        self.curve_pred_fore.setVisible(checked)

    # ================== ĐIỀU KHIỂN ==================
    def start(self):
        if not self.ui.checkSimulation.isChecked():
            QMessageBox.information(
                self, "Chưa hỗ trợ",
                "Đọc cổng COM thật chưa được làm trong bản khung này.\n"
                "Hãy bật 'Chế độ mô phỏng'.")
            return
        if not self.times:
            self.t0 = time.time()
        self.timer.start()
        self.ui.btnStart.setEnabled(False)
        self.ui.btnStop.setEnabled(True)
        self.ui.statusbar.showMessage("Đang chạy (mô phỏng)...")

    def stop(self):
        self.timer.stop()
        self.ui.btnStart.setEnabled(True)
        self.ui.btnStop.setEnabled(False)
        self.ui.statusbar.showMessage("Đã dừng.")

    def clear_data(self):
        for d in (self.times, self.temps, self.co2s, self.fans):
            d.clear()
        self.t0 = time.time()
        self._sim_temp, self._sim_co2 = 28.0, 600.0
        for c in (self.curve_temp, self.curve_co2,
                  self.curve_pred_real, self.curve_pred_fore):
            c.setData([], [])
        self.ui.statusbar.showMessage("Đã xóa dữ liệu.")

    def on_fan_changed(self, value):
        self.ui.lblFanValue.setText(f"Tốc độ quạt: {value} %")
        # TODO (khi có phần cứng): gửi lệnh PWM qua serial ở đây,
        # nhưng nên gửi khi nhả slider (sliderReleased) thay vì mọi lần đổi giá trị.

    def on_mode_changed(self, manual_checked):
        self.ui.sliderFan.setEnabled(manual_checked)

    def on_simulation_toggled(self, checked):
        # Khi mô phỏng: khóa chọn cổng COM
        for w in (self.ui.comboPort, self.ui.comboBaud,
                  self.ui.btnRefreshPort, self.ui.btnConnect):
            w.setEnabled(not checked)

    def refresh_ports(self):
        self.ui.comboPort.clear()
        try:
            from PySide6.QtSerialPort import QSerialPortInfo
            for p in QSerialPortInfo.availablePorts():
                self.ui.comboPort.addItem(p.portName())
        except ImportError:
            pass
        if self.ui.comboPort.count() == 0:
            self.ui.comboPort.addItem("(không có cổng)")

    def on_connect_clicked(self):
        # TODO: mở/đóng QSerialPort ở đây
        QMessageBox.information(self, "Chưa làm", "Phần kết nối serial sẽ làm ở bước sau.")

    # ================== MỖI GIÂY 1 LẦN ==================
    def on_tick(self):
        temp, co2 = self.read_simulated()

        # Chế độ tự động (bản đơn giản): quạt tăng tuyến tính theo CO2
        if self.ui.radioAuto.isChecked():
            co2_max = self.ui.spinCo2Max.value()
            ratio = (co2 - 600) / max(co2_max - 600, 1)
            self.ui.sliderFan.setValue(int(max(0.0, min(1.0, ratio)) * 100))

        self.times.append(time.time() - self.t0)
        self.temps.append(temp)
        self.co2s.append(co2)
        self.fans.append(self.ui.sliderFan.value())

        self.update_labels(temp, co2)
        self.update_plots()

    def read_simulated(self):
        """Mô hình giả: CO2 và nhiệt độ giảm khi quạt mạnh. Chỉ để demo giao diện."""
        fan = self.ui.sliderFan.value() / 100.0
        self._sim_co2 += 6 - (0.004 + 0.02 * fan) * (self._sim_co2 - 420) + random.gauss(0, 3)
        self._sim_temp += 0.01 * (33 - self._sim_temp) - 0.03 * fan * (self._sim_temp - 27) \
            + random.gauss(0, 0.03)
        return self._sim_temp, self._sim_co2

    # ================== CẬP NHẬT GIAO DIỆN ==================
    def update_labels(self, temp, co2):
        ui = self.ui
        ui.lblTempValue.setText(f"{temp:.1f} °C")
        ui.lblCo2Value.setText(f"{co2:.0f} ppm")

        warn_style = "color: red; font-size: 24pt; font-weight: bold;"
        ok_style = "font-size: 24pt; font-weight: bold;"
        ui.lblTempValue.setStyleSheet(warn_style if temp > ui.spinTempMax.value() else ok_style)
        ui.lblCo2Value.setStyleSheet(warn_style if co2 > ui.spinCo2Max.value() else ok_style)

        # Các mốc chỉ mang tính tham khảo, cần ghi nguồn trong báo cáo
        if co2 < 800:
            text, color, advice = "Tốt", "green", "Không khí trong lành."
        elif co2 < 1200:
            text, color, advice = "Trung bình", "#c9a400", "Nên chú ý thông gió."
        elif co2 < 2000:
            text, color, advice = "Kém", "orange", "Nên mở cửa hoặc tăng quạt."
        else:
            text, color, advice = "Nguy hại", "red", "Cần thông gió ngay!"
        ui.lblQuality.setText(text)
        ui.lblQuality.setStyleSheet(f"color: {color}; font-size: 20pt; font-weight: bold;")
        ui.lblAdvice.setText(advice)

    def update_plots(self):
        t = np.fromiter(self.times, dtype=float)
        self.curve_temp.setData(t, np.fromiter(self.temps, dtype=float))
        co2 = np.fromiter(self.co2s, dtype=float)
        self.curve_co2.setData(t, co2)
        self.update_prediction(t, co2)

    def update_prediction(self, t, co2):
        """Dự đoán đơn giản: fit đường thẳng trên FIT_WINDOW mẫu cuối rồi kéo dài ra phía trước."""
        self.curve_pred_real.setData(t, co2)
        n = min(FIT_WINDOW, len(t))
        if n < 10 or t[-1] - t[-n] < 5:      # chưa đủ dữ liệu để fit
            self.curve_pred_fore.setData([], [])
            return
        slope, intercept = np.polyfit(t[-n:], co2[-n:], 1)
        horizon_s = [60, 180, 300][self.ui.comboHorizon.currentIndex()]
        t_future = np.linspace(t[-1], t[-1] + horizon_s, 30)
        self.curve_pred_fore.setData(t_future, slope * t_future + intercept)

    # ================== XUẤT CSV ==================
    def export_csv(self):
        if not self.times:
            QMessageBox.warning(self, "Không có dữ liệu", "Chưa có dữ liệu để xuất.")
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Lưu dữ liệu", "du_lieu.csv", "CSV (*.csv)")
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["thoi_gian_s", "nhiet_do_C", "co2_ppm", "quat_%"])
            for row in zip(self.times, self.temps, self.co2s, self.fans):
                w.writerow([f"{row[0]:.1f}", f"{row[1]:.2f}", f"{row[2]:.0f}", row[3]])
        self.ui.statusbar.showMessage(f"Đã lưu: {path}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

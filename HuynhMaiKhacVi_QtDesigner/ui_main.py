# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QFormLayout, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QMainWindow, QPushButton, QRadioButton,
    QSizePolicy, QSlider, QSpacerItem, QSpinBox,
    QStatusBar, QVBoxLayout, QWidget)

from pyqtgraph import PlotWidget

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1280, 780)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutMain = QHBoxLayout(self.centralwidget)
        self.layoutMain.setSpacing(10)
        self.layoutMain.setObjectName(u"layoutMain")
        self.leftPanel = QWidget(self.centralwidget)
        self.leftPanel.setObjectName(u"leftPanel")
        self.leftPanel.setMinimumSize(QSize(300, 0))
        self.leftPanel.setMaximumSize(QSize(340, 16777215))
        self.layoutLeft = QVBoxLayout(self.leftPanel)
        self.layoutLeft.setObjectName(u"layoutLeft")
        self.layoutLeft.setContentsMargins(0, 0, 0, 0)
        self.layoutImages = QHBoxLayout()
        self.layoutImages.setObjectName(u"layoutImages")
        self.lblAvatar = QLabel(self.leftPanel)
        self.lblAvatar.setObjectName(u"lblAvatar")
        self.lblAvatar.setMinimumSize(QSize(0, 120))
        self.lblAvatar.setMaximumSize(QSize(16777215, 120))
        self.lblAvatar.setStyleSheet(u"border: 2px dashed gray; border-radius: 8px;")
        self.lblAvatar.setAlignment(Qt.AlignCenter)

        self.layoutImages.addWidget(self.lblAvatar)

        self.lblLogo = QLabel(self.leftPanel)
        self.lblLogo.setObjectName(u"lblLogo")
        self.lblLogo.setMinimumSize(QSize(0, 120))
        self.lblLogo.setMaximumSize(QSize(16777215, 120))
        self.lblLogo.setStyleSheet(u"border: 2px dashed gray; border-radius: 8px;")
        self.lblLogo.setAlignment(Qt.AlignCenter)

        self.layoutImages.addWidget(self.lblLogo)


        self.layoutLeft.addLayout(self.layoutImages)

        self.groupConnection = QGroupBox(self.leftPanel)
        self.groupConnection.setObjectName(u"groupConnection")
        self.formConnection = QFormLayout(self.groupConnection)
        self.formConnection.setObjectName(u"formConnection")
        self.labelPort = QLabel(self.groupConnection)
        self.labelPort.setObjectName(u"labelPort")

        self.formConnection.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelPort)

        self.comboPort = QComboBox(self.groupConnection)
        self.comboPort.setObjectName(u"comboPort")

        self.formConnection.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboPort)

        self.labelBaud = QLabel(self.groupConnection)
        self.labelBaud.setObjectName(u"labelBaud")

        self.formConnection.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelBaud)

        self.comboBaud = QComboBox(self.groupConnection)
        self.comboBaud.addItem("")
        self.comboBaud.addItem("")
        self.comboBaud.addItem("")
        self.comboBaud.setObjectName(u"comboBaud")

        self.formConnection.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboBaud)

        self.checkSimulation = QCheckBox(self.groupConnection)
        self.checkSimulation.setObjectName(u"checkSimulation")
        self.checkSimulation.setChecked(True)

        self.formConnection.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.checkSimulation)

        self.btnRefreshPort = QPushButton(self.groupConnection)
        self.btnRefreshPort.setObjectName(u"btnRefreshPort")

        self.formConnection.setWidget(3, QFormLayout.ItemRole.LabelRole, self.btnRefreshPort)

        self.btnConnect = QPushButton(self.groupConnection)
        self.btnConnect.setObjectName(u"btnConnect")

        self.formConnection.setWidget(3, QFormLayout.ItemRole.FieldRole, self.btnConnect)


        self.layoutLeft.addWidget(self.groupConnection)

        self.groupFan = QGroupBox(self.leftPanel)
        self.groupFan.setObjectName(u"groupFan")
        self.layoutFan = QVBoxLayout(self.groupFan)
        self.layoutFan.setObjectName(u"layoutFan")
        self.layoutMode = QHBoxLayout()
        self.layoutMode.setObjectName(u"layoutMode")
        self.radioManual = QRadioButton(self.groupFan)
        self.radioManual.setObjectName(u"radioManual")
        self.radioManual.setChecked(True)

        self.layoutMode.addWidget(self.radioManual)

        self.radioAuto = QRadioButton(self.groupFan)
        self.radioAuto.setObjectName(u"radioAuto")

        self.layoutMode.addWidget(self.radioAuto)


        self.layoutFan.addLayout(self.layoutMode)

        self.sliderFan = QSlider(self.groupFan)
        self.sliderFan.setObjectName(u"sliderFan")
        self.sliderFan.setMinimum(0)
        self.sliderFan.setMaximum(100)
        self.sliderFan.setValue(0)
        self.sliderFan.setOrientation(Qt.Horizontal)
        self.sliderFan.setTickPosition(QSlider.TicksBelow)
        self.sliderFan.setTickInterval(10)

        self.layoutFan.addWidget(self.sliderFan)

        self.lblFanValue = QLabel(self.groupFan)
        self.lblFanValue.setObjectName(u"lblFanValue")
        self.lblFanValue.setAlignment(Qt.AlignCenter)
        self.lblFanValue.setStyleSheet(u"font-size: 16pt; font-weight: bold;")

        self.layoutFan.addWidget(self.lblFanValue)


        self.layoutLeft.addWidget(self.groupFan)

        self.groupThreshold = QGroupBox(self.leftPanel)
        self.groupThreshold.setObjectName(u"groupThreshold")
        self.formThreshold = QFormLayout(self.groupThreshold)
        self.formThreshold.setObjectName(u"formThreshold")
        self.labelTempMax = QLabel(self.groupThreshold)
        self.labelTempMax.setObjectName(u"labelTempMax")

        self.formThreshold.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelTempMax)

        self.spinTempMax = QDoubleSpinBox(self.groupThreshold)
        self.spinTempMax.setObjectName(u"spinTempMax")
        self.spinTempMax.setMinimum(0.000000000000000)
        self.spinTempMax.setMaximum(100.000000000000000)
        self.spinTempMax.setSingleStep(0.500000000000000)
        self.spinTempMax.setValue(32.000000000000000)

        self.formThreshold.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spinTempMax)

        self.labelCo2Max = QLabel(self.groupThreshold)
        self.labelCo2Max.setObjectName(u"labelCo2Max")

        self.formThreshold.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelCo2Max)

        self.spinCo2Max = QSpinBox(self.groupThreshold)
        self.spinCo2Max.setObjectName(u"spinCo2Max")
        self.spinCo2Max.setMinimum(400)
        self.spinCo2Max.setMaximum(5000)
        self.spinCo2Max.setSingleStep(50)
        self.spinCo2Max.setValue(1200)

        self.formThreshold.setWidget(1, QFormLayout.ItemRole.FieldRole, self.spinCo2Max)


        self.layoutLeft.addWidget(self.groupThreshold)

        self.groupPredict = QGroupBox(self.leftPanel)
        self.groupPredict.setObjectName(u"groupPredict")
        self.formPredict = QFormLayout(self.groupPredict)
        self.formPredict.setObjectName(u"formPredict")
        self.labelHorizon = QLabel(self.groupPredict)
        self.labelHorizon.setObjectName(u"labelHorizon")

        self.formPredict.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelHorizon)

        self.comboHorizon = QComboBox(self.groupPredict)
        self.comboHorizon.addItem("")
        self.comboHorizon.addItem("")
        self.comboHorizon.addItem("")
        self.comboHorizon.setObjectName(u"comboHorizon")

        self.formPredict.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboHorizon)

        self.checkShowPrediction = QCheckBox(self.groupPredict)
        self.checkShowPrediction.setObjectName(u"checkShowPrediction")
        self.checkShowPrediction.setChecked(True)

        self.formPredict.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.checkShowPrediction)


        self.layoutLeft.addWidget(self.groupPredict)

        self.groupData = QGroupBox(self.leftPanel)
        self.groupData.setObjectName(u"groupData")
        self.gridData = QGridLayout(self.groupData)
        self.gridData.setObjectName(u"gridData")
        self.btnStart = QPushButton(self.groupData)
        self.btnStart.setObjectName(u"btnStart")

        self.gridData.addWidget(self.btnStart, 0, 0, 1, 1)

        self.btnStop = QPushButton(self.groupData)
        self.btnStop.setObjectName(u"btnStop")

        self.gridData.addWidget(self.btnStop, 0, 1, 1, 1)

        self.btnClear = QPushButton(self.groupData)
        self.btnClear.setObjectName(u"btnClear")

        self.gridData.addWidget(self.btnClear, 1, 0, 1, 1)

        self.btnExport = QPushButton(self.groupData)
        self.btnExport.setObjectName(u"btnExport")

        self.gridData.addWidget(self.btnExport, 1, 1, 1, 1)


        self.layoutLeft.addWidget(self.groupData)

        self.spacerLeft = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutLeft.addItem(self.spacerLeft)


        self.layoutMain.addWidget(self.leftPanel)

        self.rightPanel = QWidget(self.centralwidget)
        self.rightPanel.setObjectName(u"rightPanel")
        self.layoutRight = QVBoxLayout(self.rightPanel)
        self.layoutRight.setObjectName(u"layoutRight")
        self.layoutRight.setContentsMargins(0, 0, 0, 0)
        self.layoutCards = QHBoxLayout()
        self.layoutCards.setObjectName(u"layoutCards")
        self.cardTemp = QGroupBox(self.rightPanel)
        self.cardTemp.setObjectName(u"cardTemp")
        self.layoutCardTemp = QVBoxLayout(self.cardTemp)
        self.layoutCardTemp.setObjectName(u"layoutCardTemp")
        self.lblTempValue = QLabel(self.cardTemp)
        self.lblTempValue.setObjectName(u"lblTempValue")
        self.lblTempValue.setAlignment(Qt.AlignCenter)
        self.lblTempValue.setStyleSheet(u"font-size: 24pt; font-weight: bold;")

        self.layoutCardTemp.addWidget(self.lblTempValue)


        self.layoutCards.addWidget(self.cardTemp)

        self.cardCo2 = QGroupBox(self.rightPanel)
        self.cardCo2.setObjectName(u"cardCo2")
        self.layoutCardCo2 = QVBoxLayout(self.cardCo2)
        self.layoutCardCo2.setObjectName(u"layoutCardCo2")
        self.lblCo2Value = QLabel(self.cardCo2)
        self.lblCo2Value.setObjectName(u"lblCo2Value")
        self.lblCo2Value.setAlignment(Qt.AlignCenter)
        self.lblCo2Value.setStyleSheet(u"font-size: 24pt; font-weight: bold;")

        self.layoutCardCo2.addWidget(self.lblCo2Value)


        self.layoutCards.addWidget(self.cardCo2)

        self.cardQuality = QGroupBox(self.rightPanel)
        self.cardQuality.setObjectName(u"cardQuality")
        self.layoutCardQuality = QVBoxLayout(self.cardQuality)
        self.layoutCardQuality.setObjectName(u"layoutCardQuality")
        self.lblQuality = QLabel(self.cardQuality)
        self.lblQuality.setObjectName(u"lblQuality")
        self.lblQuality.setAlignment(Qt.AlignCenter)
        self.lblQuality.setStyleSheet(u"font-size: 20pt; font-weight: bold;")

        self.layoutCardQuality.addWidget(self.lblQuality)

        self.lblAdvice = QLabel(self.cardQuality)
        self.lblAdvice.setObjectName(u"lblAdvice")
        self.lblAdvice.setAlignment(Qt.AlignCenter)
        self.lblAdvice.setWordWrap(True)

        self.layoutCardQuality.addWidget(self.lblAdvice)


        self.layoutCards.addWidget(self.cardQuality)


        self.layoutRight.addLayout(self.layoutCards)

        self.plotTemp = PlotWidget(self.rightPanel)
        self.plotTemp.setObjectName(u"plotTemp")
        self.plotTemp.setMinimumSize(QSize(0, 140))

        self.layoutRight.addWidget(self.plotTemp)

        self.plotCo2 = PlotWidget(self.rightPanel)
        self.plotCo2.setObjectName(u"plotCo2")
        self.plotCo2.setMinimumSize(QSize(0, 140))

        self.layoutRight.addWidget(self.plotCo2)

        self.plotPredict = PlotWidget(self.rightPanel)
        self.plotPredict.setObjectName(u"plotPredict")
        self.plotPredict.setMinimumSize(QSize(0, 140))

        self.layoutRight.addWidget(self.plotPredict)


        self.layoutMain.addWidget(self.rightPanel)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Gi\u00e1m s\u00e1t nhi\u1ec7t \u0111\u1ed9 - CO2 v\u00e0 \u0111i\u1ec1u khi\u1ec3n qu\u1ea1t", None))
        self.lblAvatar.setText("")
        self.lblLogo.setText("")
        self.groupConnection.setTitle(QCoreApplication.translate("MainWindow", u"K\u1ebft n\u1ed1i", None))
        self.labelPort.setText(QCoreApplication.translate("MainWindow", u"C\u1ed5ng COM:", None))
        self.labelBaud.setText(QCoreApplication.translate("MainWindow", u"Baudrate:", None))
        self.comboBaud.setItemText(0, QCoreApplication.translate("MainWindow", u"9600", None))
        self.comboBaud.setItemText(1, QCoreApplication.translate("MainWindow", u"57600", None))
        self.comboBaud.setItemText(2, QCoreApplication.translate("MainWindow", u"115200", None))

        self.checkSimulation.setText(QCoreApplication.translate("MainWindow", u"Ch\u1ebf \u0111\u1ed9 m\u00f4 ph\u1ecfng (kh\u00f4ng c\u1ea7n ph\u1ea7n c\u1ee9ng)", None))
        self.btnRefreshPort.setText(QCoreApplication.translate("MainWindow", u"L\u00e0m m\u1edbi", None))
        self.btnConnect.setText(QCoreApplication.translate("MainWindow", u"K\u1ebft n\u1ed1i", None))
        self.groupFan.setTitle(QCoreApplication.translate("MainWindow", u"\u0110i\u1ec1u khi\u1ec3n qu\u1ea1t", None))
        self.radioManual.setText(QCoreApplication.translate("MainWindow", u"Th\u1ee7 c\u00f4ng", None))
        self.radioAuto.setText(QCoreApplication.translate("MainWindow", u"T\u1ef1 \u0111\u1ed9ng", None))
        self.lblFanValue.setText(QCoreApplication.translate("MainWindow", u"T\u1ed1c \u0111\u1ed9 qu\u1ea1t: 0 %", None))
        self.groupThreshold.setTitle(QCoreApplication.translate("MainWindow", u"Ng\u01b0\u1ee1ng c\u1ea3nh b\u00e1o", None))
        self.labelTempMax.setText(QCoreApplication.translate("MainWindow", u"Nhi\u1ec7t \u0111\u1ed9 t\u1ed1i \u0111a (\u00b0C):", None))
        self.labelCo2Max.setText(QCoreApplication.translate("MainWindow", u"CO2 t\u1ed1i \u0111a (ppm):", None))
        self.groupPredict.setTitle(QCoreApplication.translate("MainWindow", u"D\u1ef1 \u0111o\u00e1n", None))
        self.labelHorizon.setText(QCoreApplication.translate("MainWindow", u"D\u1ef1 \u0111o\u00e1n tr\u01b0\u1edbc:", None))
        self.comboHorizon.setItemText(0, QCoreApplication.translate("MainWindow", u"1 ph\u00fat", None))
        self.comboHorizon.setItemText(1, QCoreApplication.translate("MainWindow", u"3 ph\u00fat", None))
        self.comboHorizon.setItemText(2, QCoreApplication.translate("MainWindow", u"5 ph\u00fat", None))

        self.checkShowPrediction.setText(QCoreApplication.translate("MainWindow", u"Hi\u1ec3n th\u1ecb \u0111\u01b0\u1eddng d\u1ef1 \u0111o\u00e1n", None))
        self.groupData.setTitle(QCoreApplication.translate("MainWindow", u"D\u1eef li\u1ec7u", None))
        self.btnStart.setText(QCoreApplication.translate("MainWindow", u"B\u1eaft \u0111\u1ea7u", None))
        self.btnStop.setText(QCoreApplication.translate("MainWindow", u"D\u1eebng", None))
        self.btnClear.setText(QCoreApplication.translate("MainWindow", u"X\u00f3a bi\u1ec3u \u0111\u1ed3", None))
        self.btnExport.setText(QCoreApplication.translate("MainWindow", u"Xu\u1ea5t CSV", None))
        self.cardTemp.setTitle(QCoreApplication.translate("MainWindow", u"Nhi\u1ec7t \u0111\u1ed9 hi\u1ec7n t\u1ea1i", None))
        self.lblTempValue.setText(QCoreApplication.translate("MainWindow", u"-- \u00b0C", None))
        self.cardCo2.setTitle(QCoreApplication.translate("MainWindow", u"N\u1ed3ng \u0111\u1ed9 CO2 hi\u1ec7n t\u1ea1i", None))
        self.lblCo2Value.setText(QCoreApplication.translate("MainWindow", u"-- ppm", None))
        self.cardQuality.setTitle(QCoreApplication.translate("MainWindow", u"M\u1ee9c CO2 / ch\u1ea5t l\u01b0\u1ee3ng kh\u00f4ng kh\u00ed", None))
        self.lblQuality.setText(QCoreApplication.translate("MainWindow", u"--", None))
        self.lblAdvice.setText("")
    # retranslateUi


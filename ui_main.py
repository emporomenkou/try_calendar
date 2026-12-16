# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_clean.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.content_frame = QFrame(self.centralwidget)
        self.content_frame.setObjectName(u"content_frame")
        self.verticalLayout_2 = QVBoxLayout(self.content_frame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.top_frame = QFrame(self.content_frame)
        self.top_frame.setObjectName(u"top_frame")
        self.top_frame.setMinimumSize(QSize(0, 0))
        self.top_frame.setMaximumSize(QSize(16777215, 50))
        self.horizontalLayout = QHBoxLayout(self.top_frame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.prevBtn = QPushButton(self.top_frame)
        self.prevBtn.setObjectName(u"prevBtn")

        self.horizontalLayout.addWidget(self.prevBtn)

        self.date = QLabel(self.top_frame)
        self.date.setObjectName(u"date")
        self.date.setMaximumSize(QSize(16777215, 50))
        self.date.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.date)

        self.nextBtn = QPushButton(self.top_frame)
        self.nextBtn.setObjectName(u"nextBtn")

        self.horizontalLayout.addWidget(self.nextBtn)


        self.verticalLayout_2.addWidget(self.top_frame)

        self.chisla = QFrame(self.content_frame)
        self.chisla.setObjectName(u"chisla")
        self.chisla.setMinimumSize(QSize(0, 0))
        self.chisla.setMaximumSize(QSize(16777215, 250))
        self.verticalLayout = QVBoxLayout(self.chisla)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton = QPushButton(self.chisla)
        self.pushButton.setObjectName(u"pushButton")

        self.horizontalLayout_2.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.chisla)
        self.pushButton_2.setObjectName(u"pushButton_2")

        self.horizontalLayout_2.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.chisla)
        self.pushButton_3.setObjectName(u"pushButton_3")

        self.horizontalLayout_2.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.chisla)
        self.pushButton_4.setObjectName(u"pushButton_4")

        self.horizontalLayout_2.addWidget(self.pushButton_4)

        self.pushButton_5 = QPushButton(self.chisla)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.horizontalLayout_2.addWidget(self.pushButton_5)

        self.pushButton_6 = QPushButton(self.chisla)
        self.pushButton_6.setObjectName(u"pushButton_6")

        self.horizontalLayout_2.addWidget(self.pushButton_6)

        self.pushButton_7 = QPushButton(self.chisla)
        self.pushButton_7.setObjectName(u"pushButton_7")

        self.horizontalLayout_2.addWidget(self.pushButton_7)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pushButton_12 = QPushButton(self.chisla)
        self.pushButton_12.setObjectName(u"pushButton_12")

        self.horizontalLayout_3.addWidget(self.pushButton_12)

        self.pushButton_11 = QPushButton(self.chisla)
        self.pushButton_11.setObjectName(u"pushButton_11")

        self.horizontalLayout_3.addWidget(self.pushButton_11)

        self.pushButton_9 = QPushButton(self.chisla)
        self.pushButton_9.setObjectName(u"pushButton_9")

        self.horizontalLayout_3.addWidget(self.pushButton_9)

        self.pushButton_13 = QPushButton(self.chisla)
        self.pushButton_13.setObjectName(u"pushButton_13")

        self.horizontalLayout_3.addWidget(self.pushButton_13)

        self.pushButton_15 = QPushButton(self.chisla)
        self.pushButton_15.setObjectName(u"pushButton_15")

        self.horizontalLayout_3.addWidget(self.pushButton_15)

        self.pushButton_14 = QPushButton(self.chisla)
        self.pushButton_14.setObjectName(u"pushButton_14")

        self.horizontalLayout_3.addWidget(self.pushButton_14)

        self.pushButton_10 = QPushButton(self.chisla)
        self.pushButton_10.setObjectName(u"pushButton_10")

        self.horizontalLayout_3.addWidget(self.pushButton_10)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton_22 = QPushButton(self.chisla)
        self.pushButton_22.setObjectName(u"pushButton_22")

        self.horizontalLayout_4.addWidget(self.pushButton_22)

        self.pushButton_20 = QPushButton(self.chisla)
        self.pushButton_20.setObjectName(u"pushButton_20")

        self.horizontalLayout_4.addWidget(self.pushButton_20)

        self.pushButton_23 = QPushButton(self.chisla)
        self.pushButton_23.setObjectName(u"pushButton_23")

        self.horizontalLayout_4.addWidget(self.pushButton_23)

        self.pushButton_21 = QPushButton(self.chisla)
        self.pushButton_21.setObjectName(u"pushButton_21")

        self.horizontalLayout_4.addWidget(self.pushButton_21)

        self.pushButton_19 = QPushButton(self.chisla)
        self.pushButton_19.setObjectName(u"pushButton_19")

        self.horizontalLayout_4.addWidget(self.pushButton_19)

        self.pushButton_16 = QPushButton(self.chisla)
        self.pushButton_16.setObjectName(u"pushButton_16")

        self.horizontalLayout_4.addWidget(self.pushButton_16)

        self.pushButton_17 = QPushButton(self.chisla)
        self.pushButton_17.setObjectName(u"pushButton_17")

        self.horizontalLayout_4.addWidget(self.pushButton_17)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.pushButton_26 = QPushButton(self.chisla)
        self.pushButton_26.setObjectName(u"pushButton_26")

        self.horizontalLayout_5.addWidget(self.pushButton_26)

        self.pushButton_30 = QPushButton(self.chisla)
        self.pushButton_30.setObjectName(u"pushButton_30")

        self.horizontalLayout_5.addWidget(self.pushButton_30)

        self.pushButton_24 = QPushButton(self.chisla)
        self.pushButton_24.setObjectName(u"pushButton_24")

        self.horizontalLayout_5.addWidget(self.pushButton_24)

        self.pushButton_28 = QPushButton(self.chisla)
        self.pushButton_28.setObjectName(u"pushButton_28")

        self.horizontalLayout_5.addWidget(self.pushButton_28)

        self.pushButton_29 = QPushButton(self.chisla)
        self.pushButton_29.setObjectName(u"pushButton_29")

        self.horizontalLayout_5.addWidget(self.pushButton_29)

        self.pushButton_25 = QPushButton(self.chisla)
        self.pushButton_25.setObjectName(u"pushButton_25")

        self.horizontalLayout_5.addWidget(self.pushButton_25)

        self.pushButton_31 = QPushButton(self.chisla)
        self.pushButton_31.setObjectName(u"pushButton_31")

        self.horizontalLayout_5.addWidget(self.pushButton_31)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.pushButton_35 = QPushButton(self.chisla)
        self.pushButton_35.setObjectName(u"pushButton_35")

        self.horizontalLayout_6.addWidget(self.pushButton_35)

        self.pushButton_36 = QPushButton(self.chisla)
        self.pushButton_36.setObjectName(u"pushButton_36")

        self.horizontalLayout_6.addWidget(self.pushButton_36)

        self.pushButton_33 = QPushButton(self.chisla)
        self.pushButton_33.setObjectName(u"pushButton_33")

        self.horizontalLayout_6.addWidget(self.pushButton_33)

        self.pushButton_39 = QPushButton(self.chisla)
        self.pushButton_39.setObjectName(u"pushButton_39")

        self.horizontalLayout_6.addWidget(self.pushButton_39)

        self.pushButton_38 = QPushButton(self.chisla)
        self.pushButton_38.setObjectName(u"pushButton_38")

        self.horizontalLayout_6.addWidget(self.pushButton_38)

        self.pushButton_34 = QPushButton(self.chisla)
        self.pushButton_34.setObjectName(u"pushButton_34")

        self.horizontalLayout_6.addWidget(self.pushButton_34)

        self.pushButton_32 = QPushButton(self.chisla)
        self.pushButton_32.setObjectName(u"pushButton_32")

        self.horizontalLayout_6.addWidget(self.pushButton_32)


        self.verticalLayout.addLayout(self.horizontalLayout_6)


        self.verticalLayout_2.addWidget(self.chisla)

        self.lineEdit = QLineEdit(self.content_frame)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 100))

        self.verticalLayout_2.addWidget(self.lineEdit)


        self.verticalLayout_3.addWidget(self.content_frame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.prevBtn.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0435\u0434\u044b\u0434\u0443\u0449\u0438\u0439", None))
        self.prevBtn.setProperty(u"class", QCoreApplication.translate("MainWindow", u"top-buttons", None))
        self.date.setText(QCoreApplication.translate("MainWindow", u"\u043c\u0435\u0441\u044f\u0446 \u0433\u043e\u0434", None))
        self.nextBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043b\u0435\u0434\u0443\u044e\u0449\u0438\u0439", None))
        self.nextBtn.setProperty(u"class", QCoreApplication.translate("MainWindow", u"top-buttons", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_6.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_7.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_15.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_14.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_10.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_22.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_20.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_23.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_21.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_19.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_16.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_16.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_17.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_17.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_26.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_30.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_24.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_28.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_29.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_25.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_25.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_31.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_31.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_35.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_36.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_33.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_39.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_38.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_34.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_34.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
        self.pushButton_32.setText(QCoreApplication.translate("MainWindow", u"PushButton", None))
        self.pushButton_32.setProperty(u"class", QCoreApplication.translate("MainWindow", u"weekend", None))
    # retranslateUi


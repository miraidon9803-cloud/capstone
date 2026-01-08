from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QFileDialog


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.serbtn = QtWidgets.QPushButton(self.centralwidget)
        self.serbtn.setGeometry(QtCore.QRect(590, 310, 161, 71))
        self.serbtn.setObjectName("serbtn")
        self.serbtn.clicked.connect(self.server)
        self.clibtn = QtWidgets.QPushButton(self.centralwidget)
        self.clibtn.setGeometry(QtCore.QRect(590, 410, 161, 71))
        self.clibtn.setIconSize(QtCore.QSize(30, 30))
        self.clibtn.setAutoDefault(False)
        self.clibtn.setDefault(False)
        self.clibtn.setFlat(False)
        self.clibtn.setObjectName("clibtn")
        self.clibtn.clicked.connect(self.client)
        self.closetbtn = QtWidgets.QPushButton(self.centralwidget)
        self.closetbtn.setGeometry(QtCore.QRect(60, 510, 91, 31))
        self.closetbtn.setObjectName("closebtn")
        self.closetbtn.clicked.connect(self.close)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(190, 10, 171, 111))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(120, 110, 291, 331))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("../python/meta.png"))
        self.label_2.setObjectName("label_2")
        self.serbtn.raise_()
        self.clibtn.raise_()
        self.label.raise_()
        self.label_2.raise_()
        self.closetbtn.raise_()
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.serbtn.setText(_translate("MainWindow", "클라이언트실행"))
        self.clibtn.setText(_translate("MainWindow", "서버실행"))
        self.closetbtn.setText(_translate("MainWindow", "종료"))
        self.label.setText(_translate("MainWindow", "<html><head/><body><p><span style=\" font-size:28pt; font-weight:600; color:#000000;\">UDP 런처 </span></p></body></html>"))

    def close(self):
        question = QMessageBox.question(self, '질문 메세지 창', '정말 종료 하시겠습니까?', QMessageBox.Yes|QMessageBox.No, QMessageBox.No)

        if question == QMessageBox.Yes:
            super().close()

    def client(self):
        FileOpen = QFileDialog.getOpenFileName(self, 'Open client', 'Thread_udp_client.py')
        if FIleOpen[9] != "":
           os.system(FileOpen[0])

    def server(self):
        from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.serbtn = QtWidgets.QPushButton(self.centralwidget)
        self.serbtn.setGeometry(QtCore.QRect(590, 310, 161, 71))
        self.serbtn.setObjectName("serbtn")
        self.serbtn.clicked.connect(self.server)
        self.clibtn = QtWidgets.QPushButton(self.centralwidget)
        self.clibtn.setGeometry(QtCore.QRect(590, 410, 161, 71))
        self.clibtn.setIconSize(QtCore.QSize(30, 30))
        self.clibtn.setAutoDefault(False)
        self.clibtn.setDefault(False)
        self.clibtn.setFlat(False)
        self.clibtn.setObjectName("clibtn")
        self.clibtn.clicked.connect(self.client)
        self.closetbtn = QtWidgets.QPushButton(self.centralwidget)
        self.closetbtn.setGeometry(QtCore.QRect(60, 510, 91, 31))
        self.closetbtn.setObjectName("closebtn")
        self.closetbtn.clicked.connect(self.close)
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(190, 10, 171, 111))
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(120, 110, 291, 331))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("../python/meta.png"))
        self.label_2.setObjectName("label_2")
        self.serbtn.raise_()
        self.clibtn.raise_()
        self.label.raise_()
        self.label_2.raise_()
        self.closetbtn.raise_()
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.serbtn.setText(_translate("MainWindow", "클라이언트실행"))
        self.clibtn.setText(_translate("MainWindow", "서버실행"))
        self.closetbtn.setText(_translate("MainWindow", "종료"))
        self.label.setText(_translate("MainWindow", "<html><head/><body><p><span style=\" font-size:28pt; font-weight:600; color:#000000;\">UDP 런처 </span></p></body></html>"))

    def close(self):
        question = QMessageBox.question(self, '질문 메세지 창', '정말 종료 하시겠습니까?', QMessageBox.Yes|QMessageBox.No, QMessageBox.No)

        if question == QMessageBox.Yes:
            super().close()

    def client(self):
        FileOpen = QFileDialog.getOpenFileName(self, 'Open client', 'Thread_udp_client.py')
        if FIleOpen[9] != "":
           os.system(FileOpen[0])

    def server(self):
        FileOpen = QFileDialog.getOpenFileName(self, 'Open client', 'threading_UDP_chatserver.py')
        if FIleOpen[9] != "":
           os.system(FileOpen[0])



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())


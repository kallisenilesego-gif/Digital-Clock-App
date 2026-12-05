#Digital Clock
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import QTimer, QTime, Qt
#from PyQt5.Gui import QFont, QFontDatabase

class DigitalClock(QWidget):
  def __init__(self):
    super().__init__()
    self.time_label = QLabel(self)
    self.timer = QTimer(self)
    self.initUI()

  def initUI(self):
    self.setWindowTitle("Digital Clock")
    self.setGeometry(700, 300, 500, 150)
    vbox = QVBoxLayout()
    vbox.addWidget(self.time_label)
    self.setLayout(vbox)
    self.time_label.setAlignment(Qt.AlignCenter)
    self.time_label.setStyleSheet(
      "font-family: Arial;"
      "font-size: 150px;"
      "color: hsl(117, 100%, 54%);"
      )
    self.setStyleSheet("background-color: black;") 
    self.timer.timeout.connect(self.update_time) #timeout signal -> connect to update time
    self.timer.start(1000) #update every 1000 miliseconds
    self.update_time()
    #font_id =QFontDatabase.addApplicationFont("DS-DIGIT.TTF") 
    #font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
    #my_font = QFont(font_family, 150)
    #self.time_label.setFont(my_font)

  def update_time(self):
    current_time = QTime.currentTime().toString("hh:mm:ss AP")   
    self.time_label.setText(current_time)

def main():
  app = QApplication(sys.argv)
  clock = DigitalClock()
  clock.show()
  sys.exit(app.exec_())

if __name__ == "__main__":
  main()

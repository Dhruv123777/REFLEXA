# Neon Blue Futuristic — Beautified UI (Option C)
# ORIGINAL FILE: /mnt/data/ff83abd8-3715-4d6e-85ab-317422a52598.py
# This file keeps all original logic and data EXACTLY the same.
# Only the presentation (styles, fonts, spacing, colors) is changed to a neon-blue futuristic theme.

import sys, requests, os, webbrowser
from datetime import datetime
from math import sin, cos, pi
import pygame
import psutil
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QStackedWidget, QCalendarWidget,
    QSpinBox, QMessageBox, QComboBox, QScrollArea
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPixmap, QPainter, QPen, QColor

# Path to original uploaded file (kept for traceability)
ORIGINAL_FILE = "/mnt/data/ff83abd8-3715-4d6e-85ab-317422a52598.py"

API_KEY = "b81a369712ce45f53c26c412c595f3e2"
NEWS_API_KEY = "3c28875842a74990985d120726c3b2e2"  # Free NewsAPI key

# Ensure pygame mixer is initialized
try:
    pygame.mixer.init()
except Exception:
    pass

# ------------------ Helper classes (unchanged) ------------------
class ClickableLabel(QLabel):
    def __init__(self, text, search_query):
        super().__init__(text)
        self.search_query = search_query
        self.setStyleSheet("color: #ff66cc; text-decoration: underline;")
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            search_url = f"https://www.google.com/search?q={self.search_query.replace(' ', '+')}"
            webbrowser.open(search_url)
        super().mousePressEvent(event)

class NewsWidget(QWidget):
    def __init__(self, title, description, source, url, published_at):
        super().__init__()
        # Keep content identical but apply neon card colors
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(30,40,60,0.85);
                border: 1px solid rgba(102,224,255,0.14);
                border-radius: 10px;
                padding: 12px;
                margin: 6px;
            }
            QWidget:hover {
                background-color: rgba(36,48,70,0.95);
                border: 1px solid rgba(102,224,255,0.25);
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        title_label.setWordWrap(True)
        title_label.setStyleSheet("color: #9feaff; text-decoration: underline;")
        if url:
            title_label.setCursor(Qt.PointingHandCursor)
            title_label.mousePressEvent = lambda e: webbrowser.open(url)
        layout.addWidget(title_label)

        if description and description != "None":
            desc_label = QLabel(description)
            desc_label.setFont(QFont("Segoe UI", 10))
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet("color: #cfe6ff; margin-top: 4px;")
            layout.addWidget(desc_label)

        source_info = f"Source: {source}"
        if published_at:
            try:
                published_date = datetime.strptime(published_at, '%Y-%m-%dT%H:%M:%SZ')
                formatted_date = published_date.strftime('%b %d, %Y %H:%M')
                source_info += f" | {formatted_date}"
            except:
                pass

        source_label = QLabel(source_info)
        source_label.setFont(QFont("Segoe UI", 9))
        source_label.setStyleSheet("color: #7fffd4; margin-top: 6px;")
        layout.addWidget(source_label)

        self.setLayout(layout)

# ------------------ Main Window ------------------
class AssistantMain(QMainWindow):
    def apply_styles(self):
        # Full Cyberpunk Neon (Option C)
        self.setStyleSheet("""
            QMainWindow { background-color: #05070A; }
            QWidget { background-color: transparent; color: #d2faff; }

            #navButton {
                background-color: rgba(0, 30, 50, 0.8);
                border: 2px solid #00e5ff;
                border-radius: 8px;
                padding: 8px;
                color: #9feaff;
            }
            #navButton:hover {
                background-color: rgba(0, 50, 70, 0.9);
                border: 2px solid #33f6ff;
                color: white;
            }

            #actionBtn {
                background-color: rgba(0, 40, 60, 0.9);
                border: 1px solid #00caff;
                padding: 6px;
                border-radius: 6px;
                color: #aaf7ff;
            }
            #actionBtn:hover {
                background-color: rgba(0, 80, 120, 0.9);
                border: 1px solid #33f6ff;
                color: white;
            }

            QScrollArea {
                background-color: rgba(5,8,12,0.2);
                border: 2px solid rgba(0,200,255,0.3);
                border-radius: 10px;
            }
        """)
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Assistant")
        self.setGeometry(200, 100, 1000, 700)
        self.init_ui()
        # Apply the neon-blue futuristic styles (only UI changes)
        self.apply_styles()
        # ADD THIS LINE FOR FULL SCREEN:
        self.showFullScreen()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            # Toggle between full screen and normal window
            if self.isFullScreen():
                self.showNormal()  # Exit full screen
                self.setGeometry(200, 100, 1000, 700)  # Restore window size
            else:
                self.showFullScreen()  # Enter full screen
        else:
            super().keyPressEvent(event)

    def init_ui(self):
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)

        # Navigation buttons (original order and labels preserved)
        button_layout = QHBoxLayout()
        self.section_buttons = {}
        for section in ["Home", "Time Tools", "Diet Plans", "Music", "News", "Notes"]:
            btn = QPushButton(section)
            btn.setFont(QFont("Segoe UI", 13))
            btn.setCursor(Qt.PointingHandCursor)
            btn.setObjectName("navButton")
            self.section_buttons[section] = btn
            button_layout.addWidget(btn)
        main_layout.addLayout(button_layout)

        # Stack (original pages preserved exactly)
        self.stack = QStackedWidget()

        # Home
        self.page_home = self.create_home_section()
        self.stack.addWidget(self.page_home)
        self.section_buttons["Home"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_home))

        # Time Tools
        self.page_time_tools = self.create_time_tools_section()
        self.stack.addWidget(self.page_time_tools)
        self.section_buttons["Time Tools"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_time_tools))

        # Diet
        self.page_diet = self.create_diet_section()
        self.stack.addWidget(self.page_diet)
        self.section_buttons["Diet Plans"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_diet))

        # Music
        self.page_music = self.create_music_section()
        self.stack.addWidget(self.page_music)
        self.section_buttons["Music"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_music))

        # News
        self.page_news = self.create_news_section()
        self.stack.addWidget(self.page_news)
        self.section_buttons["News"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_news))

        # Notes
        self.page_notes = self.create_notes_section()
        self.stack.addWidget(self.page_notes)
        self.section_buttons["Notes"].clicked.connect(lambda: self.stack.setCurrentWidget(self.page_notes))

        main_layout.addWidget(self.stack)
        self.setCentralWidget(main_widget)

        # Start the time/weather updates
        self.update_time_weather()
        timer = QTimer(self)
        timer.timeout.connect(self.update_time_weather)
        timer.start(1000)

    # ---------------- HOME ----------------
    def create_home_section(self):
        widget = QWidget()
        layout = QVBoxLayout()

        greet = QLabel("HI BOSS 👋")
        greet.setFont(QFont("Segoe UI", 20, QFont.Bold))
        greet.setStyleSheet("color: #9feaff;")
        layout.addWidget(greet, alignment=Qt.AlignCenter)

        # Quotes (original data)
        self.quotes = [
            "Believe in yourself and all that you are.",
            "Push yourself, because no one else is going to do it for you.",
            "Success is not for the lazy.",
            "Great things never come from comfort zones.",
            "Dream it. Wish it. Do it.",
            "Don't stop when you're tired. Stop when you're done.",
            "The harder you work for something, the greater you'll feel when you achieve it.",
            "Wake up with determination. Go to bed with satisfaction.",
            "Little things make big days.",
            "Your only limit is your mind.",
            "Sweat is just fat crying.",
            "Your body can stand almost anything. It's your mind you have to convince.",
            "Don't wish for a good body, work for it.",
            "The pain you feel today will be the strength you feel tomorrow.",
            "Be stronger than your excuses.",
            "Train like a beast, look like a beauty.",
            "It never gets easier, you just get stronger.",
            "Go the extra mile. It's never crowded.",
            "Your future self will thank you.",
            "Fall in love with the process of becoming the best version of yourself."
        ]
        self.quote_index = 0
        self.quote_label = QLabel(self.quotes[self.quote_index])
        self.quote_label.setFont(QFont("Segoe UI", 14))
        self.quote_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(self.quote_label, alignment=Qt.AlignCenter)

        self.quote_timer = QTimer(self)
        self.quote_timer.timeout.connect(self.update_quote)
        self.quote_timer.start(8000)

        # Digital clock
        self.time_label = QLabel()
        self.time_label.setFont(QFont("Segoe UI", 16))
        self.time_label.setStyleSheet("color: #9feaff; font-weight:600;")
        layout.addWidget(self.time_label, alignment=Qt.AlignCenter)

        # Weather
        self.weather_label = QLabel("Fetching weather...")
        self.weather_label.setFont(QFont("Segoe UI", 14))
        self.weather_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(self.weather_label, alignment=Qt.AlignCenter)

        # Clock and performance layout
        clock_layout = QHBoxLayout()
        
        # Left side - Performance Metrics in Bright Neon Red
        performance_widget = QWidget()
        performance_layout = QVBoxLayout()
        
        performance_label = QLabel("📊 PERFORMANCE")
        performance_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        performance_label.setStyleSheet("color: #ff2222; font-weight: bold;")
        performance_layout.addWidget(performance_label)

        # CPU Usage
        self.cpu_label = QLabel("CPU: --%")
        self.cpu_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.cpu_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.cpu_label)

        # Memory Usage  
        self.memory_label = QLabel("RAM: --%")
        self.memory_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.memory_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.memory_label)

        # Disk Usage
        self.disk_label = QLabel("Disk: --%")
        self.disk_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.disk_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.disk_label)

        # Network Usage
        self.network_label = QLabel("Network: -- MB/s")
        self.network_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.network_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.network_label)

        # Temperature (if available)
        self.temp_label = QLabel("Temp: --°C")
        self.temp_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.temp_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.temp_label)

        # Processes
        self.processes_label = QLabel("Processes: --")
        self.processes_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        self.processes_label.setStyleSheet("color: #ff4444; font-weight: bold;")
        performance_layout.addWidget(self.processes_label)

        performance_layout.addStretch()
        performance_widget.setLayout(performance_layout)
        clock_layout.addWidget(performance_widget)

        # Center - Analog Clock
        self.clock_label = QLabel()
        self.clock_label.setFixedSize(250, 250)
        clock_layout.addWidget(self.clock_label, alignment=Qt.AlignCenter)

        # Right side - Empty space (removed robot)
        empty_widget = QWidget()
        empty_widget.setMinimumWidth(150)
        clock_layout.addWidget(empty_widget)

        layout.addLayout(clock_layout)

        # Calendar - NEON YELLOW THEME
        self.calendar = QCalendarWidget()
        self.calendar.setStyleSheet("""
            QCalendarWidget {
                background-color: rgba(20, 15, 5, 0.9);
                border: 2px solid #ffcc00;
                border-radius: 15px;
                color: #ffffcc;
                font-size: 14px;
            }
            
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(80, 60, 0, 0.9), 
                    stop:1 rgba(120, 90, 0, 0.9));
                border-bottom: 2px solid #ffcc00;
                border-top-left-radius: 13px;
                border-top-right-radius: 13px;
                padding: 8px;
                min-height: 40px;
            }
            
            QCalendarWidget QToolButton {
                color: #ffcc00;
                font-size: 14px;
                font-weight: bold;
                background: transparent;
                border: 1px solid rgba(255, 204, 0, 0.3);
                border-radius: 8px;
                padding: 6px 12px;
                margin: 2px;
            }
            
            QCalendarWidget QToolButton:hover {
                background: rgba(255, 204, 0, 0.2);
                border: 1px solid rgba(255, 204, 0, 0.6);
            }
            
            QCalendarWidget QSpinBox {
                background-color: rgba(40, 30, 10, 0.8);
                border: 1px solid rgba(255, 204, 0, 0.4);
                border-radius: 6px;
                color: #ffcc00;
                font-weight: bold;
                padding: 4px;
                min-width: 80px;
            }
            
            QCalendarWidget QAbstractItemView:enabled {
                background-color: rgba(25, 20, 10, 0.8);
                color: #ffff99;
                selection-background-color: rgba(255, 204, 0, 0.3);
                selection-color: #000000;
                outline: none;
                border: none;
                alternate-background-color: rgba(35, 30, 15, 0.6);
            }
            
            QCalendarWidget QAbstractItemView:disabled {
                color: rgba(150, 150, 100, 0.6);
            }
            
            QCalendarWidget QAbstractItemView:enabled:hover {
                background-color: rgba(45, 35, 20, 0.9);
            }
            
            /* Header row styling */
            QCalendarWidget QHeaderView::section {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(120, 90, 0, 0.8), 
                    stop:1 rgba(100, 70, 0, 0.8));
                color: #ffcc00;
                font-weight: bold;
                border: 1px solid rgba(255, 204, 0, 0.2);
                padding: 8px;
                font-size: 12px;
            }
            
            /* Today's date styling */
            QCalendarWidget QAbstractItemView:enabled:selected {
                background-color: rgba(255, 204, 0, 0.4);
                border: 2px solid #ffcc00;
                border-radius: 8px;
                color: #000000;
                font-weight: bold;
            }
        """)
        self.calendar.setGridVisible(True)
        self.calendar.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)
        layout.addWidget(self.calendar)

        # Performance monitor timer
        self.performance_timer = QTimer()
        self.performance_timer.timeout.connect(self.update_performance)
        self.performance_timer.start(2000)  # Update every 2 seconds

        # Initialize network stats
        self.last_net_io = psutil.net_io_counters()

        widget.setLayout(layout)
        return widget

    def update_performance(self):
        try:
            # CPU Usage
            cpu_percent = psutil.cpu_percent()
            self.cpu_label.setText(f"CPU: {cpu_percent:.1f}%")
            
            # Memory Usage
            memory = psutil.virtual_memory()
            memory_percent = memory.percent
            memory_gb = memory.used / (1024**3)
            self.memory_label.setText(f"RAM: {memory_percent:.1f}% ({memory_gb:.1f}GB)")
            
            # Disk Usage (root partition)
            disk = psutil.disk_usage('/')
            disk_percent = disk.percent
            disk_gb = disk.used / (1024**3)
            self.disk_label.setText(f"Disk: {disk_percent:.1f}% ({disk_gb:.1f}GB)")
            
            # Network Usage
            current_net_io = psutil.net_io_counters()
            bytes_sent = current_net_io.bytes_sent - self.last_net_io.bytes_sent
            bytes_recv = current_net_io.bytes_recv - self.last_net_io.bytes_recv
            mb_sent = bytes_sent / (1024*1024) / 2  # Divided by 2 for per-second
            mb_recv = bytes_recv / (1024*1024) / 2
            self.network_label.setText(f"Network: ↑{mb_sent:.1f} ↓{mb_recv:.1f} MB/s")
            self.last_net_io = current_net_io
            
            # Temperature (if available)
            try:
                temps = psutil.sensors_temperatures()
                if temps and 'coretemp' in temps:
                    core_temp = temps['coretemp'][0].current
                    self.temp_label.setText(f"Temp: {core_temp:.1f}°C")
                else:
                    self.temp_label.setText("Temp: N/A")
            except:
                self.temp_label.setText("Temp: --°C")
            
            # Process Count
            processes = len(psutil.pids())
            self.processes_label.setText(f"Processes: {processes}")
            
        except Exception as e:
            print(f"Performance update error: {e}")

    def auto_scroll_news(self):
        scroll_area = self.page_news.findChild(QScrollArea)
        if scroll_area:
            bar = scroll_area.verticalScrollBar()
            if bar.value() >= bar.maximum():
                bar.setValue(0)
            else:
                # FASTER SCROLLING - increased from 1 pixel to 3 pixels per tick
                bar.setValue(bar.value() + 15)

    # ---------------- TIME TOOLS ----------------
    def create_time_tools_section(self):
        widget = QWidget()
        layout = QVBoxLayout()

        # Stopwatch
        sw_label = QLabel("⏱ Stopwatch")
        sw_label.setFont(QFont("Segoe UI", 16))
        sw_label.setStyleSheet("color: #9feaff;")
        layout.addWidget(sw_label, alignment=Qt.AlignCenter)

        self.sw_time = 0
        self.sw_running = False
        self.sw_display = QLabel("00:00:00")
        self.sw_display.setFont(QFont("Segoe UI", 20))
        self.sw_display.setStyleSheet("color:#66e0ff; font-weight:600;")
        layout.addWidget(self.sw_display, alignment=Qt.AlignCenter)

        sw_buttons = QHBoxLayout()
        btn_start = QPushButton("Start")
        btn_stop = QPushButton("Stop")
        btn_reset = QPushButton("Reset")
        for b in (btn_start, btn_stop, btn_reset):
            b.setFont(QFont("Segoe UI", 12))
            b.setCursor(Qt.PointingHandCursor)
            b.setObjectName("actionBtn")
        sw_buttons.addWidget(btn_start)
        sw_buttons.addWidget(btn_stop)
        sw_buttons.addWidget(btn_reset)
        layout.addLayout(sw_buttons)

        btn_start.clicked.connect(self.start_stopwatch)
        btn_stop.clicked.connect(self.stop_stopwatch)
        btn_reset.clicked.connect(self.reset_stopwatch)

        self.sw_timer = QTimer()
        self.sw_timer.timeout.connect(self.update_stopwatch)

        # Timer
        t_label = QLabel("⏲ Timer")
        t_label.setFont(QFont("Segoe UI", 16))
        t_label.setStyleSheet("color: #9feaff;")
        layout.addWidget(t_label, alignment=Qt.AlignCenter)

        timer_layout = QHBoxLayout()
        self.timer_min = QSpinBox(); self.timer_min.setRange(0, 59); self.timer_min.setPrefix("Min: ")
        self.timer_sec = QSpinBox(); self.timer_sec.setRange(0, 59); self.timer_sec.setPrefix("Sec: ")
        self.timer_min.setFont(QFont("Segoe UI", 12)); self.timer_sec.setFont(QFont("Segoe UI", 12))
        timer_layout.addWidget(self.timer_min)
        timer_layout.addWidget(self.timer_sec)
        layout.addLayout(timer_layout)

        self.timer_display = QLabel("00:00")
        self.timer_display.setFont(QFont("Segoe UI", 20))
        self.timer_display.setStyleSheet("color:#66e0ff; font-weight:600;")
        layout.addWidget(self.timer_display, alignment=Qt.AlignCenter)

        btn_timer_start = QPushButton("Start Timer")
        btn_timer_start.setFont(QFont("Segoe UI", 12))
        btn_timer_start.setObjectName("actionBtn")
        layout.addWidget(btn_timer_start, alignment=Qt.AlignCenter)
        btn_timer_start.clicked.connect(self.start_timer)

        self.timer_countdown = QTimer()
        self.timer_countdown.timeout.connect(self.update_timer)

        # Alarm
        a_label = QLabel("⏰ Alarm")
        a_label.setFont(QFont("Segoe UI", 16))
        a_label.setStyleSheet("color: #9feaff;")
        layout.addWidget(a_label, alignment=Qt.AlignCenter)

        alarm_layout = QHBoxLayout()
        self.alarm_hour = QSpinBox(); self.alarm_hour.setRange(0, 23); self.alarm_hour.setPrefix("Hour: ")
        self.alarm_min = QSpinBox(); self.alarm_min.setRange(0, 59); self.alarm_min.setPrefix("Min: ")
        alarm_layout.addWidget(self.alarm_hour)
        alarm_layout.addWidget(self.alarm_min)
        layout.addLayout(alarm_layout)

        btn_set_alarm = QPushButton("Set Alarm")
        btn_set_alarm.setFont(QFont("Segoe UI", 12))
        btn_set_alarm.setObjectName("actionBtn")
        layout.addWidget(btn_set_alarm, alignment=Qt.AlignCenter)
        btn_set_alarm.clicked.connect(self.set_alarm)

        self.alarm_timer = QTimer()
        self.alarm_timer.timeout.connect(self.check_alarm)
        self.alarm_timer.start(1000)

        widget.setLayout(layout)
        return widget

    # ---------------- DIET ----------------
    def create_diet_section(self):
        widget = QWidget()
        layout = QVBoxLayout()
        title = QLabel("🥗 Weekly Indian Diet Plans")
        title.setFont(QFont("Segoe UI", 16))
        title.setStyleSheet("color: #9feaff;")
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Diet data (unchanged)
        veg_plan = {
            "Mon": ["Breakfast: Poha", "Lunch: Dal, Roti, Sabzi", "Dinner: Veg Pulao"],
            "Tue": ["Breakfast: Idli-Sambar", "Lunch: Rajma-Chawal", "Dinner: Palak Paneer with Roti"],
            "Wed": ["Breakfast: Upma", "Lunch: Chole-Bhature", "Dinner: Veg Biryani"],
            "Thu": ["Breakfast: Paratha with Curd", "Lunch: Khichdi", "Dinner: Aloo-Gobi with Roti"],
            "Fri": ["Breakfast: Dhokla", "Lunch: Veg Pulao", "Dinner: Matar Paneer with Roti"],
            "Sat": ["Breakfast: Poori-Sabzi", "Lunch: Dal Tadka, Rice", "Dinner: Stuffed Paratha"],
            "Sun": ["Breakfast: Aloo Paratha", "Lunch: Masala Dosa", "Dinner: Paneer Butter Masala"]
        }

        nonveg_plan = {
            "Mon": ["Breakfast: Omelette", "Lunch: Chicken Curry with Rice", "Dinner: Fish Fry"],
            "Tue": ["Breakfast: Boiled Eggs", "Lunch: Mutton Curry with Rice", "Dinner: Butter Chicken with Naan"],
            "Wed": ["Breakfast: Chicken Sandwich", "Lunch: Egg Curry with Rice", "Dinner: Fish Curry"],
            "Thu": ["Breakfast: Scrambled Eggs", "Lunch: Chicken Biryani", "Dinner: Keema Matar"],
            "Fri": ["Breakfast: Egg Paratha", "Lunch: Prawn Curry with Rice", "Dinner: Chicken Korma"],
            "Sat": ["Breakfast: Boiled Eggs", "Lunch: Mutton Biryani", "Dinner: Tandoori Chicken"],
            "Sun": ["Breakfast: Omelette", "Lunch: Fish Biryani", "Dinner: Chicken Butter Masala"]
        }

        vegan_plan = {
            "Mon": ["Breakfast: Smoothie", "Lunch: Dal-Rice", "Dinner: Veg Curry"],
            "Tue": ["Breakfast: Sprouts Salad", "Lunch: Rajma-Rice", "Dinner: Veg Biryani"],
            "Wed": ["Breakfast: Peanut Butter Toast", "Lunch: Chole with Rice", "Dinner: Veg Pulao"],
            "Thu": ["Breakfast: Oats", "Lunch: Khichdi", "Dinner: Aloo-Gobi"],
            "Fri": ["Breakfast: Upma", "Lunch: Veg Sandwich", "Dinner: Tofu Curry"],
            "Sat": ["Breakfast: Poha", "Lunch: Dal Tadka with Rice", "Dinner: Veg Stew"],
            "Sun": ["Breakfast: Dosa", "Lunch: Veg Curry with Rice", "Dinner: Veg Biryani"]
        }

        # Vegetarian
        veg_label = QLabel("Vegetarian Plan")
        veg_label.setFont(QFont("Segoe UI", 14))
        veg_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(veg_label)
        for day, meals in veg_plan.items():
            meal_text = f"{day}: " + " | ".join(meals)
            # Create search query with all meals for the day
            search_query = f"{day} vegetarian diet {meals[0]} {meals[1]} {meals[2]} recipe"
            clickable_label = ClickableLabel(meal_text, search_query)
            layout.addWidget(clickable_label)

        layout.addWidget(QLabel(""))  # Spacer

        # Non-Vegetarian
        nonveg_label = QLabel("Non-Vegetarian Plan")
        nonveg_label.setFont(QFont("Segoe UI", 14))
        nonveg_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(nonveg_label)
        for day, meals in nonveg_plan.items():
            meal_text = f"{day}: " + " | ".join(meals)
            # Create search query with all meals for the day
            search_query = f"{day} non-vegetarian diet {meals[0]} {meals[1]} {meals[2]} recipe"
            clickable_label = ClickableLabel(meal_text, search_query)
            layout.addWidget(clickable_label)

        layout.addWidget(QLabel(""))  # Spacer

        # Vegan
        vegan_label = QLabel("Vegan Plan")
        vegan_label.setFont(QFont("Segoe UI", 14))
        vegan_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(vegan_label)
        for day, meals in vegan_plan.items():
            meal_text = f"{day}: " + " | ".join(meals)
            # Create search query with all meals for the day
            search_query = f"{day} vegan diet {meals[0]} {meals[1]} {meals[2]} recipe"
            clickable_label = ClickableLabel(meal_text, search_query)
            layout.addWidget(clickable_label)

        widget.setLayout(layout)
        return widget

    # ---------------- MUSIC ----------------
    def create_music_section(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("🎵 Music & Fitness Motivation")
        title.setFont(QFont("Segoe UI", 16))
        title.setStyleSheet("color: #9feaff;")
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Fitness Motivation Pictures Slideshow
        slideshow_label = QLabel("🏋️ Fitness Motivation Pictures")
        slideshow_label.setFont(QFont("Segoe UI", 14))
        slideshow_label.setStyleSheet("color: #cfe9ff;")
        layout.addWidget(slideshow_label)

        # Image display label
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumSize(600, 400)
        self.image_label.setStyleSheet("border: 2px solid rgba(102,224,255,0.12); padding: 10px; background: rgba(10,14,20,0.6);")
        layout.addWidget(self.image_label)

        # Get list of JPG images from fitness_motivation_pictures folder
        self.image_folder = "fitness_motivation_pictures"
        self.images = []
        if os.path.exists(self.image_folder):
            self.images = [f for f in os.listdir(self.image_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if self.images:
            self.current_image_index = 0
            self.display_current_image()
            
            # Timer for slideshow
            self.slideshow_timer = QTimer()
            self.slideshow_timer.timeout.connect(self.next_image)
            self.slideshow_timer.start(5000)  # 5 seconds
        else:
            no_images_label = QLabel("No images found in fitness_motivation_pictures folder")
            no_images_label.setAlignment(Qt.AlignCenter)
            no_images_label.setStyleSheet("color:#cfe9ff;")
            layout.addWidget(no_images_label)

        # Music Player Section - FIXED TO SHOW MUSIC FILES PROPERLY
        music_label = QLabel("🎵 Music Player")
        music_label.setFont(QFont("Segoe UI", 14))
        music_label.setStyleSheet("color:#cfe9ff;")
        layout.addWidget(music_label)

        # Create music folder if it doesn't exist
        if not os.path.exists("music"):
            os.makedirs("music")
            info_label = QLabel("'music' folder created. Please add your music files (.mp3, .wav) to the 'music' folder.")
            info_label.setWordWrap(True)
            info_label.setStyleSheet("color: #ffcc00; background: rgba(255,204,0,0.1); padding: 10px; border-radius: 5px;")
            layout.addWidget(info_label)

        # Dropdown for music files - FIXED FILE DETECTION
        self.music_dropdown = QComboBox()
        self.music_dropdown.setStyleSheet("""
            QComboBox {
                background-color: rgba(20, 30, 45, 0.8);
                border: 1px solid rgba(102, 224, 255, 0.4);
                border-radius: 6px;
                color: #9feaff;
                padding: 8px;
                font-size: 12px;
            }
            QComboBox::drop-down {
                border: none;
            }
            QComboBox QAbstractItemView {
                background-color: rgba(20, 30, 45, 0.9);
                border: 1px solid rgba(102, 224, 255, 0.4);
                color: #9feaff;
                selection-background-color: rgba(102, 224, 255, 0.3);
            }
        """)
        
        # Scan for music files with better error handling
        music_files = []
        music_extensions = ('.mp3', '.wav', '.ogg', '.m4a', '.flac')
        
        if os.path.exists("music"):
            try:
                for file in os.listdir("music"):
                    if file.lower().endswith(music_extensions):
                        music_files.append(file)
            except Exception as e:
                print(f"Error reading music folder: {e}")
        
        if music_files:
            self.music_dropdown.addItems(sorted(music_files))
            status_text = f"Found {len(music_files)} music file(s)"
        else:
            self.music_dropdown.addItem("No music files found")
            status_text = "No music files found in 'music' folder"
        
        # Status label to show what files were found
        music_status = QLabel(status_text)
        music_status.setFont(QFont("Segoe UI", 10))
        music_status.setStyleSheet("color: #7fffd4;")
        layout.addWidget(QLabel("Select Music:"))
        layout.addWidget(self.music_dropdown)
        layout.addWidget(music_status)

        # Play / Stop buttons
        btn_layout = QHBoxLayout()
        btn_play = QPushButton("Play")
        btn_stop = QPushButton("Stop")
        btn_pause = QPushButton("Pause")
        btn_resume = QPushButton("Resume")
        
        for b in (btn_play, btn_stop, btn_pause, btn_resume):
            b.setFont(QFont("Segoe UI", 12))
            b.setCursor(Qt.PointingHandCursor)
            b.setObjectName("actionBtn")
        
        btn_layout.addWidget(btn_play)
        btn_layout.addWidget(btn_stop)
        btn_layout.addWidget(btn_pause)
        btn_layout.addWidget(btn_resume)
        layout.addLayout(btn_layout)

        # Function to play selected music
        def play_music():
            selected = self.music_dropdown.currentText()
            if selected != "No music files found" and selected:
                path = os.path.join("music", selected)
                print(f"Attempting to play: {path}")  # Debug info
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.stop()
                try:
                    pygame.mixer.music.load(path)
                    pygame.mixer.music.play(-1)  # -1 for infinite loop
                    print(f"Now playing: {selected}")
                except pygame.error as e:
                    error_msg = f"Cannot play {selected}. Error: {str(e)}"
                    print(error_msg)
                    QMessageBox.warning(self, "Error", error_msg)

        # Stop music
        def stop_music():
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
                print("Music stopped")

        # Pause music
        def pause_music():
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()
                print("Music paused")

        # Resume music
        def resume_music():
            pygame.mixer.music.unpause()
            print("Music resumed")

        btn_play.clicked.connect(play_music)
        btn_stop.clicked.connect(stop_music)
        btn_pause.clicked.connect(pause_music)
        btn_resume.clicked.connect(resume_music)

        widget.setLayout(layout)
        return widget

    def display_current_image(self):
        if self.images:
            image_path = os.path.join(self.image_folder, self.images[self.current_image_index])
            pixmap = QPixmap(image_path)
            
            # Scale the image to fit the label while maintaining aspect ratio
            scaled_pixmap = pixmap.scaled(self.image_label.width(), self.image_label.height(), 
                                        Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(scaled_pixmap)

    def next_image(self):
        if self.images:
            self.current_image_index = (self.current_image_index + 1) % len(self.images)
            self.display_current_image()

    # ---------------- NEWS ----------------
    def create_news_section(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("📰 International News")
        title.setFont(QFont("Segoe UI", 16))
        title.setStyleSheet("color: #9feaff;")
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh International News")
        refresh_btn.setFont(QFont("Segoe UI", 12))
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setStyleSheet("background-color: #1a9bff; color: white; padding: 8px; border-radius:6px;")
        refresh_btn.clicked.connect(self.fetch_international_news)
        layout.addWidget(refresh_btn, alignment=Qt.AlignCenter)

        # Status label
        self.news_status = QLabel("Click refresh to load latest international news")
        self.news_status.setFont(QFont("Segoe UI", 11))
        self.news_status.setStyleSheet("color:#cfe9ff;")
        layout.addWidget(self.news_status, alignment=Qt.AlignCenter)

        # Scroll area for news
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        self.news_container = QWidget()
        self.news_layout = QVBoxLayout(self.news_container)
        self.news_layout.addStretch()
        
        scroll.setWidget(self.news_container)
        layout.addWidget(scroll)
        
        # FASTER AUTO-SCROLL TIMER - increased speed
        self.news_auto_scroll = QTimer()
        self.news_auto_scroll.timeout.connect(self.auto_scroll_news)
        self.news_auto_scroll.start(40)  # Faster scrolling - reduced from 60ms to 40ms
        
        # Auto-load news
        QTimer.singleShot(300, self.fetch_international_news)

        widget.setLayout(layout)
        return widget

    def fetch_international_news(self):
        self.news_status.setText("Loading international news...")
        
        # Clear previous news
        for i in reversed(range(self.news_layout.count())): 
            widget = self.news_layout.itemAt(i).widget()
            if widget is not None:
                widget.deleteLater()
        
        try:
            # Real API call for international news
            url = f"https://newsapi.org/v2/top-headlines?category=general&language=en&apiKey={NEWS_API_KEY}"
            response = requests.get(url, timeout=10)
            data = response.json()
            
            if data.get('status') == 'ok' and data.get('articles'):
                articles = data['articles']
                valid_articles = 0
                
                for article in articles[:15]:  # Show first 15 articles
                    title = article.get('title', 'No title')
                    description = article.get('description')
                    source = article.get('source', {}).get('name', 'Unknown source')
                    url = article.get('url')
                    published_at = article.get('publishedAt')
                    
                    # Skip articles with no title or no URL
                    if not title or title == 'No title' or not url:
                        continue
                    
                    news_widget = NewsWidget(
                        title,
                        description,
                        source,
                        url,
                        published_at
                    )
                    self.news_layout.insertWidget(self.news_layout.count() - 1, news_widget)
                    valid_articles += 1
                
                if valid_articles > 0:
                    self.news_status.setText(f"Loaded {valid_articles} international news articles")
                else:
                    self.news_status.setText("No valid news articles found")
                    self.show_mock_news()
                    
            else:
                self.news_status.setText("No news available from API")
                self.show_mock_news()
                
        except Exception as e:
            self.news_status.setText(f"Error loading news: {str(e)}")
            self.show_mock_news()

    def show_mock_news(self):
        """Show mock news as fallback"""
        mock_articles = [
            {
                'title': 'Global Summit Addresses Climate Change Concerns',
                'description': 'World leaders gather to discuss urgent climate action and sustainable development goals for the upcoming decade.',
                'source': 'International News Network',
                'url': 'https://www.example.com/climate-summit',
                'published_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
            },
            {
                'title': 'Tech Giants Announce Breakthrough in AI Research',
                'description': 'Major technology companies reveal new artificial intelligence capabilities that could revolutionize multiple industries.',
                'source': 'Tech Global',
                'url': 'https://www.example.com/ai-breakthrough',
                'published_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
            },
            {
                'title': 'International Markets Show Mixed Response to Economic Data',
                'description': 'Global stock markets react differently to latest economic indicators and central bank announcements.',
                'source': 'Financial Times',
                'url': 'https://www.example.com/markets-update',
                'published_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
            },
            {
                'title': 'Space Agency Reveals New Planetary Discovery',
                'description': 'Scientists announce the discovery of a potentially habitable exoplanet in a nearby solar system.',
                'source': 'Space Exploration News',
                'url': 'https://www.example.com/space-discovery',
                'published_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
            },
            {
                'title': 'Global Health Organization Updates Travel Guidelines',
                'description': 'New international travel recommendations issued based on latest health data and emerging variants.',
                'source': 'World Health Monitor',
                'url': 'https://www.example.com/travel-guidelines',
                'published_at': datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ')
            }
        ]
        
        for article in mock_articles:
            news_widget = NewsWidget(
                article['title'],
                article['description'],
                article['source'],
                article['url'],
                article['published_at']
            )
            self.news_layout.insertWidget(self.news_layout.count() - 1, news_widget)
        
        self.news_status.setText("Showing sample news (API unavailable)")

    # ---------------- NOTES ----------------
    def create_notes_section(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        title = QLabel("📝 Notes & To-Do")
        title.setFont(QFont("Segoe UI", 16))
        title.setStyleSheet("color: #9feaff;")
        layout.addWidget(title, alignment=Qt.AlignCenter)
        
        self.notes_area = QTextEdit()
        # Load saved notes
        try:
            with open("notes.txt", "r") as f:
                self.notes_area.setText(f.read())
        except:
            pass
        
        layout.addWidget(self.notes_area)
        save_btn = QPushButton("Save Notes")
        save_btn.setFont(QFont("Segoe UI", 12))
        save_btn.setCursor(Qt.PointingHandCursor)
        save_btn.setObjectName("actionBtn")
        save_btn.clicked.connect(self.save_notes)
        layout.addWidget(save_btn)
        
        widget.setLayout(layout)
        return widget

    # ---------------- FUNCTIONS ----------------
    def update_quote(self):
        self.quote_index = (self.quote_index + 1) % len(self.quotes)
        self.quote_label.setText(self.quotes[self.quote_index])

    def update_time_weather(self):
        now = datetime.now().strftime("%H:%M:%S - %A, %d %B %Y")
        self.time_label.setText(now)
        try:
            geo_req = requests.get("http://ip-api.com/json/").json()
            city = geo_req["city"]
            weather_req = requests.get(
                f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            ).json()
            temp = weather_req["main"]["temp"]
            desc = weather_req["weather"][0]["description"]
            self.weather_label.setText(f"{city}: {temp}°C, {desc}")
        except:
            self.weather_label.setText("Weather unavailable")
        self.draw_clock()

    def draw_clock(self):
        size = self.clock_label.size()
        pixmap = QPixmap(size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        radius = min(size.width(), size.height()) // 2 - 10
        center = size.width() // 2, size.height() // 2
        painter.setPen(QPen(QColor(0,255,120), 3))
        painter.drawEllipse(center[0] - radius, center[1] - radius, radius * 2, radius * 2)
        painter.setFont(QFont("Arial", 10))
        for i in range(1, 13):
            angle = pi / 2 - (i * pi / 6)
            x = center[0] + (radius - 20) * cos(angle)
            y = center[1] - (radius - 20) * sin(angle)
            painter.drawText(int(x - 5), int(y + 5), str(i))
        now = datetime.now()
        hour = now.hour % 12 + now.minute / 60
        minute = now.minute + now.second / 60
        second = now.second
        painter.setPen(QPen(QColor(0,255,120), 6)); self.draw_hand(painter, center, radius * 0.5, 30 * hour)
        painter.setPen(QPen(QColor(0,220,100), 4)); self.draw_hand(painter, center, radius * 0.7, 6 * minute)
        painter.setPen(QPen(QColor(0,255,180), 2)); self.draw_hand(painter, center, radius * 0.8, 6 * second)
        painter.end(); self.clock_label.setPixmap(pixmap)

    def draw_hand(self, painter, center, length, angle_deg):
        angle = pi / 2 - (pi / 180) * angle_deg
        x = center[0] + length * cos(angle)
        y = center[1] - length * sin(angle)
        painter.drawLine(center[0], center[1], int(x), int(y))

    def save_notes(self):
        with open("notes.txt", "w") as f:
            f.write(self.notes_area.toPlainText())
        QMessageBox.information(self, "Notes", "Notes saved successfully!")


    # Stopwatch
    def start_stopwatch(self): 
        self.sw_running = True
        self.sw_timer.start(1000)
    
    def stop_stopwatch(self): 
        self.sw_running = False
        self.sw_timer.stop()
    
    def reset_stopwatch(self): 
        self.sw_time = 0
        self.sw_display.setText("00:00:00")
    
    def update_stopwatch(self):
        if self.sw_running:
            self.sw_time += 1
            h, m, s = self.sw_time // 3600, (self.sw_time % 3600) // 60, self.sw_time % 60
            self.sw_display.setText(f"{h:02}:{m:02}:{s:02}")

    # Timer
    def start_timer(self):
        self.timer_total = self.timer_min.value() * 60 + self.timer_sec.value()
        if self.timer_total > 0:
            self.timer_countdown.start(1000)
    
    def update_timer(self):
        if self.timer_total > 0:
            self.timer_total -= 1
            m, s = divmod(self.timer_total, 60)
            self.timer_display.setText(f"{m:02}:{s:02}")
        else:
            self.timer_countdown.stop()
            QMessageBox.information(self, "Timer", "⏲ Time's up!")

    # Alarm
    def set_alarm(self):
        self.alarm_time = (self.alarm_hour.value(), self.alarm_min.value())
        QMessageBox.information(self, "Alarm", f"Alarm set for {self.alarm_time[0]:02}:{self.alarm_time[1]:02}")
    
    def check_alarm(self):
        now = datetime.now()
        if hasattr(self, "alarm_time"):
            if (now.hour, now.minute) == self.alarm_time and now.second == 0:
                QMessageBox.information(self, "Alarm", "⏰ Wake up!")

# ---------------- RUN ----------------
def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = AssistantMain()
    win.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

import sys, requests, os, webbrowser
from datetime import datetime
from math import sin, cos, pi
import pygame
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit, QStackedWidget, QCalendarWidget,
    QSpinBox, QMessageBox, QComboBox, QScrollArea
)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QPixmap, QPainter, QPen, QColor

API_KEY = "b81a369712ce45f53c26c412c595f3e2"
NEWS_API_KEY = "3c28875842a74990985d120726c3b2e2"  # Free NewsAPI key

class ClickableLabel(QLabel):
    def __init__(self, text, search_query):
        super().__init__(text)
        self.search_query = search_query
        self.setStyleSheet("color: blue; text-decoration: underline;")
        self.setCursor(Qt.PointingHandCursor)
        
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            search_url = f"https://www.google.com/search?q={self.search_query.replace(' ', '+')}"
            webbrowser.open(search_url)
        super().mousePressEvent(event)

class NewsWidget(QWidget):
    def __init__(self, title, description, source, url, published_at):
        super().__init__()
        self.setStyleSheet("""
            QWidget {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
                margin: 5px;
            }
            QWidget:hover {
                background-color: #e9ecef;
                border: 1px solid #007bff;
            }
        """)
        
        layout = QVBoxLayout()
        
        # Title (clickable)
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 12, QFont.Bold))
        title_label.setWordWrap(True)
        title_label.setStyleSheet("color: #007bff; text-decoration: underline;")
        title_label.setCursor(Qt.PointingHandCursor)
        title_label.mousePressEvent = lambda e: webbrowser.open(url) if url else None
        layout.addWidget(title_label)
        
        # Description
        if description and description != "None":
            desc_label = QLabel(description)
            desc_label.setFont(QFont("Arial", 10))
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet("color: #6c757d; margin-top: 5px;")
            layout.addWidget(desc_label)
        
        # Source and time
        source_info = f"Source: {source}"
        if published_at:
            try:
                # Format the published date
                published_date = datetime.strptime(published_at, '%Y-%m-%dT%H:%M:%SZ')
                formatted_date = published_date.strftime('%b %d, %Y %H:%M')
                source_info += f" | {formatted_date}"
            except:
                pass
        
        source_label = QLabel(source_info)
        source_label.setFont(QFont("Arial", 9))
        source_label.setStyleSheet("color: #28a745; margin-top: 8px;")
        layout.addWidget(source_label)
        
        self.setLayout(layout)

class AssistantMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Assistant")
        self.setGeometry(200, 100, 1000, 700)
        self.init_ui()
        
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

        # Navigation buttons
        button_layout = QHBoxLayout()
        self.section_buttons = {}
        for section in ["Home", "Time Tools", "Diet Plans", "Music", "News", "Notes"]:
            btn = QPushButton(section)
            btn.setFont(QFont("Arial", 12))
            self.section_buttons[section] = btn
            button_layout.addWidget(btn)
        main_layout.addLayout(button_layout)

        # Stack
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
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

    # ---------------- HOME ----------------
    def create_home_section(self):
        widget = QWidget()
        layout = QVBoxLayout()

        greet = QLabel("Hi Dhruv Sud 👋")
        greet.setFont(QFont("Arial", 18))
        layout.addWidget(greet, alignment=Qt.AlignCenter)

        # Quotes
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
        self.quote_label.setFont(QFont("Arial", 14))
        layout.addWidget(self.quote_label, alignment=Qt.AlignCenter)

        self.quote_timer = QTimer(self)
        self.quote_timer.timeout.connect(self.update_quote)
        self.quote_timer.start(8000)

        # Digital clock
        self.time_label = QLabel()
        self.time_label.setFont(QFont("Arial", 16))
        layout.addWidget(self.time_label, alignment=Qt.AlignCenter)

        # Weather
        self.weather_label = QLabel("Fetching weather...")
        self.weather_label.setFont(QFont("Arial", 14))
        layout.addWidget(self.weather_label, alignment=Qt.AlignCenter)

        # Analog clock
        self.clock_label = QLabel()
        self.clock_label.setFixedSize(250, 250)
        layout.addWidget(self.clock_label, alignment=Qt.AlignCenter)

        # Calendar
        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)
        layout.addWidget(self.calendar)

        widget.setLayout(layout)

        timer = QTimer(self)
        timer.timeout.connect(self.update_time_weather)
        timer.start(1000)
        return widget

    # ---------------- TIME TOOLS ----------------
    def create_time_tools_section(self):
        widget = QWidget()
        layout = QVBoxLayout()

        # Stopwatch
        sw_label = QLabel("⏱ Stopwatch")
        sw_label.setFont(QFont("Arial", 16))
        layout.addWidget(sw_label, alignment=Qt.AlignCenter)

        self.sw_time = 0
        self.sw_running = False
        self.sw_display = QLabel("00:00:00")
        self.sw_display.setFont(QFont("Arial", 20))
        layout.addWidget(self.sw_display, alignment=Qt.AlignCenter)

        sw_buttons = QHBoxLayout()
        btn_start = QPushButton("Start")
        btn_stop = QPushButton("Stop")
        btn_reset = QPushButton("Reset")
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
        t_label.setFont(QFont("Arial", 16))
        layout.addWidget(t_label, alignment=Qt.AlignCenter)

        timer_layout = QHBoxLayout()
        self.timer_min = QSpinBox(); self.timer_min.setRange(0, 59); self.timer_min.setPrefix("Min: ")
        self.timer_sec = QSpinBox(); self.timer_sec.setRange(0, 59); self.timer_sec.setPrefix("Sec: ")
        timer_layout.addWidget(self.timer_min)
        timer_layout.addWidget(self.timer_sec)
        layout.addLayout(timer_layout)

        self.timer_display = QLabel("00:00")
        self.timer_display.setFont(QFont("Arial", 20))
        layout.addWidget(self.timer_display, alignment=Qt.AlignCenter)

        btn_timer_start = QPushButton("Start Timer")
        layout.addWidget(btn_timer_start, alignment=Qt.AlignCenter)
        btn_timer_start.clicked.connect(self.start_timer)

        self.timer_countdown = QTimer()
        self.timer_countdown.timeout.connect(self.update_timer)

        # Alarm
        a_label = QLabel("⏰ Alarm")
        a_label.setFont(QFont("Arial", 16))
        layout.addWidget(a_label, alignment=Qt.AlignCenter)

        alarm_layout = QHBoxLayout()
        self.alarm_hour = QSpinBox(); self.alarm_hour.setRange(0, 23); self.alarm_hour.setPrefix("Hour: ")
        self.alarm_min = QSpinBox(); self.alarm_min.setRange(0, 59); self.alarm_min.setPrefix("Min: ")
        alarm_layout.addWidget(self.alarm_hour)
        alarm_layout.addWidget(self.alarm_min)
        layout.addLayout(alarm_layout)

        btn_set_alarm = QPushButton("Set Alarm")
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
        title.setFont(QFont("Arial", 16))
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Diet data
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
        veg_label.setFont(QFont("Arial", 14))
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
        nonveg_label.setFont(QFont("Arial", 14))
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
        vegan_label.setFont(QFont("Arial", 14))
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
        title.setFont(QFont("Arial", 16))
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Fitness Motivation Pictures Slideshow
        slideshow_label = QLabel("🏋️ Fitness Motivation Pictures")
        slideshow_label.setFont(QFont("Arial", 14))
        layout.addWidget(slideshow_label)

        # Image display label
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setMinimumSize(600, 400)
        self.image_label.setStyleSheet("border: 2px solid #ccc; padding: 10px;")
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
            layout.addWidget(no_images_label)

        # Music Player Section
        music_label = QLabel("🎵 Music Player")
        music_label.setFont(QFont("Arial", 14))
        layout.addWidget(music_label)

        # Initialize pygame mixer
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        # Dropdown for music files
        self.music_dropdown = QComboBox()
        music_files = []
        if os.path.exists("music"):
            music_files = [f for f in os.listdir("music") if f.lower().endswith((".wav", ".mp3"))]
        
        if music_files:
            self.music_dropdown.addItems(music_files)
        else:
            self.music_dropdown.addItem("No music files found")
        
        layout.addWidget(QLabel("Select Music:"))
        layout.addWidget(self.music_dropdown)

        # Play / Stop buttons
        btn_layout = QHBoxLayout()
        btn_play = QPushButton("Play")
        btn_stop = QPushButton("Stop")
        btn_pause = QPushButton("Pause")
        btn_resume = QPushButton("Resume")
        
        btn_layout.addWidget(btn_play)
        btn_layout.addWidget(btn_stop)
        btn_layout.addWidget(btn_pause)
        btn_layout.addWidget(btn_resume)
        layout.addLayout(btn_layout)

        # Function to play selected music
        def play_music():
            selected = self.music_dropdown.currentText()
            if selected != "No music files found":
                path = os.path.join("music", selected)
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.stop()
                try:
                    pygame.mixer.music.load(path)
                    pygame.mixer.music.play(-1)  # -1 for infinite loop
                except pygame.error:
                    QMessageBox.warning(self, "Error", f"Cannot play {selected}. Ensure it's a valid audio file.")

        # Stop music
        def stop_music():
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()

        # Pause music
        def pause_music():
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()

        # Resume music
        def resume_music():
            pygame.mixer.music.unpause()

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
        title.setFont(QFont("Arial", 16))
        layout.addWidget(title, alignment=Qt.AlignCenter)

        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh International News")
        refresh_btn.setFont(QFont("Arial", 12))
        refresh_btn.setStyleSheet("background-color: #4CAF50; color: white; padding: 8px;")
        refresh_btn.clicked.connect(self.fetch_international_news)
        layout.addWidget(refresh_btn, alignment=Qt.AlignCenter)

        # Status label
        self.news_status = QLabel("Click refresh to load latest international news")
        self.news_status.setFont(QFont("Arial", 11))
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
        layout.addWidget(QLabel("📝 Notes & To-Do"))
        self.notes_area = QTextEdit()
        layout.addWidget(self.notes_area)
        save_btn = QPushButton("Save Notes")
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
        pixmap.fill(Qt.white)
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        radius = min(size.width(), size.height()) // 2 - 10
        center = size.width() // 2, size.height() // 2
        painter.setPen(QPen(Qt.black, 3))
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
        painter.setPen(QPen(Qt.black, 6)); self.draw_hand(painter, center, radius * 0.5, 30 * hour)
        painter.setPen(QPen(Qt.black, 4)); self.draw_hand(painter, center, radius * 0.7, 6 * minute)
        painter.setPen(QPen(Qt.red, 2)); self.draw_hand(painter, center, radius * 0.8, 6 * second)
        painter.end(); self.clock_label.setPixmap(pixmap)

    def draw_hand(self, painter, center, length, angle_deg):
        angle = pi / 2 - (pi / 180) * angle_deg
        x = center[0] + length * cos(angle)
        y = center[1] - length * sin(angle)
        painter.drawLine(center[0], center[1], int(x), int(y))

    def save_notes(self):
        with open("notes.txt", "w") as f:
            f.write(self.notes_area.toPlainText())

    # Stopwatch
    def start_stopwatch(self): self.sw_running = True; self.sw_timer.start(1000)
    def stop_stopwatch(self): self.sw_running = False; self.sw_timer.stop()
    def reset_stopwatch(self): self.sw_time = 0; self.sw_display.setText("00:00:00")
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

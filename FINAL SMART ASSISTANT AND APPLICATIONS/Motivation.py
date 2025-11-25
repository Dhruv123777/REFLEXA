import pygame
import os
import threading
import time
import sys

class MotivationPlayer:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        # Window setup - FULLSCREEN
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.width, self.height = self.screen.get_size()
        pygame.display.set_caption("Motivation Audio Player")
        
        # Colors
        self.BG_COLOR = (30, 30, 40)
        self.BUTTON_COLOR = (70, 130, 180)
        self.BUTTON_HOVER_COLOR = (100, 160, 210)
        self.TEXT_COLOR = (255, 255, 255)
        self.STATUS_COLOR = (200, 200, 100)
        
        # Player state
        self.is_playing = False
        self.is_paused = False
        self.current_track = None
        self.loop_thread = None
        self.stop_flag = False
        
        # Define the folder path
        self.folder_path = "motivation"
        
        # Check if folder exists
        if not os.path.exists(self.folder_path):
            print(f"Error: Folder '{self.folder_path}' not found!")
            print("Please create a folder named 'motivation' with your audio files.")
            sys.exit()
        
        # Get audio files from the folder
        self.audio_files = [f for f in os.listdir(self.folder_path) 
                           if f.endswith('.mp3')]
        
        if len(self.audio_files) == 0:
            print(f"Error: No MP3 files found in '{self.folder_path}' folder")
            sys.exit()
        
        print(f"Found audio files: {self.audio_files}")
        
        # Create buttons
        self.button_width, self.button_height = 400, 60
        self.button_margin = 20
        
        # Initialize buttons list
        self.audio_buttons = []
        
        # Calculate positions for buttons
        total_buttons_height = (len(self.audio_files) + 1) * (self.button_height + self.button_margin)
        start_y = (self.height - total_buttons_height) // 2
        
        # Make sure start_y is at least 100 pixels from top
        if start_y < 100:
            start_y = 100
        
        # Audio buttons
        for i, audio_file in enumerate(self.audio_files):
            # Shorten filename for display if too long
            display_name = audio_file
            if len(display_name) > 30:
                display_name = display_name[:27] + "..."
                
            button_rect = pygame.Rect(
                (self.width - self.button_width) // 2,
                start_y + i * (self.button_height + self.button_margin),
                self.button_width,
                self.button_height
            )
            self.audio_buttons.append({
                'rect': button_rect,
                'text': f"Play: {display_name}",
                'audio_index': i
            })
        
        # Control buttons (pause and stop)
        control_y = start_y + len(self.audio_files) * (self.button_height + self.button_margin)
        
        self.pause_button = {
            'rect': pygame.Rect(
                (self.width - 2 * self.button_width - self.button_margin) // 2,
                control_y,
                self.button_width,
                self.button_height
            ),
            'text': "Pause",
            'action': 'pause'
        }
        
        self.stop_button = {
            'rect': pygame.Rect(
                (self.width + self.button_margin) // 2,
                control_y,
                self.button_width,
                self.button_height
            ),
            'text': "Stop",
            'action': 'stop'
        }
        
        # Font setup
        self.font = pygame.font.SysFont('Arial', 24)
        self.status_font = pygame.font.SysFont('Arial', 28)
        self.title_font = pygame.font.SysFont('Arial', 36, bold=True)
    
    def play_audio_loop(self, audio_index):
        """Play audio file in a loop"""
        if audio_index < 0 or audio_index >= len(self.audio_files):
            print(f"Invalid audio index: {audio_index}")
            return
        
        # Stop any currently playing audio
        self.stop_audio()
        time.sleep(0.1)  # Small delay to ensure clean stop
        
        audio_file = os.path.join(self.folder_path, self.audio_files[audio_index])
        
        if not os.path.exists(audio_file):
            print(f"Audio file not found: {audio_file}")
            return
        
        self.current_track = audio_index
        self.stop_flag = False
        self.is_playing = True
        self.is_paused = False
        
        def loop_playback():
            while not self.stop_flag and self.is_playing:
                try:
                    if not self.is_paused:
                        pygame.mixer.music.load(audio_file)
                        pygame.mixer.music.play()
                        print(f"Playing: {self.audio_files[audio_index]}")
                    
                    # Wait for the track to finish or stop signal
                    while (pygame.mixer.music.get_busy() or self.is_paused) and not self.stop_flag:
                        time.sleep(0.1)
                        if self.is_paused:
                            continue
                            
                    if self.stop_flag:
                        break
                        
                except Exception as e:
                    print(f"Error playing audio: {e}")
                    break
        
        self.loop_thread = threading.Thread(target=loop_playback)
        self.loop_thread.daemon = True
        self.loop_thread.start()
    
    def stop_audio(self):
        """Stop currently playing audio"""
        self.stop_flag = True
        self.is_playing = False
        self.is_paused = False
        pygame.mixer.music.stop()
        if self.loop_thread and self.loop_thread.is_alive():
            self.loop_thread.join(timeout=1.0)
        self.current_track = None
        print("Audio stopped")
    
    def toggle_pause(self):
        """Toggle pause state"""
        if self.is_playing:
            if self.is_paused:
                pygame.mixer.music.unpause()
                self.is_paused = False
                print("Audio resumed")
            else:
                pygame.mixer.music.pause()
                self.is_paused = True
                print("Audio paused")
    
    def draw_button(self, button, hover=False):
        """Draw a button with hover effect"""
        color = self.BUTTON_HOVER_COLOR if hover else self.BUTTON_COLOR
        pygame.draw.rect(self.screen, color, button['rect'], border_radius=12)
        pygame.draw.rect(self.screen, (50, 50, 60), button['rect'], 3, border_radius=12)
        
        text_surface = self.font.render(button['text'], True, self.TEXT_COLOR)
        text_rect = text_surface.get_rect(center=button['rect'].center)
        self.screen.blit(text_surface, text_rect)
    
    def draw_status(self):
        """Draw current status information"""
        status_y = 120
        
        # Draw title
        title_surface = self.title_font.render("Motivation Audio Player", True, self.TEXT_COLOR)
        title_rect = title_surface.get_rect(center=(self.width // 2, 60))
        self.screen.blit(title_surface, title_rect)
        
        # Draw status
        if self.is_playing:
            status_text = f"Now Playing: {self.audio_files[self.current_track]}"
            if self.is_paused:
                status_text += " (PAUSED)"
            status_color = (100, 255, 100)  # Green for playing
        else:
            status_text = "No audio playing"
            status_color = self.STATUS_COLOR
        
        status_surface = self.status_font.render(status_text, True, status_color)
        status_rect = status_surface.get_rect(center=(self.width // 2, status_y))
        self.screen.blit(status_surface, status_rect)
    
    def run(self):
        """Main program loop"""
        clock = pygame.time.Clock()
        running = True
        
        while running:
            mouse_pos = pygame.mouse.get_pos()
            
            # Event handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    # Only quit when Q is pressed, not Escape
                    if event.key == pygame.K_q:
                        running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    # Check audio buttons
                    for button in self.audio_buttons:
                        if button['rect'].collidepoint(mouse_pos):
                            self.play_audio_loop(button['audio_index'])
                            break
                    
                    # Check pause button
                    if self.pause_button['rect'].collidepoint(mouse_pos):
                        self.toggle_pause()
                    
                    # Check stop button
                    if self.stop_button['rect'].collidepoint(mouse_pos):
                        self.stop_audio()
            
            # Drawing
            self.screen.fill(self.BG_COLOR)
            
            # Draw status and title
            self.draw_status()
            
            # Draw buttons with hover effects
            for button in self.audio_buttons:
                self.draw_button(button, button['rect'].collidepoint(mouse_pos))
            
            self.draw_button(self.pause_button, self.pause_button['rect'].collidepoint(mouse_pos))
            self.draw_button(self.stop_button, self.stop_button['rect'].collidepoint(mouse_pos))
            
            # Update pause button text based on state
            self.pause_button['text'] = "Resume" if self.is_paused else "Pause"
            
            pygame.display.flip()
            clock.tick(60)
        
        # Clean up
        self.stop_audio()
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    player = MotivationPlayer()
    player.run()
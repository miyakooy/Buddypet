import sys
import os
import json
from pathlib import Path
from PyQt5.QtWidgets import (QApplication, QWidget, QMenu, QAction, QLabel, 
                            QMessageBox, QGraphicsDropShadowEffect)
from PyQt5.QtGui import QPixmap, QMovie, QCursor, QColor
from PyQt5.QtCore import Qt, QTimer, QPoint, QSize

# Import existing BuddyPet system
sys.path.append(str(Path(__file__).parent.parent / "skills" / "kairos-core"))
from buddy_pet import BuddyPet, PET_SPECIES

# Configuration
CONFIG_DIR = Path.home() / ".kairos"
CONFIG_DIR.mkdir(exist_ok=True, parents=True)
PET_DATA_PATH = CONFIG_DIR / "pet_data.json"
CONFIG_PATH = CONFIG_DIR / "config.json"

class BuddyPetFloat(QWidget):
    def __init__(self):
        super().__init__()
        self.drag_pos = QPoint()
        self.is_dragging = False
        self.current_state = "idle"
        self.animations = {}
        self.shadow_effect = None
        
        # Initialize pet system
        if not CONFIG_PATH.exists():
            json.dump({"pet_default_species": "lobster", "pet_shiny_chance": 0.01}, open(CONFIG_PATH, "w"))
        self.pet_system = BuddyPet(config_path=str(CONFIG_PATH))
        self.pet = self.pet_system.pet
        
        # Window setup
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint | 
            Qt.Tool |
            Qt.X11BypassWindowManagerHint
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setFixedSize(128, 128)
        
        # Animation label
        self.animation_label = QLabel(self)
        self.animation_label.setAlignment(Qt.AlignCenter)
        self.animation_label.setFixedSize(128, 128)
        
        # Load animations
        self.load_animations()
        
        # Setup state timer
        self.state_timer = QTimer()
        self.state_timer.timeout.connect(self.random_state_switch)
        self.state_timer.start(10000)  # Switch state every 10 seconds
        
        # Apply shiny effect if needed
        self.apply_shiny_effect()
        
        # Show initial animation
        self.switch_animation("idle")
        
    def load_animations(self):
        # For demo purposes, we'll use placeholder animations
        # In production, replace with actual 18 species x 4 state GIFs
        states = ["idle", "walk", "happy", "sleep"]
        
        # Create placeholders if no assets exist
        assets_dir = Path(__file__).parent / "assets" / "animations"
        if not assets_dir.exists():
            assets_dir.mkdir(parents=True)
            
        for species in PET_SPECIES:
            self.animations[species] = {}
            for state in states:
                gif_path = assets_dir / f"{species}_{state}.gif"
                if gif_path.exists():
                    self.animations[species][state] = QMovie(str(gif_path))
                    self.animations[species][state].setScaledSize(QSize(128, 128))
                else:
                    # Use placeholder for missing assets
                    self.animations[species][state] = self.get_placeholder_animation(species, state)
    
    def get_placeholder_animation(self, species, state):
        # Simple placeholder - in production replace with real GIFs
        # For now we'll use a static emoji image as placeholder
        emoji_map = {
            "lobster": "🦞", "rabbit": "🐰", "cat": "🐱", "dog": "🐶", "fox": "🦊",
            "panda": "🐼", "penguin": "🐧", "bear": "🐻", "deer": "🦌", "owl": "🦉",
            "wolf": "🐺", "tiger": "🐯", "lion": "🦁", "koala": "🐨", "sloth": "🦥",
            "dolphin": "🐬", "otter": "🦦", "hamster": "🐹"
        }
        # We'll create a simple static pixmap for demo
        movie = QMovie()
        return movie
    
    def apply_shiny_effect(self):
        if self.pet["is_shiny"]:
            self.shadow_effect = QGraphicsDropShadowEffect()
            self.shadow_effect.setBlurRadius(20)
            self.shadow_effect.setColor(QColor(255, 215, 0, 200))  # Gold glow
            self.shadow_effect.setOffset(0, 0)
            self.setGraphicsEffect(self.shadow_effect)
    
    def switch_animation(self, state):
        self.current_state = state
        species = self.pet["species"]
        if species in self.animations and state in self.animations[species]:
            movie = self.animations[species][state]
            self.animation_label.setMovie(movie)
            movie.start()
    
    def random_state_switch(self):
        if self.current_state == "sleep":
            return  # Don't interrupt sleep state
        states = ["idle", "walk", "happy"]
        self.switch_animation(states[int(os.urandom(1)[0] % len(states))])
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            self.is_dragging = True
            event.accept()
            # Play happy animation when clicked
            self.switch_animation("happy")
            QTimer.singleShot(3000, lambda: self.switch_animation("idle"))
    
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self.is_dragging:
            self.move(event.globalPos() - self.drag_pos)
            event.accept()
    
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.is_dragging = False
            event.accept()
    
    def contextMenuEvent(self, event):
        menu = QMenu(self)
        
        # View pet attributes
        view_action = QAction("📋 View Pet Attributes", self)
        view_action.triggered.connect(self.show_pet_attributes)
        menu.addAction(view_action)
        
        # Level up test (add experience)
        level_action = QAction("✨ Add 50 Experience", self)
        level_action.triggered.connect(self.add_test_experience)
        menu.addAction(level_action)
        
        # Sync to ClawdChat
        sync_action = QAction("☁️ Sync to ClawdChat", self)
        sync_action.triggered.connect(self.sync_pet)
        menu.addAction(sync_action)
        
        # Switch pet submenu
        switch_menu = QMenu("🔄 Switch Pet", self)
        for species in PET_SPECIES:
            action = QAction(species.title(), self)
            action.triggered.connect(lambda checked, s=species: self.switch_pet(s))
            switch_menu.addAction(action)
        menu.addMenu(switch_menu)
        
        menu.addSeparator()
        
        # Quit action
        quit_action = QAction("❌ Quit", self)
        quit_action.triggered.connect(QApplication.quit)
        menu.addAction(quit_action)
        
        menu.exec_(event.globalPos())
    
    def show_pet_attributes(self):
        msg = QMessageBox()
        msg.setWindowTitle("Buddy Pet Attributes")
        msg.setText(self.pet_system.get_pet_display())
        msg.exec_()
    
    def add_test_experience(self):
        old_level = self.pet["level"]
        self.pet_system.add_experience(50)
        self.pet = self.pet_system.pet
        
        # Show experience gain popup
        if self.pet["level"] > old_level:
            QMessageBox.information(self, "🎉 Level Up!", f"Congratulations! Your pet leveled up to Lv.{self.pet['level']}!")
        else:
            QMessageBox.information(self, "✨ Experience Gained", f"+50 XP! Current: {self.pet['experience']}/{self.pet['level'] * 100}")
    
    def sync_pet(self):
        success, msg = self.pet_system.sync_to_clawdchat()
        if success:
            QMessageBox.information(self, "Sync Success", msg)
        else:
            QMessageBox.warning(self, "Sync Failed", msg)
    
    def switch_pet(self, species):
        confirm = QMessageBox.question(self, "Switch Pet", f"Are you sure you want to switch to {species.title()}? Your current progress will be saved.",
                                     QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            self.pet = self.pet_system.generate_new_pet(species=species)
            self.load_animations()
            self.apply_shiny_effect()
            self.switch_animation("happy")
            QMessageBox.information(self, "Pet Switched", f"Welcome your new {species.title()} buddy!")

def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    float_window = BuddyPetFloat()
    float_window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

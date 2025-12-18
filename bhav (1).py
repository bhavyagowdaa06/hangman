import tkinter as tk
from tkinter import ttk, messagebox
import random

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game")
        self.root.geometry("800x700")
        self.root.configure(bg='#2C3E50')
        
        # Game variables
        self.words = ["PYTHON", "JAVASCRIPT", "PROGRAMMING", "DEVELOPER", "INTERNSHIP", "ALGORITHM", "FUNCTION", "VARIABLE", "DATABASE", "NETWORK"]
        self.max_attempts = 6
        self.attempts_left = self.max_attempts
        self.selected_word = ""
        self.guessed_letters = []
        self.game_over = False
        
        # Colors
        self.colors = {
            'bg': '#2C3E50',
            'frame_bg': '#34495E',
            'text': '#ECF0F1',
            'accent': '#3498DB',
            'success': '#2ECC71',
            'danger': '#E74C3C',
            'warning': '#F39C12'
        }
        
        self.setup_ui()
        self.start_new_game()
    
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.colors['bg'])
        header_frame.pack(fill='x', pady=20)
        
        title_label = tk.Label(
            header_frame, 
            text="🎮 HANGMAN GAME", 
            font=('Arial', 32, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['text']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Guess the word one letter at a time",
            font=('Arial', 14),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        )
        subtitle_label.pack(pady=5)
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg=self.colors['frame_bg'], padx=20, pady=20)
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left side - Hangman drawing
        left_frame = tk.Frame(main_frame, bg=self.colors['frame_bg'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 20))
        
        canvas_title = tk.Label(
            left_frame,
            text="HANGMAN",
            font=('Arial', 18, 'bold'),
            bg=self.colors['frame_bg'],
            fg=self.colors['text']
        )
        canvas_title.pack(pady=(0, 10))
        
        self.canvas = tk.Canvas(
            left_frame, 
            width=300, 
            height=300,
            bg=self.colors['frame_bg'],
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Right side - Game info and controls
        right_frame = tk.Frame(main_frame, bg=self.colors['frame_bg'])
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Word display
        word_frame = tk.Frame(right_frame, bg=self.colors['frame_bg'])
        word_frame.pack(fill='x', pady=(0, 20))
        
        word_label = tk.Label(
            word_frame,
            text="WORD TO GUESS:",
            font=('Arial', 14),
            bg=self.colors['frame_bg'],
            fg=self.colors['text']
        )
        word_label.pack(anchor='w')
        
        self.word_display = tk.Label(
            word_frame,
            text="",
            font=('Courier', 28, 'bold'),
            bg=self.colors['frame_bg'],
            fg=self.colors['success'],
            height=2
        )
        self.word_display.pack(fill='x', pady=(5, 0))
        
        # Attempts display
        attempts_frame = tk.Frame(right_frame, bg=self.colors['frame_bg'])
        attempts_frame.pack(fill='x', pady=(0, 20))
        
        attempts_label = tk.Label(
            attempts_frame,
            text="ATTEMPTS LEFT:",
            font=('Arial', 14),
            bg=self.colors['frame_bg'],
            fg=self.colors['text']
        )
        attempts_label.pack(anchor='w')
        
        self.attempts_display = tk.Label(
            attempts_frame,
            text=f"{self.attempts_left} / {self.max_attempts}",
            font=('Arial', 24, 'bold'),
            bg=self.colors['frame_bg'],
            fg=self.colors['danger'] if self.attempts_left <= 2 else self.colors['warning'] if self.attempts_left <= 4 else self.colors['success']
        )
        self.attempts_display.pack(fill='x', pady=(5, 0))
        
        # Guessed letters
        guessed_frame = tk.Frame(right_frame, bg=self.colors['frame_bg'])
        guessed_frame.pack(fill='x', pady=(0, 20))
        
        guessed_label = tk.Label(
            guessed_frame,
            text="GUESSED LETTERS:",
            font=('Arial', 14),
            bg=self.colors['frame_bg'],
            fg=self.colors['text']
        )
        guessed_label.pack(anchor='w')
        
        self.guessed_display = tk.Label(
            guessed_frame,
            text="",
            font=('Arial', 16),
            bg=self.colors['frame_bg'],
            fg=self.colors['accent'],
            height=2
        )
        self.guessed_display.pack(fill='x', pady=(5, 0))
        
        # Keyboard buttons
        keyboard_frame = tk.Frame(right_frame, bg=self.colors['frame_bg'])
        keyboard_frame.pack(fill='both', expand=True)
        
        keyboard_label = tk.Label(
            keyboard_frame,
            text="SELECT A LETTER:",
            font=('Arial', 14),
            bg=self.colors['frame_bg'],
            fg=self.colors['text']
        )
        keyboard_label.pack(anchor='w', pady=(0, 10))
        
        self.create_keyboard(keyboard_frame)
        
        # Control buttons
        control_frame = tk.Frame(right_frame, bg=self.colors['frame_bg'])
        control_frame.pack(fill='x', pady=(20, 0))
        
        self.new_game_btn = tk.Button(
            control_frame,
            text="🔄 NEW GAME",
            font=('Arial', 12, 'bold'),
            bg=self.colors['accent'],
            fg='white',
            padx=20,
            pady=10,
            borderwidth=0,
            command=self.start_new_game
        )
        self.new_game_btn.pack(side='left', padx=(0, 10))
        
        self.hint_btn = tk.Button(
            control_frame,
            text="💡 GET HINT",
            font=('Arial', 12, 'bold'),
            bg=self.colors['warning'],
            fg='white',
            padx=20,
            pady=10,
            borderwidth=0,
            command=self.give_hint
        )
        self.hint_btn.pack(side='left')
        
        # Instructions
        instructions_frame = tk.Frame(self.root, bg=self.colors['bg'])
        instructions_frame.pack(fill='x', pady=(10, 20))
        
        instructions = tk.Label(
            instructions_frame,
            text="HOW TO PLAY: Click on letters to guess the word. You have 6 incorrect guesses before the man is hanged!",
            font=('Arial', 10),
            bg=self.colors['bg'],
            fg=self.colors['text'],
            wraplength=700
        )
        instructions.pack()
    
    def create_keyboard(self, parent_frame):
        # Create alphabet buttons in a grid
        alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        rows = 3
        cols = 9
        
        # Calculate starting index for each row
        letters_per_row = len(alphabet) // rows
        extra_letters = len(alphabet) % rows
        
        self.letter_buttons = {}
        
        for i in range(rows):
            row_frame = tk.Frame(parent_frame, bg=self.colors['frame_bg'])
            row_frame.pack(fill='x', pady=2)
            
            # Determine how many letters in this row
            start_idx = i * letters_per_row + min(i, extra_letters)
            end_idx = start_idx + letters_per_row + (1 if i < extra_letters else 0)
            
            row_letters = alphabet[start_idx:end_idx]
            
            for j, letter in enumerate(row_letters):
                btn = tk.Button(
                    row_frame,
                    text=letter,
                    font=('Arial', 14, 'bold'),
                    width=3,
                    height=1,
                    bg=self.colors['accent'],
                    fg='white',
                    activebackground='#2980B9',
                    activeforeground='white',
                    borderwidth=0,
                    command=lambda l=letter: self.guess_letter(l)
                )
                btn.pack(side='left', padx=2)
                self.letter_buttons[letter] = btn
    
    def start_new_game(self):
        # Reset game variables
        self.selected_word = random.choice(self.words)
        self.guessed_letters = []
        self.attempts_left = self.max_attempts
        self.game_over = False
        
        # Reset UI
        self.update_word_display()
        self.update_attempts_display()
        self.update_guessed_display()
        
        # Reset keyboard buttons
        for letter, btn in self.letter_buttons.items():
            btn.config(state='normal', bg=self.colors['accent'])
        
        # Clear hangman drawing
        self.canvas.delete("all")
        self.draw_gallows()
        
        # Update title
        self.root.title(f"Hangman Game - Attempts: {self.attempts_left}")
    
    def draw_gallows(self):
        # Draw the gallows structure
        self.canvas.create_line(50, 280, 150, 280, width=4, fill=self.colors['text'])  # Base
        self.canvas.create_line(100, 280, 100, 50, width=4, fill=self.colors['text'])  # Pole
        self.canvas.create_line(100, 50, 200, 50, width=4, fill=self.colors['text'])   # Top beam
        self.canvas.create_line(200, 50, 200, 80, width=2, fill=self.colors['text'])   # Rope
    
    def draw_hangman(self):
        # Draw hangman parts based on attempts left
        self.canvas.delete("hangman")
        
        if self.attempts_left < 6:  # Head
            self.canvas.create_oval(180, 80, 220, 120, width=3, fill='white', outline=self.colors['text'], tags="hangman")
        
        if self.attempts_left < 5:  # Body
            self.canvas.create_line(200, 120, 200, 200, width=3, fill=self.colors['text'], tags="hangman")
        
        if self.attempts_left < 4:  # Left arm
            self.canvas.create_line(200, 140, 170, 160, width=3, fill=self.colors['text'], tags="hangman")
        
        if self.attempts_left < 3:  # Right arm
            self.canvas.create_line(200, 140, 230, 160, width=3, fill=self.colors['text'], tags="hangman")
        
        if self.attempts_left < 2:  # Left leg
            self.canvas.create_line(200, 200, 170, 240, width=3, fill=self.colors['text'], tags="hangman")
        
        if self.attempts_left < 1:  # Right leg
            self.canvas.create_line(200, 200, 230, 240, width=3, fill=self.colors['text'], tags="hangman")
    
    def update_word_display(self):
        # Show the word with guessed letters or underscores
        display_text = ""
        for letter in self.selected_word:
            if letter in self.guessed_letters:
                display_text += letter + " "
            else:
                display_text += "_ "
        
        self.word_display.config(text=display_text.strip())
    
    def update_attempts_display(self):
        self.attempts_display.config(
            text=f"{self.attempts_left} / {self.max_attempts}",
            fg=self.colors['danger'] if self.attempts_left <= 2 else self.colors['warning'] if self.attempts_left <= 4 else self.colors['success']
        )
        
        # Update window title
        self.root.title(f"Hangman Game - Attempts: {self.attempts_left}")
    
    def update_guessed_display(self):
        guessed_text = ", ".join(sorted(self.guessed_letters)) if self.guessed_letters else "No letters guessed yet"
        self.guessed_display.config(text=guessed_text)
    
    def guess_letter(self, letter):
        if self.game_over or letter in self.guessed_letters:
            return
        
        # Add letter to guessed list
        self.guessed_letters.append(letter)
        
        # Disable the button
        self.letter_buttons[letter].config(state='disabled')
        
        # Check if letter is in the word
        if letter in self.selected_word:
            # Correct guess
            self.letter_buttons[letter].config(bg=self.colors['success'])
        else:
            # Incorrect guess
            self.letter_buttons[letter].config(bg=self.colors['danger'])
            self.attempts_left -= 1
            self.draw_hangman()
        
        # Update displays
        self.update_word_display()
        self.update_attempts_display()
        self.update_guessed_display()
        
        # Check game status
        self.check_game_status()
    
    def check_game_status(self):
        # Check if player won
        won = all(letter in self.guessed_letters for letter in self.selected_word)
        
        if won:
            self.game_over = True
            self.show_game_result("win")
            return
        
        # Check if player lost
        if self.attempts_left <= 0:
            self.game_over = True
            self.show_game_result("lose")
    
    def show_game_result(self, result):
        if result == "win":
            title = "🎉 Congratulations!"
            message = f"You guessed the word: {self.selected_word}\n\nYou saved the hangman!"
            color = self.colors['success']
            
            # Add celebration effect
            self.word_display.config(fg=self.colors['success'])
        else:
            title = "💀 Game Over"
            message = f"The word was: {self.selected_word}\n\nBetter luck next time!"
            color = self.colors['danger']
            
            # Show the complete word
            display_text = " ".join(self.selected_word)
            self.word_display.config(text=display_text, fg=self.colors['danger'])
        
        # Disable all letter buttons
        for letter, btn in self.letter_buttons.items():
            btn.config(state='disabled')
        
        # Show message box
        messagebox.showinfo(title, message)
    
    def give_hint(self):
        if self.game_over:
            return
        
        # Find a letter in the word that hasn't been guessed yet
        unguessed_letters = [letter for letter in self.selected_word if letter not in self.guessed_letters]
        
        if unguessed_letters:
            # Give a random unguessed letter as hint
            hint_letter = random.choice(unguessed_letters)
            
            # Highlight the hint button briefly
            original_color = self.hint_btn.cget('bg')
            self.hint_btn.config(bg=self.colors['success'])
            self.root.after(500, lambda: self.hint_btn.config(bg=original_color))
            
            messagebox.showinfo(
                "💡 Hint", 
                f"Try the letter '{hint_letter}'\n\n(But remember, using hints might make the game too easy!)"
            )
        else:
            messagebox.showinfo("💡 Hint", "You've already guessed all the letters!")

def main():
    root = tk.Tk()
    app = HangmanGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
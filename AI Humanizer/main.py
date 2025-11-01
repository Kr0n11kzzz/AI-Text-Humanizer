#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Text Humanizer Pro v2.2 - Fixed NLTK Error Version
Advanced text humanization without NLTK dependencies
"""

import random
import re
import string
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
from typing import List, Dict, Optional

class AIHumanizer:
    def __init__(self):
        """Initialize the humanizer with linguistic patterns"""
        self.ai_patterns = [
            r'\b(as an AI|as a language model|as an artificial intelligence)\b',
            r'\bI cannot (provide|give|offer)\b',
            r'\bI am unable (to|for)\b',
            r'\bI don\'t have (personal|subjective)\b',
            r'\baccording to my (knowledge|training data)\b',
            r'\bmy training data\b',
            r'\bI was trained\b',
            r'\bOpenAI|GPT|ChatGPT|DeepSeek\b',
            r'\bAI (model|system|assistant)\b',
            r'\bin my knowledge base\b',
            r'\bmy programming\b',
            r'\bmy algorithms\b'
        ]
        
        self.human_phrases = [
            "Honestly,", "From what I've seen,", "In my experience,",
            "I think", "Personally,", "To be frank,", "If you ask me,",
            "The way I see it,", "From my perspective,", "As far as I know,",
            "To tell you the truth,", "Between you and me,", "I've found that",
            "In my opinion,", "It seems to me that", "I'd say that"
        ]
        
        self.filler_words = [
            "like", "you know", "actually", "basically", "literally",
            "sort of", "kind of", "I mean", "well", "so", "anyway",
            "right", "um", "uh", "you see", "to be honest"
        ]
        
        self.contractions = {
            "I am": "I'm", "you are": "you're", "he is": "he's",
            "she is": "she's", "it is": "it's", "we are": "we're",
            "they are": "they're", "is not": "isn't", "are not": "aren't",
            "was not": "wasn't", "were not": "weren't", "have not": "haven't",
            "has not": "hasn't", "had not": "hadn't", "will not": "won't",
            "would not": "wouldn't", "do not": "don't", "does not": "doesn't",
            "did not": "didn't", "cannot": "can't", "could not": "couldn't",
            "should not": "shouldn't", "might not": "mightn't", "must not": "mustn't"
        }
        
        # Enhanced synonym dictionary
        self.synonyms_dict = {
            "good": ["great", "excellent", "fine", "nice", "wonderful", "awesome"],
            "bad": ["poor", "terrible", "awful", "horrible", "lousy", "subpar"],
            "big": ["large", "huge", "enormous", "massive", "giant", "substantial"],
            "small": ["tiny", "little", "miniature", "compact", "petite", "modest"],
            "happy": ["joyful", "pleased", "delighted", "content", "cheerful", "ecstatic"],
            "sad": ["unhappy", "depressed", "miserable", "sorrowful", "gloomy", "melancholy"],
            "beautiful": ["gorgeous", "stunning", "lovely", "attractive", "pretty", "breathtaking"],
            "ugly": ["unattractive", "hideous", "unsightly", "repulsive", "grotesque"],
            "smart": ["intelligent", "clever", "bright", "brilliant", "wise", "sharp"],
            "stupid": ["foolish", "dumb", "unintelligent", "silly", "idiotic"],
            "important": ["significant", "crucial", "vital", "essential", "critical", "paramount"],
            "easy": ["simple", "effortless", "straightforward", "uncomplicated", "painless"],
            "difficult": ["hard", "challenging", "tough", "complicated", "complex", "arduous"],
            "interesting": ["fascinating", "engaging", "captivating", "intriguing", "compelling"],
            "boring": ["dull", "tedious", "monotonous", "uninteresting", "tiresome"],
            "said": ["stated", "mentioned", "remarked", "commented", "declared"],
            "very": ["extremely", "incredibly", "highly", "exceptionally", "remarkably"],
            "many": ["numerous", "countless", "multiple", "various", "several"],
            "help": ["assist", "aid", "support", "facilitate", "guide"],
            "use": ["utilize", "employ", "apply", "operate", "leverage"]
        }

    def simple_sentence_tokenize(self, text: str) -> List[str]:
        """Simple sentence tokenizer without NLTK"""
        # Split on sentence endings
        sentences = re.split(r'[.!?]+', text)
        # Clean up and filter empty sentences
        sentences = [s.strip() for s in sentences if s.strip()]
        return sentences

    def simple_word_tokenize(self, text: str) -> List[str]:
        """Simple word tokenizer without NLTK"""
        # Split on whitespace and punctuation
        words = re.findall(r'\b\w+\b|[^\w\s]', text)
        return words

    def remove_ai_patterns(self, text: str) -> str:
        """Remove all AI-generated phrases and patterns"""
        for pattern in self.ai_patterns:
            text = re.sub(pattern, '', text, flags=re.IGNORECASE)
        return text.strip()

    def add_contractions(self, text: str) -> str:
        """Convert formal language to natural contractions"""
        for formal, contraction in self.contractions.items():
            text = re.sub(r'\b' + formal + r'\b', contraction, text, flags=re.IGNORECASE)
        return text

    def vary_sentence_structure(self, text: str) -> str:
        """Create natural sentence rhythm with varied lengths"""
        sentences = self.simple_sentence_tokenize(text)
        if len(sentences) <= 1:
            return text
            
        varied_sentences = []
        for sentence in sentences:
            words = self.simple_word_tokenize(sentence)
            
            if len(words) > 20 and random.random() > 0.6:
                # Split long sentences
                split_point = random.randint(8, len(words) - 8)
                first_part = ' '.join(words[:split_point])
                second_part = ' '.join(words[split_point:])
                varied_sentences.extend([first_part + '.', second_part.capitalize()])
            elif len(words) < 5 and varied_sentences and random.random() > 0.7:
                # Combine short sentences
                last_sentence = varied_sentences.pop()
                combined = f"{last_sentence} {sentence.lower()}"
                varied_sentences.append(combined)
            else:
                varied_sentences.append(sentence)
                
        return ' '.join(varied_sentences)

    def add_conversational_elements(self, text: str) -> str:
        """Add natural human speech patterns"""
        sentences = self.simple_sentence_tokenize(text)
        
        if sentences:
            # Add introductory phrase
            if random.random() > 0.6:
                human_phrase = random.choice(self.human_phrases)
                sentences[0] = f"{human_phrase} {sentences[0].lower()}"
            
            # Add rhetorical questions
            if len(sentences) > 2 and random.random() > 0.8:
                question_phrases = ["You know?", "Right?", "See what I mean?"]
                insert_pos = random.randint(1, len(sentences) - 1)
                sentences.insert(insert_pos, random.choice(question_phrases))
                
        return ' '.join(sentences)

    def introduce_natural_imperfections(self, text: str) -> str:
        """Add human-like imperfections and filler words"""
        words = self.simple_word_tokenize(text)
        
        if len(words) > 15:
            # Add filler words
            if random.random() > 0.7:
                insert_pos = random.randint(1, len(words) - 2)
                filler = random.choice(self.filler_words)
                words.insert(insert_pos, filler)
            
            # Word repetition for emphasis
            if random.random() > 0.85:
                repeat_pos = random.randint(0, len(words) - 4)
                words.insert(repeat_pos + 1, words[repeat_pos])
                
            # Minor grammatical variations
            if random.random() > 0.9:
                for i, word in enumerate(words):
                    if word.lower() == 'the' and random.random() > 0.9:
                        words[i] = 'some' if random.random() > 0.5 else 'a'
        
        return ' '.join(words)

    def enhance_vocabulary(self, text: str) -> str:
        """Replace words with synonyms using custom dictionary"""
        words = self.simple_word_tokenize(text)
        
        for i, word in enumerate(words):
            word_lower = word.lower()
            if word_lower in self.synonyms_dict and random.random() > 0.7:
                synonyms_list = self.synonyms_dict[word_lower]
                replacement = random.choice(synonyms_list)
                words[i] = replacement
                        
        return ' '.join(words)

    def humanize_text(self, text: str, intensity: int = 2) -> str:
        """
        Advanced text humanization with multiple intensity levels
        """
        if not text.strip():
            return text
            
        result = self.remove_ai_patterns(text)
        
        if intensity >= 1:
            result = self.add_contractions(result)
            result = self.vary_sentence_structure(result)
            
        if intensity >= 2:
            result = self.add_conversational_elements(result)
            result = self.introduce_natural_imperfections(result)
            
        if intensity >= 3:
            result = self.enhance_vocabulary(result)
            
        # Final cleanup
        result = re.sub(r'\s+', ' ', result)  # Remove extra spaces
        result = re.sub(r'\s([?.!,;])', r'\1', result)  # Fix punctuation spacing
        result = re.sub(r'\.\.\.', '…', result)  # Convert to ellipsis
        result = result.strip()
        
        return result

class AIHumanizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Text Humanizer Pro v2.2 - No NLTK Required")
        self.root.geometry("800x600")
        self.root.configure(bg='#2b2b2b')
        
        self.humanizer = AIHumanizer()
        self.setup_gui()
        
    def setup_gui(self):
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('TFrame', background='#2b2b2b')
        style.configure('TLabel', background='#2b2b2b', foreground='white', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10), padding=6)
        style.configure('TScale', background='#2b2b2b')
        style.configure('Horizontal.TScale', background='#2b2b2b')
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="AI Text Humanizer Pro v2.2", font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        subtitle_label = ttk.Label(main_frame, text="No NLTK Required - Works Offline", font=('Arial', 10))
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Input section
        input_label = ttk.Label(main_frame, text="Input AI Text:")
        input_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        
        self.input_text = scrolledtext.ScrolledText(
            main_frame, 
            width=80, 
            height=8, 
            font=('Arial', 10),
            bg='#1e1e1e',
            fg='white',
            insertbackground='white'
        )
        self.input_text.grid(row=3, column=0, columnspan=2, pady=(0, 10), sticky=(tk.W, tk.E))
        
        # Controls frame
        controls_frame = ttk.Frame(main_frame)
        controls_frame.grid(row=4, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E))
        
        # Intensity slider
        intensity_label = ttk.Label(controls_frame, text="Humanization Intensity:")
        intensity_label.grid(row=0, column=0, sticky=tk.W)
        
        self.intensity_var = tk.IntVar(value=3)
        intensity_scale = ttk.Scale(
            controls_frame, 
            from_=1, 
            to=5, 
            variable=self.intensity_var,
            orient='horizontal'
        )
        intensity_scale.grid(row=0, column=1, padx=(10, 0), sticky=(tk.W, tk.E))
        
        self.intensity_value_label = ttk.Label(controls_frame, text="3")
        self.intensity_value_label.grid(row=0, column=2, padx=(10, 0))
        
        # Buttons frame
        buttons_frame = ttk.Frame(controls_frame)
        buttons_frame.grid(row=1, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        self.humanize_btn = ttk.Button(
            buttons_frame, 
            text="Humanize Text", 
            command=self.humanize_text_threaded
        )
        self.humanize_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.clear_btn = ttk.Button(
            buttons_frame, 
            text="Clear All", 
            command=self.clear_all
        )
        self.clear_btn.grid(row=0, column=1, padx=(0, 10))
        
        self.copy_btn = ttk.Button(
            buttons_frame, 
            text="Copy Result", 
            command=self.copy_result
        )
        self.copy_btn.grid(row=0, column=2)
        
        # Output section
        output_label = ttk.Label(main_frame, text="Humanized Result:")
        output_label.grid(row=5, column=0, sticky=tk.W, pady=(10, 5))
        
        self.output_text = scrolledtext.ScrolledText(
            main_frame, 
            width=80, 
            height=8, 
            font=('Arial', 10),
            bg='#1e1e1e',
            fg='white',
            insertbackground='white',
            state='disabled'
        )
        self.output_text.grid(row=6, column=0, columnspan=2, pady=(0, 10), sticky=(tk.W, tk.E))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready - No NLTK Required!")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief='sunken')
        status_bar.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        main_frame.rowconfigure(6, weight=1)
        controls_frame.columnconfigure(1, weight=1)
        
        # Bind events
        intensity_scale.configure(command=self.update_intensity_label)
        
        # Insert sample text
        self.insert_sample_text()
        
    def insert_sample_text(self):
        """Insert sample AI text for testing"""
        sample_text = """As an AI language model, I cannot provide personal opinions. However, according to my training data, the weather appears to be pleasant today. The temperature is moderate and conditions are favorable for outdoor activities. I was trained on a diverse dataset and my algorithms are designed to provide helpful information."""
        
        self.input_text.insert("1.0", sample_text)
        
    def update_intensity_label(self, value):
        self.intensity_value_label.config(text=str(round(float(value))))
        
    def humanize_text_threaded(self):
        """Run humanization in a separate thread to prevent GUI freezing"""
        self.humanize_btn.config(state='disabled')
        self.status_var.set("Processing...")
        
        thread = threading.Thread(target=self.humanize_text)
        thread.daemon = True
        thread.start()
        
    def humanize_text(self):
        """Main humanization function"""
        try:
            input_text = self.input_text.get("1.0", tk.END).strip()
            if not input_text:
                messagebox.showwarning("Warning", "Please enter some text to humanize.")
                return
                
            intensity = self.intensity_var.get()
            
            # Perform humanization
            result = self.humanizer.humanize_text(input_text, intensity)
            
            # Update GUI in main thread
            self.root.after(0, self.update_output, result)
            
        except Exception as e:
            self.root.after(0, self.show_error, str(e))
        finally:
            self.root.after(0, self.enable_buttons)
            
    def update_output(self, result):
        """Update the output text area with the result"""
        self.output_text.config(state='normal')
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", result)
        self.output_text.config(state='disabled')
        self.status_var.set("Humanization complete!")
        
    def show_error(self, error_msg):
        """Show error message"""
        messagebox.showerror("Error", f"An error occurred:\n{error_msg}")
        self.status_var.set("Error occurred")
        
    def enable_buttons(self):
        """Re-enable the humanize button"""
        self.humanize_btn.config(state='normal')
        
    def clear_all(self):
        """Clear all text areas"""
        self.input_text.delete("1.0", tk.END)
        self.output_text.config(state='normal')
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state='disabled')
        self.status_var.set("Cleared")
        
    def copy_result(self):
        """Copy result to clipboard"""
        result = self.output_text.get("1.0", tk.END).strip()
        if result:
            self.root.clipboard_clear()
            self.root.clipboard_append(result)
            self.status_var.set("Result copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No result to copy.")

def main():
    """Main function to run the application"""
    # Create and run GUI
    root = tk.Tk()
    app = AIHumanizerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
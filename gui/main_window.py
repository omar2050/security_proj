"""
GUI Main Window for Cryptography Application
Uses Tkinter for the graphical user interface.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

from algorithms.caesar import CaesarCipher
from algorithms.monoalphabetic import MonoalphabeticCipher
from algorithms.playfair import PlayfairCipher
from algorithms.vigenere import VigenereCipher
from algorithms.autokey import AutokeyCipher
from algorithms.rail_fence import RailFenceCipher
from algorithms.row_transposition import RowTranspositionCipher
from algorithms.des import DES


class CryptoAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Cryptography Encryption and Decryption Tool")
        self.root.geometry("700x650")
        self.root.resizable(False, False)
        
        # Initialize algorithm classes
        self.algorithms = {
            "Caesar Cipher": CaesarCipher(),
            "Monoalphabetic Cipher": MonoalphabeticCipher(),
            "Playfair Cipher": PlayfairCipher(),
            "Vigenère Cipher": VigenereCipher(),
            "Autokey Cipher": AutokeyCipher(),
            "Rail Fence Cipher": RailFenceCipher(),
            "Row Transposition Cipher": RowTranspositionCipher(),
            "DES": DES()
        }
        
        # Create the GUI
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        
        # Main frame with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title Label
        title_label = ttk.Label(main_frame, text="Cryptography Encryption and Decryption Tool", 
                               font=("Arial", 14, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Algorithm Selection
        algo_label = ttk.Label(main_frame, text="Select Algorithm:")
        algo_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.algo_var = tk.StringVar(value="Caesar Cipher")
        algo_dropdown = ttk.Combobox(main_frame, textvariable=self.algo_var, 
                                    values=list(self.algorithms.keys()),
                                    state="readonly", width=35)
        algo_dropdown.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Operation Selection
        op_label = ttk.Label(main_frame, text="Operation:")
        op_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        
        op_frame = ttk.Frame(main_frame)
        op_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        
        self.operation_var = tk.StringVar(value="Encrypt")
        encrypt_radio = ttk.Radiobutton(op_frame, text="Encrypt", variable=self.operation_var, value="Encrypt")
        encrypt_radio.pack(side=tk.LEFT, padx=5)
        
        decrypt_radio = ttk.Radiobutton(op_frame, text="Decrypt", variable=self.operation_var, value="Decrypt")
        decrypt_radio.pack(side=tk.LEFT, padx=5)
        
        # Input Text
        input_label = ttk.Label(main_frame, text="Input Text:")
        input_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        self.input_text = scrolledtext.ScrolledText(main_frame, height=5, width=45, wrap=tk.WORD)
        self.input_text.grid(row=3, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Key Input
        key_label = ttk.Label(main_frame, text="Key:")
        key_label.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        self.key_entry = ttk.Entry(main_frame, width=45)
        self.key_entry.grid(row=4, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Key hint label
        self.key_hint = ttk.Label(main_frame, text="", foreground="gray", font=("Arial", 9))
        self.key_hint.grid(row=5, column=1, sticky=tk.W, pady=2)
        
        # Bind algorithm change event to update hints
        algo_dropdown.bind("<<ComboboxSelected>>", self._update_key_hint)
        self._update_key_hint(None)
        
        # Process Button
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=10)
        
        process_button = ttk.Button(button_frame, text="Process", command=self._process)
        process_button.pack(side=tk.LEFT, padx=5)
        
        clear_button = ttk.Button(button_frame, text="Clear All", command=self._clear_all)
        clear_button.pack(side=tk.LEFT, padx=5)
        
        # Output Text
        output_label = ttk.Label(main_frame, text="Output:")
        output_label.grid(row=7, column=0, sticky=tk.W, pady=5)
        
        self.output_text = scrolledtext.ScrolledText(main_frame, height=6, width=45, 
                                                     state=tk.DISABLED, wrap=tk.WORD)
        self.output_text.grid(row=7, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        main_frame.rowconfigure(7, weight=1)
    
    def _update_key_hint(self, event):
        """Update the key hint based on the selected algorithm."""
        algo = self.algo_var.get()
        
        hints = {
            "Caesar Cipher": "Key: Integer shift value (e.g., 3)",
            "Monoalphabetic Cipher": "Key: 26-letter substitution alphabet",
            "Playfair Cipher": "Key: Keyword (e.g., 'KEYWORD')",
            "Vigenère Cipher": "Key: Keyword (e.g., 'KEY')",
            "Autokey Cipher": "Key: Keyword (e.g., 'KEY')",
            "Rail Fence Cipher": "Key: Number of rails (e.g., 3)",
            "Row Transposition Cipher": "Key: Numeric sequence (e.g., 4312567)",
            "DES": "Key: 8-character key (e.g., 'PASSWORD')"
        }
        
        self.key_hint.config(text=hints.get(algo, ""))
    
    def _process(self):
        """Process the encryption or decryption."""
        try:
            algo_name = self.algo_var.get()
            operation = self.operation_var.get()
            input_text = self.input_text.get("1.0", tk.END).strip()
            key = self.key_entry.get().strip()
            
            if not input_text:
                messagebox.showwarning("Input Error", "Please enter input text.")
                return
            
            if not key:
                messagebox.showwarning("Key Error", "Please enter a key.")
                return
            
            # Get the algorithm
            algorithm = self.algorithms[algo_name]
            
            # Process
            if operation == "Encrypt":
                result = algorithm.encrypt(input_text, key)
            else:
                result = algorithm.decrypt(input_text, key)
            
            # Display result
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)
            self.output_text.config(state=tk.DISABLED)
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def _clear_all(self):
        """Clear all fields."""
        self.input_text.delete("1.0", tk.END)
        self.key_entry.delete(0, tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)


def main():
    """Main entry point for the GUI."""
    root = tk.Tk()
    app = CryptoAppGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

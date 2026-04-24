"""
Playfair Cipher Implementation
Uses a 5x5 grid derived from a keyword. Encrypts pairs of letters (digraphs).
"""

class PlayfairCipher:
    def __init__(self):
        self.grid = []
        self.position_map = {}
    
    def _prepare_key(self, key):
        """Prepare the key by removing duplicates and adding missing letters."""
        key = key.upper().replace('J', 'I')  # J is treated as I
        key_chars = []
        seen = set()
        
        for char in key:
            if char.isalpha() and char not in seen:
                key_chars.append(char)
                seen.add(char)
        
        # Add remaining letters
        for char in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':  # Note: no J
            if char not in seen:
                key_chars.append(char)
        
        return key_chars
    
    def _create_grid(self, key):
        """Create the 5x5 Playfair grid from the key."""
        key_chars = self._prepare_key(key)
        self.grid = [key_chars[i*5:(i+1)*5] for i in range(5)]
        
        # Create position map for quick lookup
        self.position_map = {}
        for i in range(5):
            for j in range(5):
                self.position_map[self.grid[i][j]] = (i, j)
    
    def _prepare_text(self, text):
        """Prepare text for encryption by removing non-letters and replacing J with I."""
        text = text.upper().replace('J', 'I')
        text = ''.join(c for c in text if c.isalpha())
        
        # Insert 'X' between repeated letters and at end if odd length
        prepared = ""
        i = 0
        while i < len(text):
            prepared += text[i]
            if i + 1 < len(text):
                if text[i] == text[i + 1]:
                    prepared += 'X'
                else:
                    prepared += text[i + 1]
                    i += 1
            i += 1
        
        # If odd length, add 'X'
        if len(prepared) % 2 != 0:
            prepared += 'X'
        
        return prepared
    
    def encrypt(self, text, key):
        """
        Encrypts text using Playfair Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: The keyword for grid generation
        
        Returns:
            Encrypted text
        """
        self._create_grid(key)
        prepared_text = self._prepare_text(text)
        
        result = ""
        for i in range(0, len(prepared_text), 2):
            char1 = prepared_text[i]
            char2 = prepared_text[i + 1]
            
            r1, c1 = self.position_map[char1]
            r2, c2 = self.position_map[char2]
            
            if r1 == r2:
                # Same row: shift right (wrap around)
                result += self.grid[r1][(c1 + 1) % 5]
                result += self.grid[r2][(c2 + 1) % 5]
            elif c1 == c2:
                # Same column: shift down (wrap around)
                result += self.grid[(r1 + 1) % 5][c1]
                result += self.grid[(r2 + 1) % 5][c2]
            else:
                # Rectangle: swap columns
                result += self.grid[r1][c2]
                result += self.grid[r2][c1]
        
        return result
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with Playfair Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: The keyword used for encryption
        
        Returns:
            Decrypted plaintext
        """
        self._create_grid(key)
        text = text.upper().replace('J', 'I')
        
        result = ""
        for i in range(0, len(text), 2):
            if i + 1 >= len(text):
                break
            
            char1 = text[i]
            char2 = text[i + 1]
            
            if char1 not in self.position_map or char2 not in self.position_map:
                continue
            
            r1, c1 = self.position_map[char1]
            r2, c2 = self.position_map[char2]
            
            if r1 == r2:
                # Same row: shift left (wrap around)
                result += self.grid[r1][(c1 - 1) % 5]
                result += self.grid[r2][(c2 - 1) % 5]
            elif c1 == c2:
                # Same column: shift up (wrap around)
                result += self.grid[(r1 - 1) % 5][c1]
                result += self.grid[(r2 - 1) % 5][c2]
            else:
                # Rectangle: swap columns
                result += self.grid[r1][c2]
                result += self.grid[r2][c1]
        
        return result

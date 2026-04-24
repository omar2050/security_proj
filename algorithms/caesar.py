"""
Caesar Cipher Implementation
Shifts each letter by a fixed number of positions in the alphabet.
"""

class CaesarCipher:
    def encrypt(self, text, key):
        """
        Encrypts text using Caesar Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: The shift value (integer)
        
        Returns:
            Encrypted text with letters shifted by key positions
        """
        result = ""
        shift = int(key) % 26
        
        for char in text:
            if char.isalpha():
                # Determine if uppercase or lowercase
                base = ord('A') if char.isupper() else ord('a')
                # Shift the character
                shifted = (ord(char) - base + shift) % 26
                result += chr(base + shifted)
            else:
                # Keep non-alphabetic characters unchanged
                result += char
        
        return result
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with Caesar Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: The shift value (integer) used for encryption
        
        Returns:
            Decrypted plaintext
        """
        # Decryption is encryption with negative shift
        return self.encrypt(text, -int(key))

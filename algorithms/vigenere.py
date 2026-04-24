"""
Vigenère Cipher Implementation
Uses a keyword where each letter indicates a shift value. The keyword is repeated
to match the length of the plaintext.
"""

class VigenereCipher:
    def encrypt(self, text, key):
        """
        Encrypts text using Vigenère Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: The keyword (repeated to match text length)
        
        Returns:
            Encrypted text
        """
        key = key.upper()
        result = ""
        key_index = 0
        
        for char in text:
            if char.isalpha():
                # Get the shift value from the key
                shift = ord(key[key_index % len(key)]) - ord('A')
                
                # Determine if uppercase or lowercase
                base = ord('A') if char.isupper() else ord('a')
                
                # Apply the shift
                encrypted = chr((ord(char) - base + shift) % 26 + base)
                result += encrypted
                
                # Move to next key character
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result += char
        
        return result
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with Vigenère Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: The keyword used for encryption
        
        Returns:
            Decrypted plaintext
        """
        key = key.upper()
        result = ""
        key_index = 0
        
        for char in text:
            if char.isalpha():
                # Get the shift value from the key
                shift = ord(key[key_index % len(key)]) - ord('A')
                
                # Determine if uppercase or lowercase
                base = ord('A') if char.isupper() else ord('a')
                
                # Apply the reverse shift
                decrypted = chr((ord(char) - base - shift) % 26 + base)
                result += decrypted
                
                # Move to next key character
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result += char
        
        return result

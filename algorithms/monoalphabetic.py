"""
Monoalphabetic Cipher Implementation
Uses a substitution alphabet where each letter maps to another fixed letter.
"""

class MonoalphabeticCipher:
    def encrypt(self, text, key):
        """
        Encrypts text using Monoalphabetic Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: 26-character substitution alphabet (must be exactly 26 unique letters)
        
        Returns:
            Encrypted text with each letter replaced according to the key
        """
        # Clean the key - take only alphabetic characters and convert to uppercase
        key = ''.join(c.upper() for c in key if c.isalpha())
        
        # If key is shorter than 26, pad with remaining letters
        if len(key) < 26:
            used = set(key)
            for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                if c not in used:
                    key += c
        
        # Trim to 26 characters
        key = key[:26]
        
        # Create substitution mapping
        normal_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        substitution = {}
        
        for i, char in enumerate(normal_alphabet):
            substitution[char] = key[i]
            substitution[char.lower()] = key[i].lower()
        
        result = ""
        for char in text:
            if char.isalpha():
                result += substitution.get(char, char)
            else:
                result += char
        
        return result
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with Monoalphabetic Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: The 26-character substitution alphabet used for encryption
        
        Returns:
            Decrypted plaintext
        """
        # Clean the key
        key = ''.join(c.upper() for c in key if c.isalpha())
        
        # If key is shorter than 26, pad with remaining letters
        if len(key) < 26:
            used = set(key)
            for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
                if c not in used:
                    key += c
        
        key = key[:26]
        
        # Create reverse substitution mapping
        normal_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        reverse_substitution = {}
        
        for i, char in enumerate(normal_alphabet):
            reverse_substitution[key[i]] = char
            reverse_substitution[key[i].lower()] = char.lower()
        
        result = ""
        for char in text:
            if char.isalpha():
                result += reverse_substitution.get(char, char)
            else:
                result += char
        
        return result

"""
Autokey Cipher Implementation
Similar to Vigenère, but uses the plaintext itself as part of the key after the initial keyword.
"""

class AutokeyCipher:
    def encrypt(self, text, key):
        """
        Encrypts text using Autokey Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: The initial keyword (the plaintext becomes the key after this)
        
        Returns:
            Encrypted text
        """
        key = key.upper()
        plaintext_clean = ''.join(c.upper() for c in text if c.isalpha())
        
        # Build the full key: initial key + plaintext
        full_key = key + plaintext_clean
        
        result = ""
        key_index = 0
        
        for char in text:
            if char.isalpha():
                # Get the shift value from the key
                shift = ord(full_key[key_index]) - ord('A')
                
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
        Decrypts text encrypted with Autokey Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: The initial keyword used for encryption
        
        Returns:
            Decrypted plaintext
        """
        key = key.upper()
        ciphertext_clean = ''.join(c.upper() for c in text if c.isalpha())
        
        result = ""
        plaintext_chars = ""
        key_index = 0
        full_key = key
        
        for char in text:
            if char.isalpha():
                # Get the shift value from the current key
                shift = ord(full_key[key_index]) - ord('A')
                
                # Determine if uppercase or lowercase
                base = ord('A') if char.isupper() else ord('a')
                
                # Apply the reverse shift
                decrypted = chr((ord(char) - base - shift) % 26 + base)
                result += decrypted
                plaintext_chars += decrypted.upper()
                
                # Expand the full key with the decrypted plaintext character
                full_key += decrypted.upper()
                
                # Move to next key character
                key_index += 1
            else:
                # Keep non-alphabetic characters unchanged
                result += char
        
        return result

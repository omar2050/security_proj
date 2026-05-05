class VigenereCipher:
    def encrypt(self, text, key):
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

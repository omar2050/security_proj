class CaesarCipher:
    def encrypt(self, text, key):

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
        # Decryption is encryption with negative shift
        return self.encrypt(text, -int(key))

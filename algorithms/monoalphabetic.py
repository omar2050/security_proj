class MonoalphabeticCipher:
    def encrypt(self, text, key):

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

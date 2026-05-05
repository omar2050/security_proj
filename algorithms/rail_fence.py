class RailFenceCipher:
    def encrypt(self, text, key):
        try:
            rails = int(key)
        except (ValueError, TypeError):
            rails = 2
        
        if rails < 2:
            rails = 2
        
        if len(text) <= rails:
            return text
        
        # Create rail structure
        rail_fence = [[] for _ in range(rails)]
        
        # Write text in zigzag pattern
        rail = 0
        direction = 1  # 1 for down, -1 for up
        
        for char in text:
            rail_fence[rail].append(char)
            
            # Change direction at top and bottom
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            
            rail += direction
        
        # Read off by rails
        result = ""
        for fence in rail_fence:
            result += ''.join(fence)
        
        return result
    
    def decrypt(self, text, key):
        try:
            rails = int(key)
        except (ValueError, TypeError):
            rails = 2
        
        if rails < 2:
            rails = 2
        
        if len(text) <= rails:
            return text
        
        # Calculate the length of each rail
        rail_lengths = [0] * rails
        rail = 0
        direction = 1
        
        for _ in range(len(text)):
            rail_lengths[rail] += 1
            
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            
            rail += direction
        
        # Split the ciphertext by rail lengths
        rail_texts = []
        pos = 0
        for length in rail_lengths:
            rail_texts.append(text[pos:pos + length])
            pos += length
        
        # Reconstruct the original text
        result = ""
        rail_indices = [0] * rails
        rail = 0
        direction = 1
        
        for _ in range(len(text)):
            result += rail_texts[rail][rail_indices[rail]]
            rail_indices[rail] += 1
            
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            
            rail += direction
        
        return result

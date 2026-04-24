"""
DES (Data Encryption Standard) Implementation
A block cipher that encrypts 64-bit blocks using a 56-bit key (64 bits with parity).
This is a simplified educational implementation.
"""

class DES:
    # Permutation tables for DES
    INITIAL_PERM = [
        57, 49, 41, 33, 25, 17, 9, 1,
        59, 51, 43, 35, 27, 19, 11, 3,
        61, 53, 45, 37, 29, 21, 13, 5,
        63, 55, 47, 39, 31, 23, 15, 7,
        56, 48, 40, 32, 24, 16, 8, 0,
        58, 50, 42, 34, 26, 18, 10, 2,
        60, 52, 44, 36, 28, 20, 12, 4,
        62, 54, 46, 38, 30, 22, 14, 6
    ]
    
    FINAL_PERM = [
        39, 7, 47, 15, 55, 23, 63, 31,
        38, 6, 46, 14, 54, 22, 62, 30,
        37, 5, 45, 13, 53, 21, 61, 29,
        36, 4, 44, 12, 52, 20, 60, 28,
        35, 3, 43, 11, 51, 19, 59, 27,
        34, 2, 42, 10, 50, 18, 58, 26,
        33, 1, 41, 9, 49, 17, 57, 25,
        32, 0, 40, 8, 48, 16, 56, 24
    ]
    
    EXPANSION = [
        31, 0, 1, 2, 3, 4,
        3, 4, 5, 6, 7, 8,
        7, 8, 9, 10, 11, 12,
        11, 12, 13, 14, 15, 16,
        15, 16, 17, 18, 19, 20,
        19, 20, 21, 22, 23, 24,
        23, 24, 25, 26, 27, 28,
        27, 28, 29, 30, 31, 0
    ]
    
    S_BOXES = [
        # S1
        [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
         [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
         [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 0, 5],
         [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
        # S2
        [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
         [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
         [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 15, 3, 12, 0],
         [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
        # S3
        [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
         [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
         [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
         [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
        # S4
        [[7, 13, 14, 3, 4, 15, 2, 8, 1, 6, 11, 5, 0, 9, 10, 12],
         [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
         [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
         [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
        # S5
        [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
         [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
         [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
         [11, 8, 12, 2, 10, 1, 7, 6, 4, 10, 13, 14, 4, 1, 5, 11]],
        # S6
        [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
         [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
         [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
         [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
        # S7
        [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
         [13, 0, 11, 5, 12, 1, 2, 15, 3, 10, 14, 4, 7, 6, 8, 9],
         [6, 13, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
         [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
        # S8
        [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
         [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
         [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
         [2, 1, 14, 7, 6, 11, 13, 0, 5, 3, 8, 4, 15, 10, 12, 9]]
    ]
    
    P_BOX = [
        15, 6, 19, 20, 28, 11, 27, 16,
        0, 14, 22, 25, 4, 17, 30, 9,
        1, 7, 23, 13, 31, 26, 2, 8,
        18, 12, 29, 5, 21, 10, 3, 24
    ]
    
    def _text_to_bits(self, text):
        """Convert text to binary string (8 bits per character)."""
        binary = ""
        for char in text:
            binary += format(ord(char) if isinstance(char, str) else char, '08b')
        return binary
    
    def _bits_to_text(self, bits):
        """Convert binary string back to text."""
        text = ""
        for i in range(0, len(bits), 8):
            byte = bits[i:i+8]
            if len(byte) == 8:
                text += chr(int(byte, 2))
        return text
    
    def _pad_to_8(self, text):
        """Pad text to 8-character blocks."""
        while len(text) % 8 != 0:
            text += '\x00'
        return text
    
    def _permute(self, text, perm_table):
        """Apply a permutation table to the text."""
        text_bits = self._text_to_bits(text)
        permuted = ""
        for index in perm_table:
            permuted += text_bits[index]
        return permuted
    
    def encrypt(self, text, key):
        """
        Encrypts text using DES.
        
        Args:
            text: The plaintext to encrypt (will be padded to 8-char blocks)
            key: 8-character key (64 bits, with parity)
        
        Returns:
            Encrypted text
        """
        text = self._pad_to_8(text)
        key = key[:8].ljust(8, '\x00')
        
        result = ""
        for i in range(0, len(text), 8):
            block = text[i:i+8]
            encrypted_block = self._encrypt_block(block, key)
            result += encrypted_block
        
        return result
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with DES.
        
        Args:
            text: The ciphertext to decrypt
            key: The 8-character key used for encryption
        
        Returns:
            Decrypted plaintext
        """
        key = key[:8].ljust(8, '\x00')
        
        result = ""
        for i in range(0, len(text), 8):
            block = text[i:i+8]
            if len(block) == 8:
                decrypted_block = self._decrypt_block(block, key)
                result += decrypted_block
        
        return result.rstrip('\x00')
    
    def _encrypt_block(self, block, key):
        """Encrypt a single 8-character block."""
        # Initial permutation
        perm_block = self._permute(block, self.INITIAL_PERM)
        
        # Split into left and right halves
        left = perm_block[:32]
        right = perm_block[32:]
        
        # 16 rounds
        for round_num in range(16):
            new_right = self._feistel_round(right, key, round_num)
            new_right = ''.join(str(int(left[i]) ^ int(new_right[i])) for i in range(32))
            left = right
            right = new_right
        
        # Combine and apply final permutation
        combined = right + left
        result = self._permute(self._bits_to_text(combined), self.FINAL_PERM)
        
        return self._bits_to_text(result)
    
    def _decrypt_block(self, block, key):
        """Decrypt a single 8-character block."""
        # Initial permutation
        perm_block = self._permute(block, self.INITIAL_PERM)
        
        # Split into left and right halves
        left = perm_block[:32]
        right = perm_block[32:]
        
        # 16 rounds (in reverse order for decryption)
        for round_num in range(15, -1, -1):
            new_right = self._feistel_round(right, key, round_num)
            new_right = ''.join(str(int(left[i]) ^ int(new_right[i])) for i in range(32))
            left = right
            right = new_right
        
        # Combine and apply final permutation
        combined = right + left
        result = self._permute(self._bits_to_text(combined), self.FINAL_PERM)
        
        return self._bits_to_text(result)
    
    def _feistel_round(self, right, key, round_num):
        """Perform a single Feistel round."""
        # Expand right half
        expanded = ""
        for index in self.EXPANSION:
            expanded += right[index]
        
        # Simplified: use key directly (proper DES uses key schedule)
        key_bits = self._text_to_bits(key)
        xored = ''.join(str(int(expanded[i]) ^ int(key_bits[i % len(key_bits)])) for i in range(48))
        
        # S-box substitution (simplified)
        substituted = ""
        for i in range(8):
            six_bits = xored[i*6:(i+1)*6]
            if len(six_bits) == 6:
                row = int(six_bits[0] + six_bits[5], 2)
                col = int(six_bits[1:5], 2)
                s_box = self.S_BOXES[i]
                value = s_box[row][col]
                substituted += format(value, '04b')
        
        # P-box permutation
        permuted = ""
        for index in self.P_BOX:
            if index < len(substituted):
                permuted += substituted[index]
        
        return permuted

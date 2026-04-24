"""
Row Transposition Cipher Implementation
Rearranges columns of text based on a numeric key sequence.
"""

class RowTranspositionCipher:
    def _parse_key(self, key):
        """
        Parse the key into a numeric sequence.
        For example, '4312567' becomes [4, 3, 1, 2, 5, 6, 7]
        """
        key_str = str(key).strip()
        key_list = [int(d) for d in key_str if d.isdigit()]
        
        if not key_list:
            return [1, 2, 3]  # Default key
        
        return key_list
    
    def encrypt(self, text, key):
        """
        Encrypts text using Row Transposition Cipher.
        
        Args:
            text: The plaintext to encrypt
            key: Numeric key sequence (e.g., '4312567')
        
        Returns:
            Encrypted text
        """
        key_list = self._parse_key(key)
        
        # Remove spaces and arrange text in rows
        text_clean = text.replace(' ', '')
        num_cols = len(key_list)
        
        if num_cols == 0:
            return text
        
        # Pad with spaces if necessary
        remainder = len(text_clean) % num_cols
        if remainder != 0:
            text_clean += ' ' * (num_cols - remainder)
        
        # Create the matrix
        rows = len(text_clean) // num_cols
        matrix = []
        for i in range(rows):
            matrix.append(list(text_clean[i * num_cols:(i + 1) * num_cols]))
        
        # Create index mapping: position -> order
        # For key [4, 3, 1, 2], we want to read columns in order 3, 4, 2, 1
        # So index mapping is: position 0 (value 4) -> read 4th, position 1 (value 3) -> read 3rd, etc.
        
        # Get sorted positions by key values
        indexed_key = [(key_val, idx) for idx, key_val in enumerate(key_list)]
        indexed_key.sort()
        
        # Read columns in the order specified by the sorted key
        result = ""
        for key_val, col_idx in indexed_key:
            for row in matrix:
                result += row[col_idx]
        
        return result.strip()
    
    def decrypt(self, text, key):
        """
        Decrypts text encrypted with Row Transposition Cipher.
        
        Args:
            text: The ciphertext to decrypt
            key: Numeric key sequence used for encryption
        
        Returns:
            Decrypted plaintext
        """
        key_list = self._parse_key(key)
        num_cols = len(key_list)
        
        if num_cols == 0 or len(text) == 0:
            return text
        
        # Pad text if necessary
        remainder = len(text) % num_cols
        if remainder != 0:
            text += ' ' * (num_cols - remainder)
        
        rows = len(text) // num_cols
        
        # Create index mapping: which column each position should read from
        indexed_key = [(key_val, idx) for idx, key_val in enumerate(key_list)]
        indexed_key.sort()
        
        # Build the matrix by reading from ciphertext
        matrix = [[''] * num_cols for _ in range(rows)]
        
        # Read columns in the order they appear in the ciphertext
        text_pos = 0
        for key_val, col_idx in indexed_key:
            for row_idx in range(rows):
                matrix[row_idx][col_idx] = text[text_pos]
                text_pos += 1
        
        # Read the matrix row by row to get the plaintext
        result = ""
        for row in matrix:
            result += ''.join(row)
        
        return result.strip()

text = 'Hello Zaira'
custom_key = 'python'

def vigenere(message, key, direction=1):
    key = key.lower()
    key_index = 0
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    final = ''
    
    for char in message.lower():
        if char == ' ' or char not in alphabet:
            final += char
        elif char in alphabet:
            key_char = key[key_index % len(key)]
            offset = alphabet.index(key_char)
            index = alphabet.index(char)
            new_index = (index + offset * direction) % len(alphabet)
            final += alphabet[new_index]
            key_index += 1
        else:
            final += char  # Preserve punctuation, etc.
            
    return final


def encrypt(text, created_key):
    return vigenere(text, created_key)

def decrypt(text, created_key):
    return vigenere(text, created_key, direction=-1)

encryption = encrypt(text, custom_key)
print(encryption)
decryption = decrypt(encryption, custom_key)
print(decryption)

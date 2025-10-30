import random

def text_to_bits(text):
    return ''.join(format(ord(c), '08b') for c in text)

def bits_to_text(bits):
    return ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8))

def xor_bits(a, b):
    return ''.join(str(int(x) ^ int(y)) for x, y in zip(a, b))

texto = "Hola, mundo!"
print(f"Texto original: {texto}")


key_bits = ''.join(random.choice('01') for _ in range(len(texto)))
print(f"Llave generada: {key_bits}")

text_bits = text_to_bits(texto)
keystream = (key_bits * (len(text_bits) // len(key_bits) + 1))[:len(text_bits)]

cipher_bits = xor_bits(text_bits, keystream)
encrypted = bits_to_text(cipher_bits)
print(f"Texto encriptado: {encrypted}")

decrypted = bits_to_text(xor_bits(cipher_bits, keystream))
print(f"Texto desencriptado: {decrypted}")

text = "INSTRUMENTS"

rail1 = ""
rail2 = ""
rail3 = ""

row = 0
direction = 1

for ch in text:

    if row == 0:
        rail1 += ch
    elif row == 1:
        rail2 += ch
    else:
        rail3 += ch

    if row == 2:
        direction = -1
    elif row == 0:
        direction = 1

    row += direction

cipher = rail1 + rail2 + rail3

print("Plaintext:", text)
print("Ciphertext:", cipher)

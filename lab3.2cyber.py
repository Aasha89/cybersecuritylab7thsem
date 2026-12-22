
cipher = "IRNNTUEISMS"

rails = 3
length = len(cipher)

pattern = []
row = 0
direction = 1

# Create zigzag pattern
for i in range(length):
    pattern.append(row)

    if row == 2:
        direction = -1
    elif row == 0:
        direction = 1

    row += direction

# Count characters in each rail
count = [pattern.count(i) for i in range(rails)]

# Divide ciphertext into rails
rail1 = cipher[:count[0]]
rail2 = cipher[count[0]:count[0]+count[1]]
rail3 = cipher[count[0]+count[1]:]

# Read characters in zigzag order
rails_text = [list(rail1), list(rail2), list(rail3)]

plain = ""

for r in pattern:
    plain += rails_text[r].pop(0)

print("Ciphertext:", cipher)
print("Plaintext:", plain)

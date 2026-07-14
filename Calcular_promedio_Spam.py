# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")
fh = open(fname)

total = 0.0
contador = 0

for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue

    pos = line.find(":")
    numero = float(line[pos+1:])
    total = total + numero
    contador = contador + 1

print("Average spam confidence:", total / contador)

def calculeaza_crc8(biti, polinom=0x07):
    crc = 0x00
    for bit in biti:
        val = 1 if bit == "1" else 0
        crc ^= val << 7
        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ polinom) & 0xFF
            else:
                crc = (crc << 1) & 0xFF
    return crc


lungime = input("Cati biti are sirul? ")
biti = input("Scrie sirul (doar 0 si 1): ").strip()

crc = calculeaza_crc8(biti)

print("Ai scris:", biti)
print("CRC-8 (hex):", f"0x{crc:02X}")
print("CRC-8 (binar):", f"{crc:08b}")
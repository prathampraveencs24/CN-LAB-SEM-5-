def crc(data, generator):
    data = list(data)

    for i in range(len(data) - len(generator) + 1):
        if data[i] == '1':
            for j in range(len(generator)):
                data[i+j] = str(int(data[i+j]) ^ int(generator[j]))

    return ''.join(data[-(len(generator)-1):])


generator = input("Enter generator polynomial: ")
message = input("Enter message: ")

# Append zeros
temp = message + '0' * (len(generator) - 1)
print("Message appended with zeros:", temp)

# Calculate checksum
checksum = crc(temp, generator)
print("Checksum:", checksum)

# Transmit message
transmitted = message + checksum
print("Transmitted message:", transmitted)

# Receiver side
received = input("Enter received message: ")
remainder = crc(received, generator)

print("Remainder:", remainder)

if int(remainder) == 0:
    print("Received message is error-free")
else:
    print("Received message contains error")
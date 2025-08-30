import base64

import base64

def fileToNumber(filePath, numericFilePath):
    # Read the file in binary mode
    with open(filePath, 'rb') as file:
        binaryData = file.read()
    
    # Convert binary data to a base64 string
    base64String = base64.b64encode(binaryData).decode('utf-8')
    
    # Convert base64 string to a numeric representation
    numericRepresentation = ''.join(str(ord(char)).zfill(3) for char in base64String)
    
    # Save the numeric representation to a text file
    with open(numericFilePath, 'w') as numericFile:
        numericFile.write(numericRepresentation)


def numberToFile(numericFilePath, outputFilePath):
    # Read the numeric representation from the text file
    with open(numericFilePath, 'r') as numericFile:
        numericRepresentation = numericFile.read()
    
    # Convert numeric representation back to base64 string
    base64String = ''.join(chr(int(numericRepresentation[i:i+3])) for i in range(0, len(numericRepresentation), 3))
    
    # Decode base64 string back to binary data
    binaryData = base64.b64decode(base64String)
    
    # Write the binary data to a file
    with open(outputFilePath, 'wb') as file:
        file.write(binaryData)

# Example usage
# Convert file to numeric representation and save it
fileToNumber('example.jpg', 'numeric_representation.txt')

# Convert numeric representation back to file
numberToFile('numeric_representation copy.txt', 'output.png')
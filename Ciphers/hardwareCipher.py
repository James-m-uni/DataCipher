#uses the hardware of the computer to create a key
import os


class hardwareCipher:
    def __init__(self):
        self.name = "Hardware Cipher"
        self.numOfCPUs = os.cpu_count()
        self.requiresCustomKey = False

    def getName(self):
        return self.name

    def getRequiresCustomKey(self):
        return self.requiresCustomKey

    def encrypt(self, text):
        index = 1
        encryptedText = ""

        for char in text:
            encryptedText += chr((ord(char) + self.numOfCPUs) + index)
            index += 1

        return encryptedText

    def decrypt(self, encryptedText):
        index = 1
        decryptedText = ""
        for char in encryptedText:
            decryptedText += chr((ord(char) - self.numOfCPUs) - index)
            index += 1

        return decryptedText



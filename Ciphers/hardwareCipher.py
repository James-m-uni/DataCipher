#uses the hardware of the computer to create a key
import os
from unittest import enterModuleContext


class hardwareCipher:
    def __init__(self):
        self.name = "Hardware Cipher"
        self.numOfCPUs = os.cpu_count()
        self.requiresCustomKey = False

    def getRequiresCustomKey(self):
        return self.requiresCustomKey

    def getName(self):
        return self.name

    def encrypt(self, text):
        index = 1
        encryptedText = ""

        for char in text:
            encryptedText += str((ord(char) + self.numOfCPUs) // index)
            index += 1

        return encryptedText

    def decrypt(self, encryptedText):
        decryptedText = ""
        for char in encryptedText:




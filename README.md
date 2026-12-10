# Welcome to DataCipher

## What does this program allow you to do?
This program allows for the encryption/decryption of data using some unique ciphers, with the pros and cons of each cipher explained in detail.
When interacting with the GUI, you have the option to choose different ciphers. You can then enter your desired text and convert the input.

## What different ciphers are available?

### Time cipher
This cipher uses the current date (Year, month ,day) and creates a unique day key through the operation year * month * day. Each
character in the message to be encoded is converted into the numeric ascii code. The encoded character is then created through 
the operation (daykey - ascii code).

The first number of the cipher indicates how long the first encoded letter(phrase) is. For example

6######

The number after the first phrase is the length of the next phrase

6######6######...

Decryption looks at the markers indicating the length of each phrase to extract them

#### What are the advantages of this cipher?
- Because the current date is used as the key, the message can only be decoded on the same day it was encoded or if the date when the message was encoded is known.

#### What are the disadvantages of this cipher?
- Since this cipher uses a repeating character to indicate the size of each phrase, once the unique character is identified it is easy to separate each encoded letter.
- There will be repeating phrases as the encryption process does not change for each letter.


### Letter cipher
This cipher takes the user message along with a user-chosen one character "key" to encrypt the message. The way the message is encrypted is 
the key character is turned into the ascii numerical equivalent and is multiplied with each of the letters in the message to be encrypted.

#### What are the advantages of this cipher?
- This cipher doesn't depend on one specific key so even if the cipher is cracked the key will still need to be found before the message can be decoded.

#### What are the disadvantages of this cipher?
- Since the cipher key is chosen by the user, over time the user(s) may choose the same key for each message which if found will compromise every intercepted encoded message.
- Suffers from the same issue as the time cipher where the encryption process remains the same throughout the message so repeating characters can be picked out as corresponding to the same letter.

### Hardware cipher
This cipher encrypts the text depending on the nuber of cores the host computer has. It also uses an incrementing counter which is added into the encryption calculation with further obfuscates the message.

#### What are the advantages of this cipher?
- Since this cipher uses an incrementing counter, it makes it harder to look for repeating letters which can help with decryption.
- Since this cipher also depends on the hardware of the host machine, it makes it harder to decrypt on a computer that does not match the number of cores as the computer used for the encryption

#### What are the disadvantages of this cipher?
- Decryption on a computer matching the specifications of the computer used to encrypt the message is easier
- Since the operations done to create the encrypted message are not particularly complex, it is not the most complex cipher to crack
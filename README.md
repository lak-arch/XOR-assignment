
Mission 04: Single-Byte XOR Cryptanalysis and Decryption Tool
## *Project Overview* ##

This project focuses on analyzing and decrypting ciphertext encrypted using single-byte XOR encryption.

The objective is to recover the original plaintext from an intercepted hexadecimal ciphertext when the encryption key is unknown. The project also involves developing a reusable Python-based XOR decryption tool that accepts user-provided encryption keys and ciphertexts.

The challenge demonstrates fundamental cryptographic concepts, XOR operations, brute-force key discovery, and practical Python programming.

## *Objectives* ##

-Analyze an intercepted hexadecimal ciphertext.
-Identify the missing single-byte XOR encryption key.
-Recover the original plaintext and challenge flag.
-Understand the working principle of XOR encryption and decryption.
-Develop a reusable Python XOR decryption program.
-Test the program using multiple keys and ciphertexts.

## *Tools and Technologies* ##

Tool	Purpose
Python 3	Implementing the XOR decryption tool
CyberChef	Performing XOR brute-force analysis

## *Understanding Single-Byte XOR Encryption* ##

XOR (Exclusive OR) is a bitwise logical operation that compares two binary values.

The XOR operation follows these rules:

InputA	InputB	Output
0	        0        0
0       	1      	 1
1	        0	     1
1	        1	     0

XOR encryption uses the same key to encrypt and decrypt data.

Encryption:

Ciphertext = Plaintext XOR Key

Decryption:

Plaintext = Ciphertext XOR Key

## *Challenge Analysis and Key Recovery* ##
Provided Ciphertext

The intercepted message was supplied in hexadecimal format:

**4b595e5f6f695152455875444f4f4e59754b75414f5357**


The encryption key was unknown.

Method 1: CyberChef XOR Brute Force

CyberChef was used to identify the missing encryption key.

Procedure:

1.Open CyberChef.
2.Enter the intercepted ciphertext into the Input panel.
3.Apply the From Hex operation.
4.Apply the XOR Brute Force operation.
5.Analyze the generated candidate plaintexts.
6.Identify the readable plaintext and corresponding key.

Recovered Results

-Encryption algorithm: Single-byte XOR
-Recovered key: 42 (decimal)
-Recovered key: 0x2A (hexadecimal)
-Original plaintext: astuEC{xor_needs_a_key}

Recovered Flag
text
**astuEC{xor_needs_a_key}**

## *Python XOR Decryption Tool* ##

In addition to recovering the challenge flag, a reusable Python program was developed.

The program accepts:

-A single-byte XOR key from the user.
-An encrypted ciphertext in hexadecimal format.

It converts the hexadecimal input into bytes, performs XOR decryption, and displays the recovered plaintext.

Source Code

The implementation is available in:

XOR.py

How to Run the Program

Prerequisites

-Python 3 installed on your system.
-A terminal or command-line interface.

Step 1: Clone the repository

bash
**git clone https://github.com/lak-arch/XOR-assignment.git**

Step 2: Navigate to the project directory

bash
**cd XOR-Mission**


Step 3: Execute the Python program

bash
**python3 XOR.py**


Step 4: Provide the encryption key and ciphertext

Example:

**Enter XOR key: 42**
**Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357**


Expected Output

**Decrypted message: astuEC{xor_needs_a_key}**

#Testing and Validation

The program was tested using multiple keys and ciphertexts to verify that it works with different inputs.

Test Case 1

Input:
**Enter XOR key: 42**
**Enter ciphertext (HEX): 624f464645**

Expected output:
**Decrypted message: Hello**

Test Case 2

Input:
**Enter XOR key: 7**
**Enter ciphertext (HEX): 445341**

Expected output:

**Decrypted message: CTF**

Test Case 3: Original Challenge

Input:
**Enter XOR key: 42**
**Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357**

Expected output:

**Decrypted message: astuEC{xor_needs_a_key}**

All three test cases demonstrate the program's ability to decrypt different ciphertexts using different single-byte XOR keys.

#Project Structure

XOR-Mission-04/
│
├── brute_force.py
│   └── Script for discovering the XOR key.
│
├── xor_decrypt.py
│   └── Interactive XOR decryption tool.
│
├── README.md
│   └── Project documentation.
│
└── screenshots/
    └── Evidence of analysis, implementation,
        testing, and successful execution.

## *Conclusion* ##

This project successfully demonstrates the analysis and decryption of a message protected using single-byte XOR encryption.

By applying brute-force analysis in CyberChef, the missing encryption key was recovered, allowing the original plaintext and challenge flag to be identified.

A reusable Python decryption tool was also developed and tested with multiple keys and ciphertexts.

The assignment provided practical experience in basic cryptanalysis, Python programming, and version control.

## *Repository Information* ##

Project: Mission 04 - Single-Byte XOR Cryptanalysis

Author: Kalkidan Zemene

GitHub Repository: 
https://github.com/lak-arch/XOR-assignment.git

Recovered Flag: **astuEC{xor_needs_a_key}**

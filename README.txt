OPERATION BLACKOUT
CYSCOM Beginner Cybersecurity CTF
=================================

ABOUT
-----
Operation Blackout is a beginner-level cybersecurity Capture the Flag
challenge consisting of two connected missions:

1. Crypto
2. IDOR (Insecure Direct Object Reference)

The challenges are designed for freshers and introduce basic concepts
through a short story-based investigation.


REQUIREMENTS
------------
Python 3
Flask


RUNNING THE CTF
---------------

1. Extract the ZIP file.

2. Open a terminal inside the extracted "cyber-ctf" folder.

3. Install Flask:

   pip install -r requirements.txt

4. Start the server:

   python app.py

5. Open a browser and visit:

   http://127.0.0.1:5000


IMPORTANT
---------
The CTF runs locally on the computer.

Keep the terminal running while the CTF is being used.

To stop the server, press:

   Ctrl + C


CHALLENGE STRUCTURE
-------------------

MISSION 01 — CRYPTO

Challenge 1:
Base64 decoding

Challenge 2:
Caesar cipher

Challenge 3:
XOR

Completing the Crypto mission reveals credentials for Mission 02.


MISSION 02 — IDOR

Participants authenticate using the recovered credentials.

They are given access to their own employee profile and must investigate
how the profile is accessed.

The challenge demonstrates an IDOR vulnerability by allowing access to
another employee's profile through a modified object ID.


PROJECT STRUCTURE
-----------------

cyber-ctf/
|
|-- app.py
|-- requirements.txt
|-- README.txt
|
|-- templates/
|   |-- index.html
|   |-- crypto.html
|   |-- crypto_challenge2.html
|   |-- crypto_challenge3.html
|   |-- idor.html
|   `-- idor_profile.html
|
`-- static/
    |-- style.css
    `-- script.js
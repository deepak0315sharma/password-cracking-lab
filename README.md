# Password Cracking Lab (Kali Linux)

Hands-on cybersecurity lab demonstrating cryptographic password hashing (`MD5`, `SHA1`), dictionary (wordlist) vs. brute-force attacks using **John the Ripper**, and defensive countermeasures using random cryptographic salts and **PBKDF2-HMAC-SHA256** in Python.

## Lab Environment & Tools
- **OS:** Kali Linux (Oracle VirtualBox VM)
- **Tools:** `John the Ripper`, `md5sum`, `sha1sum`, `Python 3` (`hashlib`, `os`)

## Repository Files
- `md5_hashes.txt` — Sample raw MD5 hashes for weak, moderate, and high-entropy passwords
- `sha1_hashes.txt` — Sample raw SHA1 hashes for the same test passwords
- `words.txt` — Custom wordlist used for dictionary attack testing
- `hash_demo.py` — Python script demonstrating unsalted MD5 vs. salted SHA-256 and PBKDF2-HMAC-SHA256

## Lab Workflow & Key Findings
1. **Hash Generation:** Generated raw `MD5` and `SHA1` digests for three complexity tiers (`password123`, `Jaipur@2026`, `K9#mP2$vL8!qR`).
2. **Wordlist Attack (`Raw-MD5` & `Raw-SHA1`):** `John the Ripper` cracked predictable passwords immediately (`2 password hashes cracked, 1 left`), while the high-entropy password remained uncracked.
3. **Brute-Force Comparison (`--incremental`):** A short timed incremental run yielded `0 password hashes cracked, 3 left`, showing the high computational cost of blind brute-force attacks.
4. **Defensive Mitigation (`hash_demo.py`):** Demonstrated how random salting prevents rainbow-table lookups and `PBKDF2-HMAC-SHA256` (50,000 iterations) slows down offline guessing.

## Disclaimer
This project was created strictly for educational and authorized lab practice purposes.

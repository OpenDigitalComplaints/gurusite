"""Encrypt the family directory for the passcode-protected Directory page.

1. In Google Sheets: File > Download > Comma-separated values (.csv).
   Columns: Name, Nick Name, Address, Mobile Phone, Land Phone.
   A blank row starts a new family group.
2. Run:  python3 encrypt_directory.py directory.csv "the passcode"
3. Upload the new docs/directory.enc.txt to GitHub (replace the old one).

Never upload the CSV or a PDF of the directory: the repository is public.
Needs:  pip install cryptography
"""
import base64, csv, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

csv_path, passcode = sys.argv[1], sys.argv[2]
groups, current = [], []
with open(csv_path, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.reader(f))
for row in rows[1:]:
    row = [c.strip() for c in row] + [""] * 5
    if not any(row[:5]):
        if current:
            groups.append(current)
            current = []
        continue
    current.append(row[:5])
if current:
    groups.append(current)

data = json.dumps({"groups": groups}, ensure_ascii=False).encode("utf-8")
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(hashes.SHA256(), 32, salt, 600000).derive(passcode.encode("utf-8"))
blob = salt + iv + AESGCM(key).encrypt(iv, data, None)
os.makedirs("docs", exist_ok=True)
with open("docs/directory.enc.txt", "w") as out:
    out.write(base64.b64encode(blob).decode("ascii") + "\n")
print(f"Wrote docs/directory.enc.txt ({sum(len(g) for g in groups)} people, {len(groups)} groups)")

import hashlib

seen = {}

for i in range(1000):
    text = f"Marketplace product description {i}"

    fingerprint = hashlib.md5(text.encode()).hexdigest()[:2]

    if fingerprint in seen:
        print("Fingerprint:", fingerprint)
        print("Description 1:", seen[fingerprint])
        print("Description 2:", text)
        print("Same fingerprint:", True)
        print("Same description:", seen[fingerprint] == text)
        break

    seen[fingerprint] = text
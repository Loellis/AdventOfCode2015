import hashlib

input_key = 'iwrupvqb'

def check_hash(num: int) -> bool:
    to_hash = f"{input_key}{num}".encode()
    hash_result = hashlib.md5(to_hash).hexdigest()
    return hash_result.startswith('000000')

for i in range(1, 10000000):
    if check_hash(i):
        print(i)
        break

        
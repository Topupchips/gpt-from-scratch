"""Turn your own writing (input.txt) into the files nanoGPT trains on.
Character-level: every letter, space and emoji becomes a number."""
import os, sys, pickle, numpy as np
src = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
out = sys.argv[2] if len(sys.argv) > 2 else 'nanoGPT/data/me'
os.makedirs(out, exist_ok=True)
data = open(src, encoding='utf-8', errors='ignore').read()
print(f"your text: {len(data):,} characters")
if len(data) < 20_000:
    print("tip: under 20,000 characters it will mostly memorise you. More text = more original output.")
chars = sorted(set(data)); stoi = {c: i for i, c in enumerate(chars)}
n = len(data); split = int(n * 0.9)
for name, part in (('train', data[:split]), ('val', data[split:])):
    np.array([stoi[c] for c in part], dtype=np.uint16).tofile(os.path.join(out, f'{name}.bin'))
pickle.dump({'vocab_size': len(chars), 'itos': dict(enumerate(chars)), 'stoi': stoi}, open(os.path.join(out, 'meta.pkl'), 'wb'))
print(f"vocab: {len(chars)} unique characters. saved to {out}")

import re

def split_into_chunks(text, limit=450):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    chunks, current = [], ""
    for s in sentences:
        if len(s) > limit:                      # one huge sentence: split by words
            if current:
                chunks.append(current); current = ""
            piece = ""
            for w in s.split():
                if len(piece) + len(w) + 1 > limit:
                    chunks.append(piece); piece = w
                else:
                    piece = f"{piece} {w}".strip()
            if piece:
                chunks.append(piece)
        elif len(current) + len(s) + 1 <= limit:
            current = f"{current} {s}".strip()
        else:
            chunks.append(current); current = s
    if current:
        chunks.append(current)
    return chunks
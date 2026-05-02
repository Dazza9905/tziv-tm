import os

def generate():
    morse_map = {}
    if not os.path.exists('morse-coding.txt'):
        print("Error: morse-coding.txt missing")
        return

    with open('morse-coding.txt', 'r') as f:
        for line in f:
            if '>' in line:
                m, c = line.strip().split('>')
                morse_map[c.strip()] = m.strip()

    blacklist = ["$", "&", "/", "\\", " ", "!", "#"] 
    
    found_chars = list(morse_map.keys())
    alphabet_list = ",".join(found_chars)

    table_part = "|".join([f"{m}>{c}" for c, m in morse_map.items()])
    test_chars = found_chars
    data_part = "/".join([morse_map[c] for c in test_chars])
    
    header = f"blank: ' '\n"
    header += f"start state: GO_INPUT\n"
    header += f"input: '{table_part}|&{data_part}/$'\n\n"

    word_decoded = "\n  WORD_DECODED:\n"
    write_blocks = ""
    
    for char in found_chars:
        word_decoded += f"    {char}: {{R: WRITE_{char}}}\n"
        
        write_blocks += f"""
  WRITE_{char}:
    ['.','-',':','=','>','<','|',$,'&','/','\\','%','_',{alphabet_list}]: R
    ' ': {{write: {char}, L: GO_START_FIX_CODIND_TABLE}}
"""

    if not os.path.exists('original-tm.yaml'):
        print("Error: original-tm.yaml missing")
        return

    with open('original-tm.yaml', 'r') as f:
        body = f.read()
    
    body = body.replace('ALPHABET', alphabet_list)

    with open('generated-tm.yaml', 'w') as f:
        f.write(header)
        f.write(body)
        f.write(word_decoded)
        f.write(write_blocks)
    
    print(f"Generated {len(found_chars)} character states.")

if __name__ == "__main__":
    generate()

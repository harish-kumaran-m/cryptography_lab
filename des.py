from flask import Flask, render_template, request 
 
app = Flask(__name__) 
 
# TABLES (S-DES)  
 
P10 = [3,5,2,7,4,10,1,9,8,6] 
P8  = [6,3,7,4,8,5,10,9] 
 
IP  = [2,6,3,1,4,8,5,7] 
IP_INV = [4,1,3,5,7,2,8,6] 
 
EP = [4,1,2,3,2,3,4,1] 
 
P4 = [2,4,3,1] 
 
S0 = [ 
    [1,0,3,2], 
    [3,2,1,0], 
    [0,2,1,3], 
    [3,1,3,2] 
] 
 
S1 = [ 
    [0,1,2,3], 
    [2,0,1,3], 
    [3,0,1,0], 
    [2,1,0,3] 
] 
 
# HELPERS  
 
def permute(bits, table): 
    return ''.join(bits[i-1] for i in table) 
 
def left_shift(bits, n): 
    return bits[n:] + bits[:n] 
 
def xor(a, b): 
    return ''.join('0' if a[i] == b[i] else '1' for i in range(len(a))) 
 
def sbox(bits, box): 
    row = int(bits[0] + bits[3], 2) 
    col = int(bits[1] + bits[2], 2) 
    val = box[row][col] 
    return format(val, '02b'), row, col 
 
# KEY GENERATION  
def generate_keys(key, rounds, steps): 
    steps.append("=== KEY GENERATION ===") 
    steps.append(f"Original Key: {key}") 
 
    p10 = permute(key, P10) 
    steps.append(f"After P10: {p10}") 
 
    L, R = p10[:5], p10[5:] 
    keys = [] 
 
    for i in range(rounds): 
        shift = 1 if i == 0 else 2 
        L = left_shift(L, shift) 
        R = left_shift(R, shift) 
 
        steps.append(f"Round {i+1} Left Shift L: {L}") 
        steps.append(f"Round {i+1} Left Shift R: {R}") 
 
        k = permute(L + R, P8) 
        steps.append(f"Round {i+1} Key (P8): {k}") 
        keys.append(k) 
 
    return keys 
 
# FEISTEL FUNCTION 
def feistel(L, R, key, steps, r): 
    steps.append(f"\n--- ROUND {r} ---") 
    steps.append(f"L{r-1} = {L}") 
    steps.append(f"R{r-1} = {R}") 
 
    # Expansion 
    ep = permute(R, EP) 
    steps.append(f"Expansion EP: {ep}") 
 
    # XOR with round key 
    x = xor(ep, key) 
    steps.append(f"XOR with Key: {x}") 
 
    # Split for S-boxes 
    left, right = x[:4], x[4:] 
 
    s0_out, r0, c0 = sbox(left, S0) 
    s1_out, r1, c1 = sbox(right, S1) 
 
    steps.append(f"S0 Input: {left} → row {r0}, col {c0}, out {s0_out}") 
    steps.append(f"S1 Input: {right} → row {r1}, col {c1}, out {s1_out}") 
 
    # Combine S-box outputs 
    combined = s0_out + s1_out 
    steps.append(f"Combined S-box Output: {combined}") 
 
    # XOR with previous L 
    new_R = xor(combined, L) 
    new_L = R 
 
    steps.append(f"L{r} = R{r-1} = {new_L}") 
    steps.append(f"R{r} = (S0||S1) ⊕ L{r-1} = {new_R}") 
 
    return new_L, new_R 
 
 
# DES DRIVER 
 
def des_encrypt(plaintext, key, rounds): 
    steps = [] 
 
    keys = generate_keys(key, rounds, steps) 
 
    steps.append("\n=== INITIAL PERMUTATION ===") 
    ip = permute(plaintext, IP) 
    steps.append(f"After IP: {ip}") 
 
    L, R = ip[:4], ip[4:] 
    steps.append(f"L0 = {L}") 
    steps.append(f"R0 = {R}") 
 
    for i in range(rounds): 
        L, R = feistel(L, R, keys[i], steps, i+1) 
 
    steps.append("\n=== FINAL STAGE ===") 
    pre_output = L + R 
    steps.append(f"Before IP⁻¹: {pre_output}") 
 
    cipher = permute(pre_output, IP_INV) 
    steps.append(f"Ciphertext: {cipher}") 
 
    return cipher, steps 
def des_encrypt_with_keys(plaintext, keys): 
    steps = [] 
 
    steps.append("\n=== INITIAL PERMUTATION ===") 
    ip = permute(plaintext, IP) 
    steps.append(f"After IP: {ip}") 
 
    L, R = ip[:4], ip[4:] 
    steps.append(f"L0 = {L}") 
    steps.append(f"R0 = {R}") 
 
    for i in range(len(keys)): 
        L, R = feistel(L, R, keys[i], steps, i+1) 
 
    steps.append("\n=== FINAL STAGE ===") 
    pre_output = L + R 
    steps.append(f"Before IP⁻¹: {pre_output}") 
 
    cipher = permute(pre_output, IP_INV) 
    steps.append(f"Output: {cipher}") 
 
    return cipher, steps 
 
# FLASK ROUTE 
 
@app.route("/", methods=["GET", "POST"]) 
def index(): 
    result = None 
    steps = [] 
 
    if request.method == "POST": 
        mode = request.form["mode"] 
        plaintext = request.form["plaintext"] 
        key = request.form["key"] 
        rounds = int(request.form["rounds"]) 
 
        # Generate keys 
        steps_key = [] 
        keys = generate_keys(key, rounds, steps_key) 
 
        # Reverse keys for decryption 
        if mode == "dec": 
            steps_key.append("\n=== DECRYPTION MODE: Reversing Keys ===") 
            keys = keys[::-1] 
 
        # Run DES 
        steps = steps_key 
        result, des_steps = des_encrypt_with_keys(plaintext, keys) 
        steps.extend(des_steps) 
 
    return render_template("index.html", result=result, steps=steps) 
 
if __name__ == "__main__": 
    app.run(debug=True) 
from flask import Flask, render_template, request 
 
app = Flask(__name__) 
 
# ---------- GCD ---------- 
def euclidean_gcd_with_steps(a, b): 
    steps = [] 
    while b != 0: 
        r = a % b 
        steps.append(f"{a} = ({a//b} × {b}) + {r}") 
        a, b = b, r 
    return a, steps 
 
# ---------- PRIMITIVE ROOT ---------- 
def get_primitive_root_steps(g, p): 
    steps = [] 
    seen = set() 
    is_root = True 
 
    for i in range(1, p): 
        res = pow(g, i, p) 
        steps.append(f"{g}^{i} mod {p} = {res}") 
        if res in seen: 
            is_root = False 
        seen.add(res) 
 
    is_root = is_root and len(seen) == p - 1 
    return is_root, steps 
 
@app.route("/", methods=["GET", "POST"]) 
def index(): 
    gcd_data = None 
    primitive_data = None 
 
    if request.method == "POST": 
        action = request.form.get("action") 
 
        if action == "gcd": 
            a = int(request.form.get("a")) 
            b = int(request.form.get("b")) 
            result, steps = euclidean_gcd_with_steps(a, b) 
            gcd_data = { 
                "a": a, 
                "b": b, 
                "result": result, 
                "steps": steps 
            } 
 
        elif action == "primitive": 
            g = int(request.form.get("g")) 
            p = int(request.form.get("p")) 
            is_root, steps = get_primitive_root_steps(g, p) 
            primitive_data = { 
                "g": g, 
                "p": p, 
                "is_root": is_root, 
                "steps": steps 
            } 
 
    return render_template( 
        "index.html", 
        gcd_data=gcd_data, 
        primitive_data=primitive_data 
    ) 
 
if __name__ == "__main__": 
    app.run(debug=True)
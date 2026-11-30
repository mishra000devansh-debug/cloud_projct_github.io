from flask import Flask, render_template_string, request, jsonify
import platform, sys, os, shutil, subprocess
from datetime import datetime

app = Flask(__name__)

HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cloud SDK Installation & Configuration Assistant</title>
<style>
:root{--bg:#090d1b;--panel:#111a2d;--panel2:#17223a;--line:#263653;--text:#edf2ff;--muted:#9aa9c4;--purple:#8065ff;--cyan:#27c4df;--green:#35d39a;--orange:#ffb454}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at 85% 0%,#24204c 0,transparent 32%),var(--bg);color:var(--text);font:15px/1.5 Inter,Segoe UI,Arial,sans-serif}
header{padding:22px 5%;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;align-items:center;gap:16px}
.brand{display:flex;gap:12px;align-items:center}.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,var(--purple),#b34df2);display:grid;place-items:center;font-weight:900}
.brand small,.muted{color:var(--muted)}.pill{border:1px solid #5546a8;background:#211c4b;color:#c8bdff;border-radius:99px;padding:7px 12px;font-size:12px}
main{max-width:1240px;margin:34px auto;padding:0 22px}.hero{padding:28px 0 24px}.eyebrow{color:#a99bff;font-weight:700;letter-spacing:1.5px;font-size:12px}.hero h1{font-size:clamp(28px,4vw,44px);line-height:1.12;max-width:780px;margin:12px 0}.hero p{color:var(--muted);max-width:760px}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:24px 0}.stat,.card{background:linear-gradient(145deg,#141e33,#10182a);border:1px solid var(--line);border-radius:16px;padding:18px}.stat strong{display:block;font-size:23px}.stat span{color:var(--muted);font-size:13px}
.layout{display:grid;grid-template-columns:260px 1fr;gap:18px}.nav,.content{background:#0e1728;border:1px solid var(--line);border-radius:18px;padding:16px}.nav h3{font-size:13px;color:var(--muted);margin:5px 8px 12px}.nav button{display:block;width:100%;text-align:left;background:transparent;border:0;color:#c1cde2;padding:12px;border-radius:10px;cursor:pointer;margin:3px 0}.nav button.active,.nav button:hover{background:#25204c;color:white}.nav button span{color:#9d8cff;margin-right:9px}
.section{display:none}.section.active{display:block}.section h2{margin:3px 0 5px}.section>p{color:var(--muted);margin-top:0}.grid2{display:grid;grid-template-columns:1fr 1fr;gap:14px}.card h3{margin:0 0 8px;font-size:16px}.card p{color:var(--muted);margin:0 0 12px;font-size:14px}
button.action{background:linear-gradient(100deg,#6657ed,#974ee9);border:0;color:white;padding:10px 15px;border-radius:10px;cursor:pointer;font-weight:650}button.secondary{background:#1b2942;border:1px solid var(--line);color:#dce6ff;padding:9px 13px;border-radius:9px;cursor:pointer}
input,select{background:#0a1221;border:1px solid #344563;color:white;padding:11px;border-radius:9px;width:100%;margin:5px 0 12px}label{font-size:13px;color:#c6d1e5}
pre,.output{white-space:pre-wrap;overflow-wrap:anywhere;background:#080e1b;border:1px solid #263653;border-radius:12px;padding:14px;color:#aee7d2;font:13px/1.6 Consolas,monospace;margin-top:14px;min-height:45px}
.notice{border-left:3px solid var(--orange);background:#292113;color:#f6d8a8;padding:12px 14px;border-radius:8px;font-size:13px;margin:14px 0}
.good{color:var(--green)}.tag{font-size:11px;border-radius:20px;padding:4px 8px;background:#12382f;color:#7ce8c0}
.component{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--line);padding:12px 0;gap:12px}.component:last-child{border:0}
footer{color:var(--muted);font-size:12px;text-align:center;padding:25px}
@media(max-width:800px){.layout{grid-template-columns:1fr}.nav{display:grid;grid-template-columns:1fr 1fr}.nav h3{grid-column:1/-1}.stats,.grid2{grid-template-columns:1fr}header{align-items:flex-start;flex-direction:column}}
</style>
</head>
<body>
<header><div class="brand"><div class="logo">G</div><div><b>Cloud SDK Assistant</b><br><small>VGU · Developer Environment Setup</small></div></div><div class="pill">● INTERACTIVE PROTOTYPE · DEMO MODE</div></header>
<main>
<div class="hero"><div class="eyebrow">CLOUD AUTOMATION TOOL</div><h1>Cloud SDK Installation &amp; Configuration Assistant</h1><p>A guided workspace for environment preflight, SDK setup guidance, authentication, project configuration, CLI extensions and post-install diagnostics.</p></div>
<div class="stats"><div class="stat"><strong>7 stages</strong><span>End-to-end setup pipeline</span></div><div class="stat"><strong>3 platforms</strong><span>Windows · Linux · macOS</span></div><div class="stat"><strong>One workspace</strong><span>Guided configuration &amp; checks</span></div></div>
<div class="layout">
<aside class="nav"><h3>WORKFLOW MODULES</h3>
<button class="active" data-tab="overview"><span>◈</span> Overview</button>
<button data-tab="audit"><span>01</span> Smart OS Audit</button>
<button data-tab="sdk"><span>02</span> SDK Provisioning</button>
<button data-tab="auth"><span>03</span> OAuth &amp; Authentication</button>
<button data-tab="project"><span>04</span> Project Switcher</button>
<button data-tab="plugins"><span>05</span> Plugin Manager</button>
<button data-tab="diagnostics"><span>06</span> Diagnostics &amp; Repair</button>
</aside>
<div class="content">
<section id="overview" class="section active"><h2>Setup control center</h2><p>Follow the stages in order. Each module provides a guided action and a visible result.</p>
<div class="grid2">
<div class="card"><h3>Environment pre-flight</h3><p>Inspect OS, architecture, Python runtime and PATH visibility before setup.</p><button class="action" onclick="go('audit')">Run OS audit →</button></div>
<div class="card"><h3>SDK binary &amp; runtime</h3><p>View platform-specific installation guidance and integrity-check reminders.</p><button class="action" onclick="go('sdk')">View setup options →</button></div>
<div class="card"><h3>Identity &amp; project context</h3><p>Generate the CLI commands for sign-in, project selection and compute zone.</p><button class="action" onclick="go('auth')">Configure identity →</button></div>
<div class="card"><h3>Extensions &amp; verification</h3><p>Select CLI tools and inspect whether gcloud is discoverable on this machine.</p><button class="action" onclick="go('plugins')">Manage extensions →</button></div>
</div><div class="notice">Safety note: this browser prototype does not install software, change PATH, access credentials, or execute Google Cloud commands. It generates commands and performs read-only checks in the Python server environment.</div></section>

<section id="audit" class="section"><h2>Smart OS Audit</h2><p>Pre-flight inspection of the Python server environment hosting this prototype.</p><div class="card"><div id="auditResult" class="output">No audit run yet.</div><button class="action" onclick="audit()">Run environment audit</button></div></section>

<section id="sdk" class="section"><h2>SDK Binary &amp; Runtime Provisioning</h2><p>Choose the target operating system to see the relevant official installation approach.</p><div class="card"><label>Target operating system</label><select id="osChoice"><option>Windows</option><option>Linux</option><option>macOS</option></select><button class="action" onclick="sdkGuide()">Generate installation guidance</button><div id="sdkResult" class="output">Choose a platform and generate guidance.</div><div class="notice">Production implementation should retrieve releases from official Google sources and verify the published SHA-256 checksum before execution. This demo does not download or run installers.</div></div></section>

<section id="auth" class="section"><h2>OAuth &amp; Authentication</h2><p>Guided authentication command generation. Sign in directly in your own trusted terminal.</p><div class="card"><h3>Developer workstation login</h3><p>Browser-based user authentication for the Google Cloud CLI.</p><pre>gcloud auth login</pre><button class="secondary" onclick="copyText('gcloud auth login')">Copy command</button><div class="notice">Never enter passwords, OAuth tokens or service-account private keys into this demo website. Authentication takes place through the official CLI flow.</div><h3>Headless environment</h3><p>For server environments, use your organization's approved service-account or workload identity process. Do not upload secret key files to this prototype.</p></div></section>

<section id="project" class="section"><h2>Project &amp; Zone Switcher</h2><p>Enter the project ID and default compute zone to generate configuration commands.</p><div class="card"><label>Google Cloud Project ID</label><input id="projectId" placeholder="example-project-id"><label>Compute zone</label><input id="zone" value="asia-south1-a"><button class="action" onclick="projectCommands()">Generate configuration commands</button><div id="projectResult" class="output">Commands will appear here.</div></div></section>

<section id="plugins" class="section"><h2>Plugin Manager</h2><p>Select the command-line tools required for your cloud workflow.</p><div class="card">
<div class="component"><div><b>kubectl</b><br><small class="muted">GKE Kubernetes orchestration</small></div><label><input type="checkbox" class="plugin" value="kubectl" checked style="width:auto"> Select</label></div>
<div class="component"><div><b>gsutil</b><br><small class="muted">Cloud Storage bucket management</small></div><label><input type="checkbox" class="plugin" value="gsutil" checked style="width:auto"> Select</label></div>
<div class="component"><div><b>bq</b><br><small class="muted">BigQuery analytics CLI</small></div><label><input type="checkbox" class="plugin" value="bq"> Select</label></div>
<div class="component"><div><b>gke-gcloud-auth-plugin</b><br><small class="muted">GKE cluster authentication provider</small></div><label><input type="checkbox" class="plugin" value="gke-gcloud-auth-plugin"> Select</label></div>
<br><button class="action" onclick="pluginCommands()">Generate selected setup commands</button><div id="pluginResult" class="output">Select components to generate guidance.</div><small class="muted">Availability and installation methods can vary by Google Cloud CLI version.</small></div></section>

<section id="diagnostics" class="section"><h2>Post-Install Diagnostic Verification</h2><p>Read-only checks for the local Python process and whether the gcloud executable is discoverable.</p><div class="card"><button class="action" onclick="diagnostics()">Run diagnostics</button><div id="diagResult" class="output">Diagnostics have not been run.</div><div class="notice">The browser-hosted app can inspect only the machine running the Flask server, not a visitor's computer. Run <code>gcloud info</code> in your own terminal for full CLI diagnostics.</div></div></section>
</div></div>
</main><footer>Cloud SDK Installation &amp; Configuration Assistant · Academic prototype · Vivekananda Global University</footer>
<script>
const tabs=document.querySelectorAll('.nav button');
function go(id){tabs.forEach(b=>b.classList.toggle('active',b.dataset.tab===id));document.querySelectorAll('.section').forEach(s=>s.classList.toggle('active',s.id===id));}
tabs.forEach(b=>b.addEventListener('click',()=>go(b.dataset.tab)));
async function post(url,data={}){let r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});return await r.json();}
async function audit(){let d=await post('/api/audit');document.getElementById('auditResult').textContent=d.text;}
async function sdkGuide(){let d=await post('/api/sdk',{os:document.getElementById('osChoice').value});document.getElementById('sdkResult').textContent=d.text;}
function projectCommands(){let p=document.getElementById('projectId').value.trim(),z=document.getElementById('zone').value.trim();if(!p||!z){alert('Enter both a project ID and compute zone.');return;}document.getElementById('projectResult').textContent=`gcloud config set project ${p}\ngcloud config set compute/zone ${z}\n\nVerify:\ngcloud config list`;}
function pluginCommands(){let selected=[...document.querySelectorAll('.plugin:checked')].map(x=>x.value);post('/api/plugins',{selected}).then(d=>document.getElementById('pluginResult').textContent=d.text);}
async function diagnostics(){let d=await post('/api/diagnostics');document.getElementById('diagResult').textContent=d.text;}
function copyText(t){navigator.clipboard.writeText(t).then(()=>alert('Command copied.')).catch(()=>alert(t));}
</script></body></html>
"""

@app.get("/")
def home():
    return render_template_string(HTML)

@app.post("/api/audit")
def audit():
    path_entries = os.environ.get("PATH", "").split(os.pathsep)
    gcloud = shutil.which("gcloud")
    text = (
        f"Audit time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\\n"
        f"Operating system: {platform.system()} {platform.release()}\\n"
        f"Architecture: {platform.machine()}\\n"
        f"Python runtime: {platform.python_version()}\\n"
        f"PATH entries detected: {len([p for p in path_entries if p])}\\n"
        f"gcloud executable: {gcloud or 'Not found in server PATH'}\\n\\n"
        "Result: Read-only server-side preflight completed. Review any missing CLI/runtime requirements."
    )
    return jsonify(text=text)

@app.post("/api/sdk")
def sdk():
    target = request.json.get("os", "Windows")
    guides = {
        "Windows": "1. Open the official Google Cloud CLI installation documentation.\\n2. Download the Windows installer from the official source.\\n3. Review installer options and complete setup.\\n4. Open a new PowerShell terminal and run: gcloud version\\n5. Confirm the gcloud command is available on PATH.",
        "Linux": "1. Follow the official Google Cloud CLI instructions for your Linux distribution.\\n2. Configure the official package repository or use the documented archive method.\\n3. Install the package using the distribution's package manager.\\n4. Open a new shell and run: gcloud version\\n5. Confirm PATH and required runtime dependencies.",
        "macOS": "1. Follow the official Google Cloud CLI instructions for macOS.\\n2. Choose the documented installer/archive method for your hardware.\\n3. Complete installation and initialize the shell profile as documented.\\n4. Open a new terminal and run: gcloud version\\n5. Confirm PATH and runtime compatibility."
    }
    return jsonify(text=f"Target platform: {target}\\n\\n" + guides.get(target, guides["Windows"]) +
                   "\\n\\nIntegrity reminder: verify the official release checksum/signature before execution.")

@app.post("/api/plugins")
def plugins():
    selected = request.json.get("selected", [])
    commands = {
        "kubectl": "gcloud components install kubectl",
        "gsutil": "# Verify gsutil availability with: gsutil version",
        "bq": "# Verify BigQuery CLI availability with: bq version",
        "gke-gcloud-auth-plugin": "gcloud components install gke-gcloud-auth-plugin"
    }
    lines = [commands[x] for x in selected if x in commands]
    return jsonify(text="Selected components:\\n" + ("\\n".join(lines) if lines else "No components selected.") +
                   "\\n\\nReview current official documentation before running commands.")

@app.post("/api/diagnostics")
def diagnostics():
    gcloud = shutil.which("gcloud")
    py_ok = sys.version_info >= (3, 8)
    lines = [
        f"Python: {platform.python_version()} — {'PASS' if py_ok else 'REVIEW'}",
        f"Operating system: {platform.system()} {platform.release()}",
        f"Architecture: {platform.machine()}",
        f"gcloud on server PATH: {gcloud or 'NOT FOUND'}",
        "Network reachability: Not tested by this demo.",
        "",
        "Next manual checks in your terminal:",
        "gcloud version",
        "gcloud info",
        "gcloud auth list",
        "gcloud config list"
    ]
    return jsonify(text="\\n".join(lines))

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

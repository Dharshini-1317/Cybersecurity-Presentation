import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(
    page_title="Cybersecurity | Dharshini L.K.",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------- CONTENT ---------------------------------
SLIDES = [
    {
        "section": "WELCOME",
        "title": "CYBERSECURITY",
        "subtitle": "Understanding Threats. Strengthening Digital Defence.",
        "tag": "A practical introduction to protecting the digital world",
        "points": [
            "Presented to: CYBER SPACE SECURITY PRIVATE LIMITED",
            "Presented by: Dharshini L.K.",
            "B.Sc. Computer Science with Artificial Intelligence",
            "31 December 2026",
        ],
        "example": "Every connected device, account and organisation has something valuable to protect.",
        "notes": "Good morning. Thank you for giving me this opportunity. I am Dharshini L.K., pursuing B.Sc. Computer Science with Artificial Intelligence. Today I am going to present an introduction to cybersecurity, the common threats we face, and the methods organisations use to protect their systems and information.",
        "visual": "shield",
    },
    {
        "section": "THE BIG PICTURE",
        "title": "Why Cybersecurity Matters",
        "subtitle": "Our daily lives and businesses depend on digital systems.",
        "points": [
            "Personal data is stored and shared online.",
            "Businesses rely on networks, applications and cloud platforms.",
            "A security incident can interrupt services and damage trust.",
            "Cybersecurity reduces risk through people, processes and technology.",
        ],
        "example": "A compromised email account can expose private conversations and become a starting point for attacks on an organisation.",
        "notes": "Cybersecurity matters because we use digital services for banking, communication, education and business. If an account or system is compromised, the impact may include data exposure, financial loss and service disruption. Security is therefore not only a technical issue; it is also about protecting people and business operations.",
        "visual": "network",
    },
    {
        "section": "FOUNDATIONS",
        "title": "What Is Computer Networking?",
        "subtitle": "A network connects devices so they can communicate and share resources.",
        "points": [
            "Devices: computers, phones, servers, printers and smart equipment.",
            "Switches connect devices within a local network.",
            "Routers move traffic between different networks.",
            "IP addresses help identify devices on a network.",
        ],
        "example": "When a laptop connects to office Wi-Fi and opens an internal website, it communicates across the organisation's network.",
        "notes": "A computer network is a group of connected devices that exchange information. A switch commonly connects devices within the same local network, while a router connects different networks. IP addresses help data reach the correct destination.",
        "visual": "network",
    },
    {
        "section": "FOUNDATIONS",
        "title": "Network Protocols & Applications",
        "subtitle": "Protocols are agreed rules that allow systems to communicate.",
        "points": [
            "HTTP and HTTPS are used to access web resources.",
            "DNS translates domain names into IP addresses.",
            "TCP provides reliable, ordered data delivery.",
            "UDP is useful when low delay matters more than guaranteed delivery.",
            "SSH supports secure remote command-line access.",
        ],
        "example": "When you type a website name, DNS helps find its server; HTTPS then protects the web communication.",
        "notes": "Protocols define how data is exchanged. DNS helps translate a readable website name into an IP address. HTTPS protects web communication using encryption. TCP focuses on reliable delivery, while UDP is often used for real-time services where speed is important.",
        "visual": "flow",
    },
    {
        "section": "FOUNDATIONS",
        "title": "Operating Systems & Security",
        "subtitle": "The operating system manages hardware, software and user access.",
        "points": [
            "Examples include Windows, Linux, macOS, Android and iOS.",
            "Updates fix known vulnerabilities and bugs.",
            "User permissions limit what each account can do.",
            "Secure configuration reduces unnecessary exposure.",
        ],
        "example": "Using a standard user account for everyday work can reduce the impact of malicious software.",
        "notes": "An operating system manages the computer's resources and provides the environment where applications run. Security practices include installing updates, using strong account controls, disabling unnecessary services and limiting administrator privileges.",
        "visual": "device",
    },
    {
        "section": "FOUNDATIONS",
        "title": "Computer Hardware & Security",
        "subtitle": "Security begins with the physical devices that store and process information.",
        "points": [
            "CPU processes instructions; RAM holds active working data.",
            "Storage devices retain files and operating-system data.",
            "Firmware starts and helps control hardware.",
            "Physical access controls protect devices from theft or tampering.",
        ],
        "example": "Full-disk encryption can help protect files if a laptop is lost or stolen.",
        "notes": "Hardware is the physical foundation of a computer. Security is not limited to software. Organisations also protect laptops, servers and storage devices physically. Full-disk encryption is useful because it makes stored information difficult to read without the correct credentials.",
        "visual": "device",
    },
    {
        "section": "CORE SECURITY",
        "title": "What Is Cybersecurity?",
        "subtitle": "The practice of protecting systems, networks and information from digital attacks.",
        "points": [
            "Identify assets and understand possible risks.",
            "Protect systems using appropriate safeguards.",
            "Detect suspicious activity as early as possible.",
            "Respond to incidents and recover services.",
        ],
        "example": "A company may combine employee awareness, endpoint protection, firewalls, backups and incident response procedures.",
        "notes": "Cybersecurity is the practice of protecting computers, networks, applications and data. It includes prevention, detection, response and recovery. No single product can provide complete protection, so organisations use multiple layers of security.",
        "visual": "shield",
    },
    {
        "section": "CORE SECURITY",
        "title": "The CIA Triad",
        "subtitle": "Three fundamental goals guide information security.",
        "points": [
            "Confidentiality: information is seen only by authorised people.",
            "Integrity: information remains accurate and is not changed improperly.",
            "Availability: systems and data are accessible when needed.",
        ],
        "example": "Banking: account access controls confidentiality, transaction checks support integrity, and resilient services support availability.",
        "notes": "The CIA Triad stands for Confidentiality, Integrity and Availability. Confidentiality prevents unauthorised disclosure. Integrity protects accuracy and completeness. Availability ensures that authorised users can access systems and information when required. These three goals help us evaluate security controls.",
        "visual": "cia",
    },
    {
        "section": "THREATS",
        "title": "The Cyber Threat Landscape",
        "subtitle": "Threats can target people, devices, applications and infrastructure.",
        "points": [
            "Phishing and other social-engineering attacks.",
            "Malware, including ransomware and spyware.",
            "Credential theft and unauthorised account access.",
            "Exploitation of software vulnerabilities.",
            "Service disruption and data theft.",
        ],
        "example": "An attacker may steal a password through a fake sign-in page and then attempt to access company resources.",
        "notes": "The cyber threat landscape includes many types of attacks. Some target technology directly, while others manipulate people. Attackers may try to steal information, gain access, disrupt operations or demand payment. Understanding the threat helps an organisation choose suitable protections.",
        "visual": "threat",
    },
    {
        "section": "THREATS",
        "title": "Social Engineering & Phishing",
        "subtitle": "Attackers manipulate people into revealing information or taking unsafe actions.",
        "points": [
            "Phishing commonly uses deceptive emails, messages or websites.",
            "Attackers may impersonate trusted people or organisations.",
            "Warning signs include urgency, unexpected links and unusual requests.",
            "Verify requests using a trusted, separate communication channel.",
        ],
        "example": "A message claims that an account will be blocked and asks the recipient to sign in through an unfamiliar link.",
        "notes": "Social engineering targets human behaviour rather than only technical weaknesses. Phishing is a common example. The attacker may create urgency or pretend to be a trusted organisation. We should inspect the sender and destination, avoid unexpected links, and verify unusual requests independently.",
        "visual": "phishing",
    },
    {
        "section": "THREATS",
        "title": "Malware: Malicious Software",
        "subtitle": "Malware is software designed to harm, disrupt or gain unauthorised access.",
        "points": [
            "Virus: attaches to a file or program and spreads when it runs.",
            "Worm: can spread between systems without attaching to a host file.",
            "Trojan: disguises itself as legitimate or useful software.",
            "Ransomware: blocks access to data, often through encryption.",
            "Spyware: secretly collects information about a user or device.",
        ],
        "example": "Ransomware may encrypt an organisation's files and demand payment for a decryption key.",
        "notes": "Malware is a broad term for malicious software. Different types behave differently. A virus attaches to files, a worm can spread independently, a Trojan pretends to be legitimate software, ransomware can lock or encrypt data, and spyware secretly collects information.",
        "visual": "malware",
    },
    {
        "section": "PROTECTION",
        "title": "Cryptography & PKI",
        "subtitle": "Cryptography helps protect information while it is stored or transmitted.",
        "points": [
            "Encryption transforms readable data into protected ciphertext.",
            "Decryption restores data using the appropriate key.",
            "Symmetric encryption uses the same key to encrypt and decrypt.",
            "Asymmetric cryptography uses a public and private key pair.",
            "PKI uses certificates to help establish trust in public keys.",
        ],
        "example": "HTTPS uses cryptographic protocols and digital certificates to help protect communication with websites.",
        "notes": "Cryptography protects information using mathematical techniques. Encryption makes readable information difficult to understand without the right key. Symmetric encryption uses one shared key. Asymmetric cryptography uses a public and private key pair. Public Key Infrastructure, or PKI, supports the management and trust of digital certificates.",
        "visual": "encryption",
    },
    {
        "section": "PROTECTION",
        "title": "Network Security",
        "subtitle": "Network controls help manage traffic and detect suspicious activity.",
        "points": [
            "Firewall: allows or blocks traffic based on security rules.",
            "VPN: creates an encrypted connection across an untrusted network.",
            "IDS: monitors activity and raises alerts about suspicious behaviour.",
            "IPS: can detect and actively block certain malicious traffic.",
            "Network segmentation limits unnecessary access between zones.",
        ],
        "example": "A firewall can restrict inbound connections to a server so that only approved services are reachable.",
        "notes": "Network security protects communication and connected systems. A firewall filters traffic according to rules. A VPN protects traffic across an untrusted network. An Intrusion Detection System alerts on suspicious activity, while an Intrusion Prevention System can also block selected threats. Segmentation helps contain incidents.",
        "visual": "firewall",
    },
    {
        "section": "PROTECTION",
        "title": "Authentication & Access Control",
        "subtitle": "Make sure the right person gets the right level of access.",
        "points": [
            "Authentication verifies identity.",
            "Authorisation determines what an authenticated user may do.",
            "MFA uses more than one type of verification.",
            "Least privilege gives users only the access they need.",
            "Strong passwords and secure recovery methods matter.",
        ],
        "example": "A staff member signs in with a password and authenticator approval, then receives access only to the files required for their role.",
        "notes": "Authentication answers the question, 'Who are you?' Authorisation answers, 'What are you allowed to do?' Multi-factor authentication adds another verification factor. The principle of least privilege limits access to what is necessary for a person's role.",
        "visual": "lock",
    },
    {
        "section": "PROTECTION",
        "title": "Endpoint Security",
        "subtitle": "Protect laptops, desktops, servers and mobile devices.",
        "points": [
            "Keep operating systems and applications updated.",
            "Use endpoint protection and host firewalls.",
            "Apply device encryption and screen-lock policies.",
            "Monitor unusual behaviour and investigate alerts.",
            "Maintain secure backups and recovery procedures.",
        ],
        "example": "Endpoint detection and response tools can help security teams investigate suspicious activity on a company laptop.",
        "notes": "An endpoint is a device connected to a network, such as a laptop or server. Endpoint security combines updates, malware protection, encryption, access controls and monitoring. Endpoint Detection and Response tools can help security teams investigate suspicious behaviour and respond to incidents.",
        "visual": "device",
    },
    {
        "section": "PROTECTION",
        "title": "Application Security & Data Protection",
        "subtitle": "Build security into software and protect information throughout its lifecycle.",
        "points": [
            "Validate input and handle errors safely.",
            "Use secure authentication and session management.",
            "Apply updates and fix known vulnerabilities.",
            "Encrypt sensitive data in transit and at rest.",
            "Back up important information and test recovery.",
        ],
        "example": "A web application should check user permissions on the server, not rely only on hiding a button in the interface.",
        "notes": "Application security means reducing weaknesses in software during design, development and maintenance. Developers should validate inputs, manage sessions securely, enforce permissions on the server and fix vulnerabilities. Data protection also includes encryption, backups, retention rules and controlled access.",
        "visual": "code",
    },
    {
        "section": "PROTECTION",
        "title": "Cloud Security & Virtualisation",
        "subtitle": "Cloud services change where systems run, but security responsibilities remain.",
        "points": [
            "Cloud resources may include storage, servers, databases and applications.",
            "The shared-responsibility model divides duties between provider and customer.",
            "Misconfigured storage or permissions can expose data.",
            "Virtual machines and containers need secure configuration and updates.",
            "Monitor identities, configurations and activity logs.",
        ],
        "example": "A cloud storage bucket should not be publicly accessible unless public access is intentionally required.",
        "notes": "Cloud computing provides technology services over a network. Security responsibilities are shared between the cloud provider and customer, with the exact split depending on the service. Customers still need to manage identities, permissions, data, configurations and monitoring. Virtual machines and containers also require updates and secure settings.",
        "visual": "cloud",
    },
    {
        "section": "REAL-WORLD LEARNING",
        "title": "Cybersecurity Incidents: Lessons from Reality",
        "subtitle": "Real incidents show why layered security and preparation matter.",
        "points": [
            "WannaCry (2017): ransomware spread widely by exploiting vulnerable Windows systems.",
            "Colonial Pipeline (2021): a ransomware incident disrupted fuel pipeline operations.",
            "MOVEit (2023): attackers exploited a vulnerability in file-transfer software to steal data.",
            "Common lessons: patch systems, restrict access, segment networks and prepare response plans.",
        ],
        "example": "These incidents demonstrate that a single weakness can affect organisations, suppliers and customers.",
        "notes": "These examples show different ways cyber incidents can affect organisations. WannaCry highlighted the importance of timely patching. The Colonial Pipeline incident showed how a cyber incident can disrupt real-world operations. The MOVEit campaign demonstrated the risk posed by vulnerabilities in widely used software. The common lesson is to reduce exposure and prepare for recovery.",
        "visual": "timeline",
    },
    {
        "section": "SECURITY STRATEGY",
        "title": "Defence in Depth",
        "subtitle": "Use multiple layers so one failed control does not expose everything.",
        "points": [
            "People: awareness and clear reporting procedures.",
            "Perimeter and network: firewalls, segmentation and secure remote access.",
            "Endpoint and application: hardening, updates and protection tools.",
            "Data: encryption, access control and backups.",
            "Monitoring and response: logs, alerts, investigation and recovery.",
        ],
        "example": "If a phishing email bypasses a filter, MFA, endpoint protection and monitoring may still help stop or detect the attack.",
        "notes": "Defence in Depth means using multiple security layers. For example, email filtering may reduce phishing, user awareness may help people recognise suspicious messages, MFA may protect accounts, endpoint tools may detect malicious activity, and monitoring may help the security team respond. Layers work together rather than depending on one product.",
        "visual": "layers",
    },
    {
        "section": "CLOSING",
        "title": "Key Takeaways",
        "subtitle": "Cybersecurity is a continuous process, not a one-time installation.",
        "points": [
            "Understand the assets and risks that need protection.",
            "Use strong identity, network, endpoint and application controls.",
            "Keep systems updated and protect sensitive data.",
            "Monitor, report, respond and learn from incidents.",
            "Security is a shared responsibility across an organisation.",
        ],
        "example": "A security-aware employee who reports a suspicious email can help prevent a wider incident.",
        "notes": "To conclude, cybersecurity requires a combination of technology, processes and informed people. Organisations should understand their risks, apply appropriate controls, keep systems updated and prepare to respond. Everyone has a role in protecting information and services. Thank you for listening. I am happy to answer your questions.",
        "visual": "shield",
    },
    {
        "section": "THANK YOU",
        "title": "THANK YOU",
        "subtitle": "Understanding threats. Strengthening digital defence.",
        "tag": "Questions & Discussion",
        "points": [
            "Dharshini L.K.",
            "B.Sc. Computer Science with Artificial Intelligence",
            "CYBER SPACE SECURITY PRIVATE LIMITED",
        ],
        "example": "Thank you for your time and consideration.",
        "notes": "Thank you for your time and attention. I would be happy to answer any questions.",
        "visual": "shield",
    },
]

# ----------------------------- STYLE -----------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { --bg:#101613; --panel:#18231e; --panel2:#202d26; --mint:#e9f3eb; --muted:#a9b9ae; --green:#20b47a; --lime:#c8f36a; }
html, body, [data-testid="stAppViewContainer"] { background:var(--bg); color:var(--mint); font-family:'DM Sans',sans-serif; }
[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1200px; padding-top:1.2rem; padding-bottom:2rem; }
[data-testid="stSidebar"], [data-testid="collapsedControl"] { display:none; }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif; letter-spacing:-.035em; }
.topline { display:flex; justify-content:space-between; align-items:center; color:#a9b9ae; font-size:.78rem; letter-spacing:.16em; text-transform:uppercase; margin-bottom:1.2rem; }
.brand-dot { display:inline-block; width:8px; height:8px; border-radius:50%; background:#c8f36a; box-shadow:0 0 14px #c8f36a; margin-right:9px; }
.slide-shell { position:relative; overflow:hidden; border:1px solid rgba(200,243,106,.2); border-radius:26px; padding:clamp(24px,4vw,54px); min-height:500px; background:radial-gradient(circle at 88% 14%,rgba(32,180,122,.18),transparent 28%),linear-gradient(135deg,#1b2821,#111a15 70%); box-shadow:0 22px 70px rgba(0,0,0,.28); }
.slide-shell:before { content:''; position:absolute; inset:0; pointer-events:none; opacity:.16; background-image:linear-gradient(rgba(200,243,106,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(200,243,106,.12) 1px,transparent 1px); background-size:38px 38px; mask-image:linear-gradient(120deg,black,transparent 75%); }
.slide-content { position:relative; z-index:1; }
.eyebrow { color:var(--lime); font-size:.76rem; font-weight:700; letter-spacing:.2em; text-transform:uppercase; margin-bottom:20px; }
.hero-title { font-family:'Space Grotesk',sans-serif; font-size:clamp(2.7rem,6.3vw,5.6rem); line-height:.98; font-weight:700; letter-spacing:-.065em; color:#f2f8f1; margin:0 0 20px 0; }
.slide-title { font-family:'Space Grotesk',sans-serif; font-size:clamp(2.2rem,4.3vw,3.7rem); line-height:1.05; font-weight:700; letter-spacing:-.055em; color:#f2f8f1; margin:0 0 14px 0; }
.subtitle { color:#b8c8bd; font-size:clamp(1rem,1.6vw,1.25rem); max-width:760px; line-height:1.55; }
.point { display:flex; gap:13px; align-items:flex-start; padding:12px 0; border-bottom:1px solid rgba(233,243,235,.09); color:#e5eee7; font-size:1.03rem; line-height:1.45; }
.point:last-child { border-bottom:0; }
.point-mark { flex:0 0 9px; width:9px; height:9px; border-radius:3px; margin-top:8px; background:var(--lime); box-shadow:0 0 12px rgba(200,243,106,.55); }
.visual-card { height:100%; min-height:300px; border:1px solid rgba(200,243,106,.2); border-radius:22px; background:linear-gradient(145deg,rgba(32,180,122,.13),rgba(24,35,30,.9)); display:flex; align-items:center; justify-content:center; padding:20px; }
.big-icon { font-size:7rem; filter:drop-shadow(0 0 22px rgba(32,180,122,.45)); animation:float 4s ease-in-out infinite; }
@keyframes float { 0%,100%{transform:translateY(0)} 50%{transform:translateY(-12px)} }
.chip { display:inline-block; border:1px solid rgba(200,243,106,.35); border-radius:999px; padding:7px 12px; color:#d6f69b; background:rgba(200,243,106,.07); font-size:.76rem; margin:6px 5px 0 0; }
.example-box { margin-top:20px; border-left:3px solid var(--lime); background:rgba(200,243,106,.07); padding:15px 18px; border-radius:0 12px 12px 0; color:#dbe8dc; }
.notes-box { border:1px solid rgba(32,180,122,.3); background:#17241d; padding:20px 22px; border-radius:16px; color:#e7f0e8; line-height:1.7; }
.notes-label { color:var(--lime); font-size:.74rem; letter-spacing:.16em; font-weight:700; text-transform:uppercase; margin-bottom:8px; }
div.stButton > button { border-radius:12px; border:1px solid rgba(200,243,106,.3); background:#1b2b22; color:#eaf5e9; font-weight:600; min-height:44px; }
div.stButton > button:hover { border-color:#c8f36a; color:#c8f36a; background:#22362a; }
div.stButton > button[kind="primary"] { background:#bde96b; color:#122017; border:0; }
.progress-wrap { height:5px; background:#26342b; border-radius:99px; overflow:hidden; margin:8px 0 18px; }
.progress-fill { height:100%; background:linear-gradient(90deg,#20b47a,#c8f36a); border-radius:99px; }
.small-muted { color:#93a79a; font-size:.82rem; }
</style>
""", unsafe_allow_html=True)

# ----------------------------- STATE -----------------------------------
if "slide_index" not in st.session_state:
    st.session_state.slide_index = 0
if "show_notes" not in st.session_state:
    st.session_state.show_notes = False
if "auto_play" not in st.session_state:
    st.session_state.auto_play = False
if "interval" not in st.session_state:
    st.session_state.interval = 12

def go_to(index):
    st.session_state.slide_index = max(0, min(len(SLIDES)-1, index))
    st.session_state.show_notes = False

idx = st.session_state.slide_index
slide = SLIDES[idx]
progress = (idx + 1) / len(SLIDES)

# Top line and progress
st.markdown(f"""
<div class="topline">
  <div><span class="brand-dot"></span>CYBER SPACE SECURITY PRIVATE LIMITED</div>
  <div>CYBERSECURITY PRESENTATION&nbsp;&nbsp; · &nbsp;&nbsp;31 DEC 2026</div>
</div>
<div class="progress-wrap"><div class="progress-fill" style="width:{progress*100:.2f}%"></div></div>
""", unsafe_allow_html=True)

# Slide content
if idx == 0 or idx == len(SLIDES)-1:
    st.markdown(f"""
    <div class="slide-shell"><div class="slide-content">
      <div class="eyebrow">{slide['section']} · {idx+1:02d} / {len(SLIDES):02d}</div>
      <div style="display:flex;align-items:center;gap:26px;flex-wrap:wrap">
        <div style="flex:1;min-width:280px">
          <div class="hero-title">{slide['title']}</div>
          <div class="subtitle">{slide['subtitle']}</div>
          <div style="margin-top:26px">{''.join(f'<div class="point"><span class="point-mark"></span><span>{p}</span></div>' for p in slide['points'])}</div>
        </div>
        <div class="visual-card" style="flex:0 1 300px"><div class="big-icon">🛡️</div></div>
      </div>
      <div class="example-box">{slide['tag'] if 'tag' in slide else slide['example']}</div>
    </div></div>
    """, unsafe_allow_html=True)
else:
    visual_map = {
        "network": ("🌐", ["DEVICES", "SWITCH", "ROUTER", "INTERNET"]),
        "flow": ("🔁", ["REQUEST", "DNS", "HTTPS", "RESPONSE"]),
        "device": ("💻", ["DEVICE", "OS", "UPDATES", "ACCESS"]),
        "shield": ("🛡️", ["IDENTIFY", "PROTECT", "DETECT", "RESPOND"]),
        "cia": ("🔺", ["CONFIDENTIALITY", "INTEGRITY", "AVAILABILITY"]),
        "threat": ("⚠️", ["PEOPLE", "MALWARE", "CREDENTIALS", "VULNERABILITIES"]),
        "phishing": ("🎣", ["DECEPTIVE MESSAGE", "FAKE PAGE", "STOLEN CREDENTIALS"]),
        "malware": ("🧬", ["VIRUS", "WORM", "TROJAN", "RANSOMWARE"]),
        "encryption": ("🔐", ["PLAINTEXT", "KEY", "CIPHERTEXT"]),
        "firewall": ("🧱", ["INCOMING TRAFFIC", "RULE CHECK", "ALLOW / BLOCK"]),
        "lock": ("🔑", ["IDENTITY", "MFA", "PERMISSIONS"]),
        "code": ("🧑‍💻", ["INPUT", "VALIDATION", "SECURE DATA"]),
        "cloud": ("☁️", ["IDENTITY", "CONFIGURATION", "MONITORING"]),
        "timeline": ("🗓️", ["2017 · WANNACRY", "2021 · COLONIAL", "2023 · MOVEIT"]),
        "layers": ("🏰", ["PEOPLE", "NETWORK", "ENDPOINT", "DATA", "RESPONSE"]),
    }
    icon, labels = visual_map.get(slide["visual"], ("🛡️", ["SECURE", "MONITOR", "RESPOND"]))
    chips = "".join(f'<span class="chip">{x}</span>' for x in labels)
    points_html = "".join(f'<div class="point"><span class="point-mark"></span><span>{p}</span></div>' for p in slide["points"])
    st.markdown(f"""
    <div class="slide-shell"><div class="slide-content">
      <div class="eyebrow">{slide['section']} · {idx+1:02d} / {len(SLIDES):02d}</div>
      <div class="slide-title">{slide['title']}</div>
      <div class="subtitle">{slide['subtitle']}</div>
      <div style="display:flex;gap:30px;align-items:stretch;flex-wrap:wrap;margin-top:26px">
        <div style="flex:1.25;min-width:290px">{points_html}
          <div class="example-box"><b style="color:#c8f36a">REAL-WORLD EXAMPLE</b><br>{slide['example']}</div>
        </div>
        <div class="visual-card" style="flex:.75;min-width:240px;flex-direction:column;gap:16px">
          <div class="big-icon">{icon}</div><div style="text-align:center">{chips}</div>
        </div>
      </div>
    </div></div>
    """, unsafe_allow_html=True)

# Speaker notes
st.write("")
note_col1, note_col2 = st.columns([1, 3])
with note_col1:
    if st.button("🎤  Show speaker explanation" if not st.session_state.show_notes else "✕  Hide explanation", use_container_width=True):
        st.session_state.show_notes = not st.session_state.show_notes
with note_col2:
    st.markdown(f"<div class='small-muted' style='padding-top:12px'>Slide {idx+1} of {len(SLIDES)} · Use ← and → on your keyboard or the controls below.</div>", unsafe_allow_html=True)

if st.session_state.show_notes:
    st.markdown(f"<div class='notes-box'><div class='notes-label'>What to say</div>{slide['notes']}</div>", unsafe_allow_html=True)

# Navigation and autoplay
st.write("")
left, mid, right = st.columns([1, 2, 1])
with left:
    st.button("← Previous", disabled=(idx == 0), use_container_width=True, on_click=go_to, args=(idx-1,))
with mid:
    nav_cols = st.columns([1, 1, 1])
    with nav_cols[0]:
        if st.button("⏮ First", use_container_width=True, disabled=(idx == 0)):
            go_to(0)
            st.rerun()
    with nav_cols[1]:
        st.markdown(f"<div style='text-align:center;padding-top:12px;color:#a9b9ae;font-size:.85rem'>{idx+1:02d} / {len(SLIDES):02d}</div>", unsafe_allow_html=True)
    with nav_cols[2]:
        if st.button("Last ⏭", use_container_width=True, disabled=(idx == len(SLIDES)-1)):
            go_to(len(SLIDES)-1)
            st.rerun()
with right:
    st.button("Next →", type="primary", disabled=(idx == len(SLIDES)-1), use_container_width=True, on_click=go_to, args=(idx+1,))

with st.expander("Presentation settings", expanded=False):
    c1, c2 = st.columns(2)
    with c1:
        st.session_state.auto_play = st.toggle("Automatic slide progression", value=st.session_state.auto_play)
    with c2:
        st.session_state.interval = st.select_slider("Seconds per slide", options=[6, 8, 10, 12, 15, 20, 30], value=st.session_state.interval)
    st.caption("Automatic progression is intended for rehearsal. Turn it off when presenting live.")

if st.session_state.auto_play and idx < len(SLIDES)-1:
    components.html(
        f"""<script>
        setTimeout(() => {{
          const buttons = window.parent.document.querySelectorAll('button');
          for (const b of buttons) {{
            if (b.innerText.trim() === 'Next →' && !b.disabled) {{ b.click(); break; }}
          }}
        }}, {int(st.session_state.interval)*1000});
        </script>""",
        height=0,
    )

# Keyboard navigation (browser-level; buttons remain available as fallback)
components.html("""
<script>
window.addEventListener('keydown', function(e) {
  if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
  const buttons = window.parent.document.querySelectorAll('button');
  const target = e.key === 'ArrowRight' ? 'Next →' : '← Previous';
  for (const b of buttons) {
    if (b.innerText.trim() === target && !b.disabled) { b.click(); break; }
  }
});
</script>
""", height=0)

st.markdown("<div style='text-align:center;color:#718579;font-size:.75rem;margin-top:24px'>CYBERSECURITY · LEARN · PROTECT · RESPOND</div>", unsafe_allow_html=True)

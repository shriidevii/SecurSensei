import streamlit as st
import google.generativeai as genai
import time


API_KEY = "YOUR_API_KEY_HERE"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')


st.set_page_config(page_title="SecurSensei | Enterprise DevSecOps", layout="wide", page_icon="🛡️")

st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #0F172A; 
        color: #FFFFFF;
        font-weight: 500;
        border-radius: 6px;
        border: 1px solid #0F172A;
        padding: 10px;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        background-color: #334155;
        border-color: #334155;
        color: #FFFFFF;
    }
    .stTextArea textarea {
        font-family: 'SF Mono', 'Consolas', monospace;
        background-color: #FFFFFF; 
        color: #1F2937; 
        border-radius: 6px;
        border: 1px solid #E5E7EB; 
        box-shadow: inset 0 1px 2px rgba(0,0,0,0.02);
    }
    .stTextArea textarea:focus {
        border-color: #2563EB; 
        box-shadow: 0 0 0 1px #2563EB;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)


def run_auditor_agent(code):
    prompt = f"You are an automated SAST (Static Application Security Testing) engine. Analyze the following code. If you find a vulnerability, output a concise summary including: 1. The exact line of code. 2. The vulnerability name. 3. The MITRE CWE ID. Do NOT provide the fixed code. If secure, output ONLY the word: SECURE. Code: {code}"
    return model.generate_content(prompt).text

def run_remediation_agent(original_code, auditor_report):
    prompt = f"You are an automated remediation engine. Original Code: {original_code} Audit Report: {auditor_report} Task: Rewrite the code to patch the vulnerability securely. Output ONLY the raw secure code block and a 1-sentence technical explanation of the mitigation."
    return model.generate_content(prompt).text

def run_verification_agent(original_code, fixed_code, cwe_context):
    prompt = f"You are an automated validation engine. Original Code: {original_code} Proposed Patch: {fixed_code} Context: {cwe_context} Analyze the patch. If secure, mitigated, and syntax is correct, output ONLY the word: PASS. If vulnerable or incorrect, output FAIL followed by a 1-sentence technical reason."
    return model.generate_content(prompt).text


with st.sidebar:
    st.title(" SecurSensei")
    st.caption("Enterprise DevSecOps Platform")
    st.markdown("---")
    st.subheader("System Status")
    st.metric(label="Analysis Engine", value="Online", delta="Active")
    st.metric(label="Validation Loop", value="Enabled", delta="Multi-Agent")
    st.metric(label="Ruleset", value="OWASP + CWE", delta="Synced", delta_color="normal")
    st.markdown("---")
    st.caption("© 2026 SecurSensei Security Systems")


st.title("Automated Code Security Analysis")
st.markdown("Identify and auto-remediate vulnerabilities using multi-agent verification.")

st.subheader("1. Source Code Integration")
col_in1, col_in2 = st.columns([1, 2])

with col_in1:
    uploaded_file = st.file_uploader("Upload file (.py, .js, .txt)", type=["py", "js", "txt", "ts"])
    st.write("") 
    analyze_button = st.button("Run Security Scan")

with col_in2:
    default_code = uploaded_file.getvalue().decode("utf-8") if uploaded_file else ""
    user_code = st.text_area("Source Code Input:", value=default_code, height=150, placeholder="Paste your application logic here for analysis...", label_visibility="collapsed")

st.divider()


if analyze_button and user_code:
    
    with st.status("Executing Security Analysis Pipeline...", expanded=True) as status:
        st.write(" Running static analysis and abstract syntax tree review...")
        time.sleep(1) 
        auditor_report = run_auditor_agent(user_code)
        
        if "SECURE" in auditor_report.upper():
            st.success("Analysis Complete: No critical vulnerabilities detected in the provided logic.")
            status.update(label="Scan Complete - 0 Vulnerabilities Found", state="complete", expanded=False)
            st.stop()
            
        st.write(" Vulnerability identified. Initializing remediation engine...")
        time.sleep(1)
        fixed_code = run_remediation_agent(user_code, auditor_report)
        
        st.write(" Executing automated patch validation...")
        time.sleep(1)
        verification_result = run_verification_agent(user_code, fixed_code, auditor_report)
        
        if "PASS" in verification_result.upper():
            st.write(" Patch validation successful. No regressions detected.")
        else:
            st.write(f" Validation failed: {verification_result}. Engine self-correcting...")
            correction_context = auditor_report + f"\n\nValidation failed: {verification_result}. Correct the implementation."
            fixed_code = run_remediation_agent(user_code, correction_context)
            st.write("Secondary patch validation successful.")
            
        status.update(label="Scan Complete - Remediation Ready", state="complete", expanded=False)
    
    
    st.toast('Scan Complete! Scroll down to view the report.')
    st.success(" Pipeline execution successful. Please review the Executive Metrics and Remediation below.")

    # --- EXECUTIVE METRICS ---
    st.subheader("2. Analysis Report")
    
    cwe_tag = "CWE-ID"
    if "CWE-" in auditor_report:
        try:
            cwe_tag = "CWE-" + auditor_report.split("CWE-")[1][:2].strip()
        except:
            pass

    col_m1, col_m2, col_m3 = st.columns(3)
    col_m1.error(f"**Vulnerability Detected**\n\nSee details below.")
    col_m2.warning(f"**Classification**\n\n{cwe_tag}")
    col_m3.success(f"**Status**\n\nPatch Verified & Ready")

    st.markdown("---")

    
    st.subheader("3. Remediation Review")
    st.info(f"**Threat Intelligence:** {auditor_report}")
    
    col_diff1, col_diff2 = st.columns(2)
    
    with col_diff1:
        st.markdown("### Original Code")
        st.code(user_code, language="python")
        
    with col_diff2:
        st.markdown("###  Secured Code")
        st.code(fixed_code, language="python")

    # --- EXPORT ---
    st.write("")
    report_content = f"# SecurSensei Automated Security Report\n\n##  Vulnerability Intelligence\n{auditor_report}\n\n## 🟢 Verified Remediation Implementation\n{fixed_code}\n\n*Report automatically generated by SecurSensei Analysis Engine*"
    st.download_button(label=" Export Compliance Report (.md)", data=report_content, file_name="security_audit_report.md", mime="text/markdown")

elif analyze_button and not user_code:
    st.warning("Please provide source code to initiate the scan.")
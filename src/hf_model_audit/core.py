import json
import urllib.parse
import urllib.request

RISK_SUFFIXES = {".exe", ".dll", ".so", ".dylib", ".bat", ".ps1", ".sh"}
WEIGHT_SUFFIXES = {".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".gguf"}


def finding(rule, severity, message, path=None):
    return {"rule": rule, "severity": severity, "message": message, "path": path}


def audit_files(files, metadata=None):
    metadata = metadata or {}
    findings = []
    lower = [x.lower() for x in files]
    if not any(x in {"license", "license.txt", "license.md"} for x in lower) and not metadata.get("license"):
        findings.append(finding("HF001", "warning", "no license file or license metadata found", "license"))
    weight_files = [x for x in files if x.lower().rsplit(".", 1)[-1] in {s.lstrip('.') for s in WEIGHT_SUFFIXES} or x.lower().endswith(tuple(WEIGHT_SUFFIXES))]
    if not weight_files:
        findings.append(finding("HF002", "warning", "no common model weight files found"))
    if weight_files and not any(x.lower().endswith((".safetensors", ".gguf")) for x in weight_files):
        findings.append(finding("HF003", "warning", "weights appear to be pickle/checkpoint-only rather than safetensors/GGUF"))
    for path in files:
        lowered = path.lower()
        if any(lowered.endswith(suffix) for suffix in RISK_SUFFIXES):
            findings.append(finding("HF004", "warning", "executable or script artifact present in model repository", path))
    if not any(x.lower() == "config.json" for x in files):
        findings.append(finding("HF005", "info", "config.json not found at repository root", "config.json"))
    return {"file_count": len(files), "weight_files": weight_files, "findings": findings, "ok": not any(x["severity"] == "error" for x in findings)}


def fetch_model_metadata(repo_id, timeout=20):
    url = "https://huggingface.co/api/models/" + urllib.parse.quote(repo_id, safe="")
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def audit_hf_repo(repo_id, timeout=20):
    data = fetch_model_metadata(repo_id, timeout)
    files = [x.get("rfilename", "") for x in data.get("siblings", []) if isinstance(x, dict)]
    card = data.get("cardData") or {}
    license_value = card.get("license") or (data.get("license") if isinstance(data.get("license"), str) else None)
    report = audit_files(files, {"license": license_value})
    report["repo_id"] = repo_id
    report["license"] = license_value
    report["downloads"] = data.get("downloads")
    return report

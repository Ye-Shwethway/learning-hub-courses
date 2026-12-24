# Cloud Models and the Shared Responsibility Matrix

## Virtualization and Cloud Service Models

A **virtual machine (VM)** — including a rented **VPS** (Virtual Private Server) — is a software-emulated computer running on a physical host managed by a **hypervisor**. Cloud providers rent computing at three main layers:
- **IaaS (Infrastructure as a Service):** you rent virtual servers, disks, and networks (for example, your two VPS servers). You manage the operating system, patches, firewall, apps, and data.
- **PaaS (Platform as a Service):** the provider manages the OS and runtime; you upload only your application code and data.
- **SaaS (Software as a Service):** you use a finished web app (like Google Workspace or Gmail). You still manage user accounts, sharing settings, MFA, and your data.

## The Shared Responsibility Model

Security in the cloud is split between the provider ("security **of** the cloud" — physical buildings, hardware, hypervisor) and you ("security **in** the cloud" — accounts, data, configuration). Moving from IaaS to SaaS shifts OS patching to the provider, **but you NEVER outsource accountability for your users, access rules, or data**.

<!-- page -->

## Worked Example: Mapping Who Owns Each Security Layer

Let's encode the shared responsibility matrix so you can inspect who owns each layer across IaaS, PaaS, and SaaS.

```python
LAYERS = ["physical_host", "os_patching", "app_code", "user_access_and_data"]

def layer_owner(model: str, layer: str) -> str:
    if layer == "physical_host":
        return "provider"
    if layer == "user_access_and_data":
        return "customer"
    if model == "IaaS":
        return "customer"
    if model == "PaaS":
        return "provider" if layer == "os_patching" else "customer"
    if model == "SaaS":
        return "provider"
    raise ValueError(f"Unknown model: {model}")

for m in ["IaaS", "PaaS", "SaaS"]:
    owners = {l: layer_owner(m, l) for l in LAYERS}
    print(m, owners)
```

Output:
```text
IaaS {'physical_host': 'provider', 'os_patching': 'customer', 'app_code': 'customer', 'user_access_and_data': 'customer'}
PaaS {'physical_host': 'provider', 'os_patching': 'provider', 'app_code': 'customer', 'user_access_and_data': 'customer'}
SaaS {'physical_host': 'provider', 'os_patching': 'provider', 'app_code': 'provider', 'user_access_and_data': 'customer'}
```

**Trace:** Across all three models, `physical_host` stays `"provider"` and `user_access_and_data` stays `"customer"`. On a VPS (`IaaS`), `os_patching` and `app_code` are your responsibility; on `PaaS`, the provider handles `os_patching`; on `SaaS`, the provider handles the app too, leaving you responsible for accounts, sharing, and data.

<!-- page -->

## Why This Matters for Your Two VPS Servers

Watch out: **Renting a VPS does NOT mean the provider secures your Linux server.** A VPS is IaaS: the provider keeps the data center locked and the physical host patched, while SSH hardening, OS security updates, firewall rules, and backups inside your VPS are 100% your job.

## Key Points
- **IaaS** (VPS): you manage OS, patches, firewall, apps, and data.
- **PaaS**: provider manages OS; you manage app code, config, and data.
- **SaaS** (Google Workspace): provider manages app and OS; you still own MFA, user lifecycle, sharing, and data.
- The customer **always** owns data classification, accounts, and access permissions.
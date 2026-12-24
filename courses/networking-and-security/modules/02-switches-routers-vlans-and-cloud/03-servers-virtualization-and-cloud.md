# Servers, Virtualization, and Cloud Computing

In the past, running three services (a web app, a database, and a mail server) meant buying three physical server computers. Today, **virtualization** lets a single physical server (the **host**) run multiple isolated **Virtual Machines (VMs)** at the same time using software called a **hypervisor**. Each VM behaves like its own independent computer with its own operating system, CPU share, RAM, and virtual network card.

**Cloud computing** takes virtualization one step further: instead of buying and maintaining physical servers in your own closet, you rent VMs, storage, or software over the internet from a cloud provider. Cloud services fall into three classic layers:
- **IaaS (Infrastructure as a Service):** you rent a raw virtual server (like a Linux **VPS** — Virtual Private Server) and manage the OS and apps yourself.
- **PaaS (Platform as a Service):** you deploy your code; the provider manages the OS and runtime.
- **SaaS (Software as a Service):** ready-to-use apps in a browser (like Gmail or Google Docs).

## Worked Example: Checking VM Capacity on a Physical Host

```python
def can_place_vms(host_ram_gb: int, vm_rams_gb: list[int], reserve_gb: int = 4) -> bool:
    usable = host_ram_gb - reserve_gb
    return sum(vm_rams_gb) <= usable

print("3 small VMs on 16GB host:", can_place_vms(16, [4, 4, 4]))
print("4 VMs on 16GB host:      ", can_place_vms(16, [4, 4, 4, 4]))
```

**Exact output:**
```text
3 small VMs on 16GB host: True
4 VMs on 16GB host:       False
```

**Trace:**
1. The physical host has 16 GB of RAM and reserves 4 GB for the hypervisor/host OS, leaving `12 GB` usable.
2. Three 4 GB VMs need `12 GB` (`<= 12`), returning `True`.
3. Four 4 GB VMs need `16 GB` (`> 12`), returning `False`.

<!-- page -->

## Cloud Benefits and Trade-Offs

Renting a cloud VPS gives you fast setup, global reach, and no hardware maintenance — but you depend on your internet link, pay ongoing monthly rent, and remain responsible for securing everything you install on an IaaS server!

> **Watch out:** "In the cloud" does **not** mean "automatically secure." Under IaaS (such as a Linux VPS), the cloud provider secures the physical building and hypervisor, while **you** are 100% responsible for OS patches, firewalls, SSH keys, and backups inside your VM.

<!-- page -->

## Key Points

- A **hypervisor** runs multiple isolated **Virtual Machines (VMs)** on one physical server.
- **IaaS** rents virtual machines (e.g., a VPS); **PaaS** hosts your code; **SaaS** delivers finished software (e.g., Gmail).
- Cloud hosting removes hardware maintenance, but on an IaaS/VPS server you still own OS security, updates, and backups.

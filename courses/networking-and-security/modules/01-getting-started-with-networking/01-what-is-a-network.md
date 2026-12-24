# What a Network Is: Clients, Servers, and Size

A **computer network** is simply two or more devices connected together so they can share data or resources (like files, a printer, or an internet connection). Every device connected to a network is called a **node** (or **host**).

Inside a network, devices usually play one of two roles:
- A **client** asks for something — for example, a nurse's laptop requesting a patient chart, or your browser requesting a web page.
- A **server** waits for requests and sends back the answer — for example, a file server, a database server, or a web server.

Small home setups sometimes use a **peer-to-peer** network, where every computer shares files directly with the others without a dedicated server. Growing offices and hospitals use a **client-server** network with dedicated servers so backups, user accounts, and security are managed in one place.

Networks are also named by geographic size:
- **PAN (Personal Area Network):** a few meters (phone + Bluetooth earbuds).
- **LAN (Local Area Network):** one home, office, or hospital building.
- **WAN (Wide Area Network):** connects multiple LANs across cities or countries — the internet is the world's largest WAN.

## Worked Example: Classifying Network Roles and Scope

```python
devices = [
    {"name": "nurse-laptop-1", "role": "client", "site": "clinic-a"},
    {"name": "records-db", "role": "server", "site": "clinic-a"},
    {"name": "billing-pc", "role": "client", "site": "clinic-b"},
]

clients = [d["name"] for d in devices if d["role"] == "client"]
sites = {d["site"] for d in devices}
scope = "LAN" if len(sites) == 1 else "WAN"

print(f"clients={clients} scope={scope}")
```

**Exact output:**
```text
clients=['nurse-laptop-1', 'billing-pc'] scope=WAN
```

**Trace:**
1. `devices` lists three network nodes with their role (`client` or `server`) and physical building (`site`).
2. The list comprehension filters for `role == "client"`, collecting `['nurse-laptop-1', 'billing-pc']`.
3. `sites` finds two distinct buildings (`clinic-a` and `clinic-b`), so connecting them spans more than one location — a **WAN** rather than a single-building **LAN**.

<!-- page -->

## Dedicated Servers vs Peer-to-Peer

Once a computer joins a network, it is no longer isolated: a misconfiguration or virus on one machine can affect shared folders or other devices on the same LAN. That is why every real office network needs a designated **network administrator** responsible for updates, accounts, and backups.

> **Watch out:** Beginners often think a "server" must be a giant rack machine in a data center. "Server" is a **software role**, not a hardware shape — even a tiny Raspberry Pi or a \$5 cloud VM is a server if it runs software that listens for and answers client requests.

<!-- page -->

## Key Points

- A network connects two or more devices (**nodes**) to share data and resources.
- **Clients** send requests; **servers** listen and respond. Peer-to-peer has no central server; client-server centralizes files, accounts, and backups.
- **PAN** covers a few meters, **LAN** covers one building/site, and **WAN** connects multiple sites across distance.

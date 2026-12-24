# The TCP/IP 4-Layer Model and the Internet

The **internet** is a global "network of networks" bound together by one open suite of rules called **TCP/IP** (Transmission Control Protocol / Internet Protocol), published as public documents called **RFCs** (Requests for Comments).

Instead of OSI's 7 conceptual layers, TCP/IP organizes real internet software into **4 practical layers**:
1. **Link / Network Access** (combines OSI L1 + L2): Ethernet, Wi-Fi, MAC addresses.
2. **Internet** (matches OSI L3): **IP** — logical addressing and routing packets from network to network.
3. **Transport** (matches OSI L4): **TCP** (reliable, ordered delivery) and **UDP** (fast, lightweight delivery).
4. **Application** (combines OSI L5 + L6 + L7): user protocols like web browsing (HTTP/HTTPS), name lookup (DNS), and secure remote login (SSH).

## Worked Example: Mapping OSI Layers to TCP/IP Layers

```python
OSI_TO_TCPIP = {
    1: "Link",
    2: "Link",
    3: "Internet",
    4: "Transport",
    5: "Application",
    6: "Application",
    7: "Application",
}

for osi_num in range(1, 8):
    print(f"OSI L{osi_num} -> TCP/IP {OSI_TO_TCPIP[osi_num]}")
```

**Exact output:**
```text
OSI L1 -> TCP/IP Link
OSI L2 -> TCP/IP Link
OSI L3 -> TCP/IP Internet
OSI L4 -> TCP/IP Transport
OSI L5 -> TCP/IP Application
OSI L6 -> TCP/IP Application
OSI L7 -> TCP/IP Application
```

**Trace:**
1. OSI Layers 1 and 2 collapse into TCP/IP's **Link** layer.
2. OSI Layers 3 and 4 map 1-to-1 to **Internet** and **Transport**.
3. OSI Layers 5, 6, and 7 collapse into TCP/IP's **Application** layer, which is why real operating systems and apps only deal with those 4 clean boundaries.

<!-- page -->

## Why Open RFC Standards Made the Internet Possible

> **Watch out:** Do not assume "TCP/IP" means only two protocols! "TCP/IP" is the name of the **entire suite** of dozens of protocols (IP, TCP, UDP, DNS, DHCP, HTTP, TLS, and more) that work together across the 4 layers.

<!-- page -->

## Key Points

- The internet is a network of networks governed by open **RFC** standards in the **TCP/IP suite**.
- The **4 TCP/IP layers** are Link (OSI 1–2), Internet (OSI 3), Transport (OSI 4), and Application (OSI 5–7).
- Every chapter from here on zooms into one TCP/IP layer at a time — starting with IP addresses in Module 04!

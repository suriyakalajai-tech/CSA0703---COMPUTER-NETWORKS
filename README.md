# COMPUTER NETWORKS — ASSIGNMENT 1 (CO1)

**Course:** CSA0703 — Computer Networks  
**Topic:** Physical Layer & Communication Basics  
**Total:** 50 marks (Part A: 25, Part B: 25)  
**Repository:** https://github.com/suriyakalajai-tech/CSA0703---COMPUTER-NETWORKS

> **Evidence integrity:** Part A answers, calculations and Python programs are prepared. Part B real-network measurements and Cisco Packet Tracer evidence must come from the student's own device/lab. This repository deliberately does not invent IP addresses, ping results, throughput, Wi-Fi signal levels, screenshots or `.pkt` files.

## Repository layout

- `Task01/answer.md` — A1 network components, classification and capacity calculations
- `Task02/answer.md` — A2 topologies, OSI, protocols and standards
- `Task03/answer.md` — A3 media, Ethernet and 5G
- `Task04/answer.md` — A4 campus design, addressing and Python
- `Task05/answer.md` — A5 backbone evaluation and final recommendation
- `PartB/B1/README.md` — real network inspection, ping, traceroute and iperf3 evidence
- `PartB/B2/README.md` — Packet Tracer topology and failure-test procedure
- `PartB/B3/README.md` — wired/Wi-Fi, negotiation and controlled-impairment experiments
- `PartB/B4/README.md` — expansion calculation and validation
- `scripts/` — runnable Python solutions and tests
- `evidence/templates/` — tables to complete with actual results
- `evidence/commands/` — Windows evidence-collection script

## Run the Python programs

Python 3.10+ is recommended. No third-party packages are required.

```bash
python scripts/subnet_check.py
python scripts/ping_summary.py
python scripts/campus_topology_sim.py
python scripts/b3_impairment_model.py
python -m unittest discover -s tests -v
```

Expected test result: 13 tests pass. The cloud-only B1/B2/B3 supplements are clearly labelled and do not replace student-device or Packet Tracer evidence.

## Student environment details

Fill these in before final submission; they are intentionally not guessed:

- Student name: [enter name]
- Register number: [enter register number]
- Operating system: Windows 11 (student-reported; verify edition/build on the submission device)
- Python version: [run `python --version`]
- Cisco Packet Tracer version: [enter installed version]
- Wireshark version: [enter installed version, if used]

## Important submission status

**Prepared in this repository:** written Part A responses, calculation working, Python solutions, automated unit tests, network design diagram, Part B procedures and evidence templates.

**Not honestly reproducible from this cloud workspace:** the student's live Windows network configuration, their ISP routes/RTT, wired and Wi-Fi throughput, local signal strength, Packet Tracer GUI project file, and physical link-failure observations. These require the actual laptop/network or a lab environment. Use the supplied script and templates; do not replace missing measurements with made-up values.

See [Part B evidence status](evidence/STATUS.md) before submission.

# Network traffic analysis

[Portfolio](../README.md) · [Python script](summarize.py) · [Sample frames](frames.csv)

## Which protocol accounts for the most traffic?

In my Spring 2026 networking labs at Penn State, I used Wireshark to examine TCP/IP traffic and Nmap to identify devices on a lab network. I also used Kali Linux in VirtualBox for troubleshooting exercises.

This separate Python example uses **20 fictional frames**. Each row has a unique frame number, one protocol label, and a length in bytes. The script reads the local CSV file and never connects to a network.

## Two ways to measure the same sample

| Protocol | Frames | Share of frames | Bytes | Share of bytes |
| --- | ---: | ---: | ---: | ---: |
| DNS | 12 | 60% | 1,620 | 16.2% |
| TLS | 6 | 30% | 8,200 | 82.0% |
| NTP | 2 | 10% | 180 | 1.8% |
| **Total** | **20** | **100%** | **10,000** | **100%** |

DNS appears most often. The six TLS frames contain 8,200 bytes, so TLS contributes most of the volume. Counting frames answers a question about frequency. Adding their lengths answers a question about volume.

The sample has no timestamps, so it cannot tell us a transfer rate. Its labels alone also cannot establish whether any activity is suspicious.

## Try it

From the repository folder, run `python network-traffic/summarize.py`. To check a number by hand, divide the DNS byte total of 1,620 by the 10,000 bytes in the full sample. The result is 16.2%.

The script rejects duplicate frame IDs, missing labels, empty input, and invalid byte counts. The [tests](../tests/test_examples.py) include a repeated frame so an accidental duplicate cannot silently inflate the totals.

*AI-assisted demonstration with synthetic data. The figures are specific to this example.*

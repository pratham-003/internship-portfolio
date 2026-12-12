# Pratham Patel

**Cybersecurity Analytics and Operations at Penn State Scranton**  
CompTIA Network+ certified · Expected graduation May 2029 · [LinkedIn](https://www.linkedin.com/in/pratham-patel-14678524a/)

I’m looking for a **paid Summer 2027 internship** in cybersecurity, network engineering, IT support, software engineering, or database administration. I’m based in Pennsylvania and open to opportunities across the United States, including remote roles.

I like questions where the first number you see can be misleading. In one example below, the most common protocol accounts for only a small share of the bytes. In the other, a returned item can look like extra inventory if you count the wrong rows.

## Selected work

### [Network traffic analysis](network-traffic/README.md)

**Which protocol accounts for the most traffic?** In my IST 220 labs, I used Wireshark to examine TCP/IP traffic, Nmap to identify devices on a lab network, and Kali Linux in VirtualBox for troubleshooting.

The Python example compares frame counts with byte totals. DNS accounts for **60% of frames**, while TLS accounts for **82% of bytes** in the sample.

[See the input](network-traffic/frames.csv) · [Read the Python](network-traffic/summarize.py)

### [Flix2You customer and inventory database](inventory/README.md)

**How many copies are available right now?** For Flix2You, I designed a relational database in Microsoft SQL Server. I mapped the tables in an entity-relationship diagram, normalized the data, and wrote queries for customers and inventory.

The SQLite example keeps loan history separate from the current count. Of **six copies**, two are on loan and **four are available**.

[See the schema](inventory/schema.sql) · [Read the availability query](inventory/availability.sql)

## How to run the examples

Use Python 3.9 or newer with the standard library. From the repository folder, run these commands.

```sh
python network-traffic/summarize.py
python inventory/demo.py
python -m unittest discover -s tests -v
```

The [nine tests](tests/test_examples.py) check the results and edge cases, including duplicate records, returned copies, and missing customers. Both examples run offline.

## Beyond the lab

I serve as webmaster for the Indian Student Association at Penn State Scranton, where I work with student leaders on event flyers and social media. I speak English, Hindi, and Gujarati.

*The project summaries describe my coursework. The runnable examples are AI-assisted illustrations created for this portfolio using fictional data. The original course files and network captures stay private.*

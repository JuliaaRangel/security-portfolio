# What happens when you open a website

I used Wireshark in my Kali Linux lab to record what happens when I load example.com.

## 1. Finding the address (DNS)
![DNS lookup](1-dns.png)

Kali asked the DNS server for the address of example.com. The server answered with both IPv4 addresses, like 172.66.147.243, and IPv6 addresses. 
Kali used IPv6 to connect.

## 2. Saying hello (TCP handshake)
![TCP handshake](2-handshake.png)

Kali sends a SYN to greet the website, and the website answers with a SYN-ACK to acknowledge it. This happens on port 443, the port used for HTTPS.

## 3. Starting the encryption (TLS)
![Client Hello](3-encryption.png)

Encryption protects the data being passed between Kali and the website. Someone watching the network can still see which site I visited, but not what I did there.

## What I learned

I learned that even with encryption, others could still see which site I visit. 

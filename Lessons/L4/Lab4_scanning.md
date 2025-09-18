# Lab4

For lab credit in this module, please go back the Netcat lab (4.6.1 - Lab - Netcat) and repeat the 3rd challenge. This time, redirect everything to a file, ncat.out. Submit that file for credit.

Using specifically ncat, create an encrypted tunnel between your host machine and Kali. If needed,
install ncat (not nc, which should already exist) using `apt-get install ncat`.
Note that some output from Ncat usually shows up in stderr. This needs to be captured too. You can use 2>&1 after your filename to redirect stderr. Example:

ncat --some-switches 4567 > ncat.out 2>&1


## Nmap Labs
- Do not do a complete port scan if you only need to find hosts
    - Use the -sn or -sP options to only test for hosts, do not port scan
- Do not test for hosts that you know are already up
    - Use the -Pn to skip testing for host connectivity
- Only target what you need, if applicable
    - If you're looking for a common webserver, first try -p 80,443,8080 only
    - Don't scan 65, 535 ports or even the top 1000
- If you're scanning multiple hosts look at what you're scanning first 
    - Use the -sL to not scan but only list your targets
- If you're on a 255.255.255.0 netblock, don't scan the CIDR/16
    - 255 hosts is much more polite than loooking for 65,535 hosts.
- badsum
    - sudo nmap 10.10.0.20 -Pn --top-ports 100 -badsum
    - Badsum causes the target to behave in different ways
    - Maybe our packets get dropped by the host and we get no response
    - If they hit a firewall though, we might see a response
- top ports
    - sudo nmap 10.10.0.20 -sU --top--ports 20 --reason -T4
- scan for connectivity only
    - nmap 10.10.0.20 -sn -T4

## IPTABLES
- sudo iptables -I INPUT 1 -s 10.10.0.20 -j ACCEPT
- sudo iptables -I OUTPUT 1 -d 10.10.0.20 -j ACCEPT
- sudo iptables -Z
- sudo iptables -vn -L -Z

## CLEAR IPTABLES
- sudo iptables -D INPUT 1
- sudo iptables -D OUTPUT 1
- sudo iptables -L

### TCPDUMP
- enable hex and ascii, and don't resolve names
    sudo tcpdump -nnX host [ourIP] and host 10.10.0.20
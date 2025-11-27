#!/bin/python3

import socket, os, sys

def get_banner(ip, port):
    try:
        socket.setdefaulttimeout(2)
        s = socket.socket()
        s.connect((ip, port))
        recv_banner = s.recv(1024)
        return recv_banner
    except OSError as err:
        print(ip + ":" + str(port) + " " + str(err))

if __name__ == '__main__':

        port_list = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 993, 995, 1433, 1434, 1521,
                     1723, 1900, 2302, 3074, 3307, 3389, 4000, 4444, 5060, 5555, 5900, 5985, 5986,
                     6379, 6666, 6667, 6697, 8000, 8080, 8081, 9100, 9090, 27017]

        for x in range(82, 84): # put the last octet range here
            ip = '192.168.4.' + str(x) # update first three octets if necessary
            host_up = os.system(f"ping -c 1 -q {ip}") == 0
            if host_up:
                for port in port_list:
                    banner = get_banner(ip, port)
                    if banner:
                        print(f'[+] {ip}:{port} {banner}')
                        f = open('targets.txt', "a")
                        f.write(f'[+] {ip}:{port} {banner}')
                        f.close()


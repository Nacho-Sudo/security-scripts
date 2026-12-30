#!/usr/bin/python3
#coding: utf-8

import ipaddress, re, sys, subprocess

# python3 wichSystem.py 10.10.10.188

if len(sys.argv) != 2:
    print("\n[!] Uso: python3 " + sys.argv[0] + " <direccion-ip>\n")
    sys.exit(1)

def get_ttl(ip_address):

    # Lista de argumentos y sin shell: la entrada nunca se interpreta como comando
    proc = subprocess.run(["/usr/bin/ping", "-c", "1", ip_address], stdout=subprocess.PIPE)

    match = re.search(r"ttl=(\d{1,3})", proc.stdout.decode('utf-8'))

    return match.group(1) if match else None

def get_os(ttl):

    ttl = int(ttl)

    if ttl >= 0 and ttl <= 64:
        return "Linux"
    elif ttl >= 65 and ttl <= 128:
        return "Windows"
    else:
        return "Not Found"

if __name__ == '__main__':

    try:
        ip_address = str(ipaddress.IPv4Address(sys.argv[1]))
    except ValueError:
        print("\n[!] La direccion IP no es valida\n")
        sys.exit(1)

    ttl = get_ttl(ip_address)

    if ttl is None:
        print("\n[!] No hubo respuesta de %s\n" % ip_address)
        sys.exit(1)

    os_name = get_os(ttl)
    print("\n%s (ttl -> %s): %s\n" % (ip_address, ttl, os_name))

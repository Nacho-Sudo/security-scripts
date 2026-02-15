#!/usr/bin/env python3

from pwn import *
import hashlib
import time

HOST = "verbal-sleep.picoctf.net"
PORT = 50562
WORDLIST = "/usr/share/wordlists/rockyou.txt"

p = remote(HOST, PORT)

def crack_hash(hash_func, phase_name):

    p.recvuntil(b"hash: ")
    target_hash = p.recvline().decode().strip()

    with open(WORDLIST, "rb") as f:
        p1 = log.progress("Fuerza Bruta")
        p1.status(f"Iniciando fuerza bruta [{phase_name}]")

        time.sleep(2)

        for password in f:
            password = password.decode().strip()
            hashed = hash_func(password.encode()).hexdigest()

            if hashed == target_hash:
                p1.success(f"Contraseña encontrada: {password}")
                return password


def main():

    first = crack_hash(hashlib.md5, "FASE 1")
    p.recvuntil(b"identified hash: ")
    p.sendline(first.encode())

    second = crack_hash(hashlib.sha1, "FASE 2")
    p.recvuntil(b"identified hash: ")
    p.sendline(second.encode())

    third = crack_hash(hashlib.sha256, "FASE 3")
    p.recvuntil(b"identified hash: ")
    p.sendline(third.encode())

    print("\n" + p.recvall().decode())


if __name__ == "__main__":
    main()


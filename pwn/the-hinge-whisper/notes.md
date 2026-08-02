## Stage I
Check the security settings of the provided binary
```
>>> import pwn
>>> pwn.ELF("./the_hinge_whisper")
    Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      No canary found
    NX:         NX unknown - GNU_STACK missing
    PIE:        PIE enabled
    Stack:      Executable
    RWX:        Has RWX segments
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No
>>> 
```

### Arch: amd64-64-little
Little-endian 64-bit Intel/AMD architecture

Impact: dictates the payload structure

### RELRO: Full RELRO
RELocation Read-Only. RELRO protects the Global Offset Table (GOT), which is
a section in a program's data segment and stores the addresses of
dynamically-linked functions.

Impact: N/A (exploit does not use GOT hijacking)

### Stack: No canary found
A stack canary is a random value placed in memory before the return
address. The canary's integrity is checked before the function returns

Impact: enables stack smashing

### NX: NX unknown - GNU_STACK missing
No-eXecute. Isolates writable memory from executable memory. The GNU_STACK
header tells Linux whether to enable the NX bit on the memory pages allocated
for a process's stack. Prior to Linux Kernel 5.8, Linux defaulted to RWX in the
absence of the GNU_STACK header

Impact: enables shellcode injection

### PIE: PIE enabled
Position Independent Executable. The program instructions are loaded
into memory at random locations

Impact: the memory address must be "leaked" at runtime

### Stack: Executable
The stack is typically not executable to prevent shellcode injection

Impact: instructions written to the stack can be executed

### RWX: Has RWX segments
Memory pages are simultaneously Readable, Writable, and Executable

Impact: instructions written to the stack can be executed

### SHSTK: Enabled
SHadow STacK. Return addresses are copied to a second, hidden stack and
compared before returning. Requires hardware and OS support

Impact: target platform lacks this protection from stack smashing

### IBT: Enabled
Indirect Branch Tracking. Forces indirect jumps to land on compiler-inserted
markers (endbr64) to prevent function-pointer hijacking. Protects against
forward-edge control flow hijacking, like jump/call oriented programming.
Requires hardware and OS support

Impact: N/A (exploit utilized backward-edge transfer)

### Stripped: No
The binary still contains its debugging symbols

Impact: makes reversing and identifying vulnerable function easier

## Stage II
Decompile provided binary with Ghidra

Relevant portions of the vulnerable function:
```c
void service_hatch(void)
{
  undefined1 local_48 [64];
  
  printf("  [+] The keyway sits at: %p\n",local_48);
  printf("  [+] Forge your latch-key: ");
  fflush(stdout);
  read(0,local_48,0x50);
  return;
}
```

This function contains a stack buffer overflow vulnerability.  
Reading 0x50 (80) bytes from stdin into the 64-byte buffer.  

Ghidra names local stack variables based on their hexadecimal offset from the
stack frame pointer.  
Modern compilation often does away with the stack frame pointer, so this offset
is to the function return address.  
This means `local_48` indicates 0x48-byte offset (72 bytes) from the return
address.  
The payload will consist of the shellcode, whatever remains of the 72 bytes,
and the redirection address.

In this program, the stack is executable, and if the target platform is running
on a Linux Kernel older than 5.8, NX will be implicitly disabled.  
This means we can perform shellcode injection.  
With PIE enabled, we need the buffer's runtime address leaked.  
Luckily, the program prints it for us.

## Stage III
Generate shellcode

We will aim for executing `/bin/sh` with an execve syscall.
```python
>>> hex(int.from_bytes(b"/bin/sh", byteorder="little"))
'0x68732f6e69622f'
```
The syscall number for execve is 59 (0x3b).  
The "shellcode generator" compiles the required instructions from x86_64
assembly and prints the generated shellcode.

## Stage IV
Exploit

Utilized pwntools for convenience

See [script.py](./script.py)

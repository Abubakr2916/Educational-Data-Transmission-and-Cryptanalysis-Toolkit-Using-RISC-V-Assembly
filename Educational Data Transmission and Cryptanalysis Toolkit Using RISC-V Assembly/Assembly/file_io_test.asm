.data
filename: .asciz "Tests/input.txt"
buffer: .space 100
message: .asciz "File read successfully: "

.text
.globl main

main:
    la a0, filename
    li a1, 0
    li a7, 1024	
    ecall

    mv s0, a0

    blt s0, zero, error

    mv a0, s0
    la a1, buffer
    li a2, 100
    li a7, 63
    ecall

    mv s1, a0

    mv a0, s0
    li a7, 57
    ecall

    la a0, message
    li a7, 4
    ecall

    la a0, buffer
    li a7, 4
    ecall

    li a7, 10
    ecall

error:
    li a7, 4
    la a0, message
    ecall

    li a7, 10
    ecall

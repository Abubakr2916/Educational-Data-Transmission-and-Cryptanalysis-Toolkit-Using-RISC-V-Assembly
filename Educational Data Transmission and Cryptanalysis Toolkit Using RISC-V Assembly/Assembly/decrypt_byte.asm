
.data
sbox: .byte 14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7

.text
.globl main

main:
    li a0, 0x50
    li a1, 0x1234

    jal ra, decrypt_byte

    li a7, 1
    ecall

    li a7, 10
    ecall


decrypt_byte:
    srli t0, a0, 4
    andi t0, t0, 15

    andi t1, a0, 15

    li t2, 0
    la t5, sbox

decrypt_round:
    srli t4, a1, 12
    andi t4, t4, 15

    slli a1, a1, 4

    xor t6, t0, t4
    andi t6, t6, 15

    add t6, t5, t6
    lbu t6, 0(t6)

    xor t6, t1, t6
    andi t6, t6, 15

    addi t1, t0, 0
    addi t0, t6, 0

    addi t2, t2, 1
    li t3, 4

    blt t2, t3, decrypt_round

    slli t0, t0, 4
    or a0, t0, t1

    jalr zero, 0(ra)

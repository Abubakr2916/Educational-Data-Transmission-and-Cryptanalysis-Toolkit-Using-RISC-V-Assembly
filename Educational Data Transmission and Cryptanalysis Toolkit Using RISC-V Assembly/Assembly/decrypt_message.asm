
.data
ciphertext: .byte 150, 178, 47, 47, 202
plaintext: .space 5

sbox: .byte 14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7

.text
.globl main

main:
    la s0, ciphertext
    la s2, plaintext

    li s1, 5
    li s3, 0x1234

decrypt_loop:
    beq s1, zero, print_setup

    lbu a0, 0(s0)
    addi a1, s3, 0

    jal ra, decrypt_byte

    sb a0, 0(s2)

    addi s0, s0, 1
    addi s2, s2, 1
    addi s1, s1, -1

    j decrypt_loop


print_setup:
    la s0, plaintext
    li s1, 5

print_loop:
    beq s1, zero, exit_program

    lbu a0, 0(s0)

    li a7, 11
    ecall

    addi s0, s0, 1
    addi s1, s1, -1

    j print_loop


exit_program:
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


.data
plaintext: .byte 72, 69, 76, 76, 79
ciphertext: .byte 150, 178, 47, 47, 202

sbox: .byte 14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7

key_label: .asciz "Matching key (decimal): "
count_label: .asciz "\nTotal matching keys: "
newline: .asciz "\n"

.text
.globl main

main:
    la s0, plaintext
    la s1, ciphertext

    li s4, 0
    li s8, 0

key_loop:
    li t0, 65536
    bge s4, t0, search_finished

    addi s6, s0, 0
    addi s7, s1, 0
    li s5, 0

pair_loop:
    li t0, 5
    bge s5, t0, key_found

    lbu a0, 0(s6)
    addi a1, s4, 0

    jal ra, encrypt_byte

    lbu a2, 0(s7)
    bne a0, a2, next_key

    addi s6, s6, 1
    addi s7, s7, 1
    addi s5, s5, 1

    j pair_loop

key_found:
    la a0, key_label
    li a7, 4
    ecall

    addi a0, s4, 0
    li a7, 1
    ecall

    la a0, newline
    li a7, 4
    ecall

    addi s8, s8, 1

next_key:
    addi s4, s4, 1
    j key_loop

search_finished:
    la a0, count_label
    li a7, 4
    ecall

    addi a0, s8, 0
    li a7, 1
    ecall

    li a7, 10
    ecall


encrypt_byte:
    srli t0, a0, 4
    andi t0, t0, 15

    andi t1, a0, 15

    li t2, 0
    la t5, sbox

encrypt_round:
    andi t4, a1, 15
    srli a1, a1, 4

    xor t6, t1, t4
    andi t6, t6, 15

    add t6, t5, t6
    lbu t6, 0(t6)

    xor t6, t0, t6
    andi t6, t6, 15

    addi t0, t1, 0
    addi t1, t6, 0

    addi t2, t2, 1
    li t3, 4
    blt t2, t3, encrypt_round

    slli t0, t0, 4
    or a0, t0, t1

    jalr zero, 0(ra)

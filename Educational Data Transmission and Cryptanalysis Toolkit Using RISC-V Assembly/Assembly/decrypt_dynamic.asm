
.data
input_file: .asciz "Tests/decrypt_input.bin"
output_file: .asciz "Tests/decrypted_output.bin"

input_buffer: .space 1048578
output_buffer: .space 1048576

sbox: .byte 14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7

success_message: .asciz "Decryption completed.\n"
error_message: .asciz "File operation failed.\n"

.text
.globl main

main:
    la a0, input_file
    li a1, 0
    li a7, 1024
    ecall

    blt a0, zero, file_error
    mv s0, a0

    mv a0, s0
    la a1, input_buffer
    li a2, 1048578
    li a7, 63
    ecall

    mv s1, a0

    mv a0, s0
    li a7, 57
    ecall

    li t0, 2
    blt s1, t0, file_error

    la s2, input_buffer

    lbu t0, 0(s2)
    lbu t1, 1(s2)

    slli t0, t0, 8
    or s6, t0, t1

    addi s3, s1, -2
    addi s4, s2, 2
    la s5, output_buffer

decrypt_loop:
    beq s3, zero, write_output

    lbu a0, 0(s4)
    addi a1, s6, 0

    jal ra, decrypt_byte

    sb a0, 0(s5)

    addi s4, s4, 1
    addi s5, s5, 1
    addi s3, s3, -1

    j decrypt_loop

write_output:
    la a0, output_file
    li a1, 1
    li a7, 1024
    ecall

    blt a0, zero, file_error
    mv s7, a0

    mv a0, s7
    la a1, output_buffer
    addi a2, s1, -2
    li a7, 64
    ecall

    mv s0, a0

    mv a0, s7
    li a7, 57
    ecall

    blt s0, zero, file_error

    la a0, success_message
    li a7, 4
    ecall

    li a7, 10
    ecall

file_error:
    la a0, error_message
    li a7, 4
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

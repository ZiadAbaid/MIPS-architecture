// Purpose: Decode-stage control unit combining main decoder and ALU decoder.
// Inputs:  Op[5:0], Funct[5:0]
// Outputs: RegWriteD, MemtoRegD, MemWriteD, BranchD, ALUControlD[3:0], ALUSrcD, RegDstD, JumpD, ZeroExtD, MACD
`timescale 1ns/1ps 
`default_nettype none

module control_unit (
    input  wire [5:0] Op,
    input  wire [5:0] Funct,
    output wire       RegWriteD,
    output wire       MemtoRegD,
    output wire       MemWriteD,
    output wire       BranchD,
    output wire [3:0] ALUControlD,
    output wire       ALUSrcD,
    output wire       RegDstD,
    output wire       JumpD,
    output wire       ZeroExtD,
    output wire       MACD
);
    wire [2:0] ALUOp;

    main_dec md (
        .Op(Op),
        .RegWrite(RegWriteD),
        .MemtoReg(MemtoRegD),
        .MemWrite(MemWriteD),
        .Branch(BranchD),
        .ALUOp(ALUOp),
        .ALUSrc(ALUSrcD),
        .RegDst(RegDstD),
        .Jump(JumpD),
        .ZeroExt(ZeroExtD),
        .MAC(MACD)
    );

    alu_dec ad (
        .ALUOp(ALUOp),
        .Funct(Funct),
        .ALUControl(ALUControlD)
    );
endmodule 
`default_nettype wire

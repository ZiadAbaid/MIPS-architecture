// Purpose: Top-level 5-stage pipelined MIPS processor connecting datapath, control, and memories.
// Inputs:  clk, reset
// Outputs: None
`timescale 1ns/1ps 
`default_nettype none 

module mips #(
    parameter IMEM_FILE = "program1.hex",
    parameter DMEM_FILE = ""
) (
    input  wire clk,
    input  wire reset
);
    
    wire [5:0] OpD, FunctD;
    wire RegWriteD, MemtoRegD, MemWriteD, BranchD;
    wire [3:0] ALUControlD;
    wire ALUSrcD, RegDstD, JumpD, ZeroExtD, MACD;
    wire [31:0] PCF, InstrF, ALUOutM, WriteDataM, ReadDataM;
    wire MemWriteM;

    imem #(.MEMFILE(IMEM_FILE)) imem (
        .A(PCF),
        .RD(InstrF)
    );
    
    dmem #(.MEMFILE(DMEM_FILE)) dmem (
        .clk(clk),
        .WE(MemWriteM),
        .A(ALUOutM),
        .WD(WriteDataM),
        .RD(ReadDataM)
    );
   
    control_unit cu (
        .Op(OpD),
        .Funct(FunctD),
        .RegWriteD(RegWriteD),
        .MemtoRegD(MemtoRegD),
        .MemWriteD(MemWriteD),
        .BranchD(BranchD),
        .ALUControlD(ALUControlD),
        .ALUSrcD(ALUSrcD),
        .RegDstD(RegDstD),
        .JumpD(JumpD),
        .ZeroExtD(ZeroExtD),
        .MACD(MACD)
    );
   
    datapath dp (
        .clk(clk),
        .reset(reset),
        .RegWriteD(RegWriteD),
        .MemtoRegD(MemtoRegD),
        .MemWriteD(MemWriteD),
        .BranchD(BranchD),
        .ALUControlD(ALUControlD),
        .ALUSrcD(ALUSrcD),
        .RegDstD(RegDstD),
        .JumpD(JumpD),
        .ZeroExtD(ZeroExtD),
        .MACD(MACD),
        .OpD(OpD),
        .FunctD(FunctD),
        .PCF(PCF),
        .InstrF(InstrF),
        .ALUOutM(ALUOutM),
        .WriteDataM(WriteDataM),
        .MemWriteM(MemWriteM),
        .ReadDataM(ReadDataM)
    );
endmodule
`default_nettype wire

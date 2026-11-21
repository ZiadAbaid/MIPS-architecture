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
    output wire       ZeroExtD
);
    wire [2:0] ALUOp;
  main_dec md(
        .op(Op),
        .RegWriteD(RegWriteD) , .MemtoRegD(MemtoRegD) , .MemWriteD(MemWriteD) , .BranchD(BranchD) , .ALUop(ALUOp) 
        ,.ALUSrcD(ALUSrcD) , .RegDstD(RegDstD) , .jump(JumpD) , .ZeroExt(ZeroExtD)
         ) ;

alu_dec ad(
    .ALUop(ALUOp), .funct(Funct), .ALUControl(ALUControlD)
);
endmodule 
`default_nettype wire 
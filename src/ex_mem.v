// Purpose: EX/MEM pipeline register buffering execute-stage control signals and ALU results.
//          Milestone 2: PCBranch, Zero and Branch removed, the branch no longer travels past ID.
// Inputs:  clk, reset, ALUOutE[31:0], WriteDataE[31:0], WriteRegE[4:0], RegWriteE, MemtoRegE, MemWriteE
// Outputs: ALUOutM[31:0], WriteDataM[31:0], WriteRegM[4:0], RegWriteM, MemtoRegM, MemWriteM
`timescale 1ns/1ps
`default_nettype none

module ex_mem(
    input wire clk,
    input wire reset,
    input wire[31:0] ALUOutE,
    input wire[31:0] WriteDataE,
    input wire[4:0] WriteRegE,
    input wire RegWriteE,
    input wire MemtoRegE,
    input wire MemWriteE,
    output reg[31:0] ALUOutM,
    output reg[31:0] WriteDataM,
    output reg[4:0] WriteRegM,
    output reg RegWriteM,
    output reg MemtoRegM,
    output reg MemWriteM
);

always @(posedge clk or posedge reset) begin
    if (reset==1'b1) begin
        ALUOutM<=32'h00000000;
        WriteDataM <= 32'h00000000;
        WriteRegM<=5'b00000;
        RegWriteM <=1'b0;
        MemtoRegM<=1'b0;
        MemWriteM<= 1'b0;
    end
    else begin
        ALUOutM<=ALUOutE;
        WriteDataM<= WriteDataE;
        WriteRegM<=WriteRegE;
        RegWriteM <= RegWriteE;
        MemtoRegM<=MemtoRegE;
        MemWriteM <=MemWriteE;
    end
end
endmodule
`default_nettype wire

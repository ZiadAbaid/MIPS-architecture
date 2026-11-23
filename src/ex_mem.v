// Purpose: EX/MEM pipeline register buffering execute-stage control signals and ALU results.
// Inputs:  clk, reset, ALUOutE[31:0], WriteDataE[31:0], PCBranchE[31:0], WriteRegE[4:0], ZeroE, RegWriteE, MemtoRegE, MemWriteE, BranchE
// Outputs: ALUOutM[31:0], WriteDataM[31:0], PCBranchM[31:0], WriteRegM[4:0], ZeroM, RegWriteM, MemtoRegM, MemWriteM, BranchM
`timescale 1ns/1ps 
`default_nettype none 

module ex_mem(
    input wire clk,
    input wire reset,
    input wire[31:0] ALUOutE,
    input wire[31:0] WriteDataE,
    input wire[31:0]PCBranchE,
    input wire[4:0] WriteRegE,
    input wire ZeroE,
    input wire RegWriteE,
    input wire MemtoRegE,
    input wire MemWriteE,
    input wire BranchE,
    output reg[31:0] ALUOutM,
    output reg[31:0] WriteDataM,
    output reg[31:0]PCBranchM,
    output reg[4:0] WriteRegM,
    output reg ZeroM,
    output reg RegWriteM,
    output reg MemtoRegM,
    output reg MemWriteM,
    output reg BranchM

);

always @(posedge clk or posedge reset) begin
    if (reset==1'b1) begin 
        ALUOutM<=32'h00000000;
        WriteDataM<=32'h00000000;
        PCBranchM<=32'h00000000;
        WriteRegM<=5'b00000;
        ZeroM<=1'b0;
        RegWriteM<=1'b0;
        MemtoRegM<=1'b0;
        MemWriteM<=1'b0;
        BranchM<=1'b0;
    end
    else begin 
        ALUOutM<=ALUOutE;
        WriteDataM<=WriteDataE;
        PCBranchM<=PCBranchE;
        WriteRegM<=WriteRegE;
        ZeroM<=ZeroE;
        RegWriteM<=RegWriteE;
        MemtoRegM<=MemtoRegE;
        MemWriteM<=MemWriteE;
        BranchM<=BranchE;

    end
end
endmodule
`default_nettype wire

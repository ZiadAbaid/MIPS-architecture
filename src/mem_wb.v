// Purpose: MEM/WB pipeline register buffering memory-stage control signals and read/ALU data.
// Inputs:  clk, reset, ReadDataM[31:0], ALUOutM[31:0], WriteRegM[4:0], RegWriteM, MemtoRegM
// Outputs: ReadDataW[31:0], ALUOutW[31:0], WriteRegW[4:0], RegWriteW, MemtoRegW
`timescale 1ns / 1ps
`default_nettype none 

module mem_wb(
    input wire clk,
    input wire reset,
    input wire[31:0] ReadDataM,
    input wire[31:0] ALUOutM,
    input wire[4:0]WriteRegM,
    input wire RegWriteM,
    input wire MemtoRegM,
    output reg[31:0] ReadDataW,
    output reg[31:0] ALUOutW,
    output reg[4:0]WriteRegW,
    output reg RegWriteW,
    output reg MemtoRegW

);

always @(posedge clk or posedge reset) begin
    if (reset==1'b1) begin 
        ReadDataW<=32'h00000000;
        ALUOutW<=32'h00000000;
        WriteRegW<=5'b00000;
        RegWriteW<=1'b0;
        MemtoRegW<=1'b0;
    end
    else begin 
        ReadDataW<=ReadDataM;
        ALUOutW<=ALUOutM;
        WriteRegW<=WriteRegM;
        RegWriteW<=RegWriteM;
        MemtoRegW<=MemtoRegM;

    end
end

endmodule
`default_nettype wire

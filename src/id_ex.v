`timescale 1ns/1ps 
`default_nettype none 

module id_ex (
input wire clk,
input wire reset, 

input wire RegWriteD,
input wire MemtoRegD,
input wire MemWriteD,
input wire[31:0] RD1D, 
input wire[31:0] RD2D,
input wire[31:0] SignImmD,
input wire[31:0] PCPlus4D, 
input wire[4:0] RtD, 
input wire[4:0] RdD,
input wire BranchD,
input wire[3:0] ALUControlD,
input wire ALUSrcD,
input wire RegDstD,

output reg RegWriteE,
output reg MemtoRegE,
output reg MemWriteE,
output reg [31:0] RD1E, 
output reg [31:0] RD2E,
output reg [31:0] SignImmE,
output reg [31:0] PCPlus4E, 
output reg [4:0] RtE,
output reg [4:0] RdE, 
output reg  BranchE,
output reg [3:0] ALUControlE, 
output reg ALUSrcE,
output reg  RegDstE
);

always @(posedge clk or posedge reset ) begin 
    if (reset==1'b1) begin
    RegWriteE<=1'b0;
    MemtoRegE<=1'b0;
    MemWriteE<=1'b0;
    RD1E<=32'h00000000; 
    RD2E<=32'h00000000;
    SignImmE<=32'h00000000;
    PCPlus4E<=32'h00000000; 
    RtE<=5'b00000; 
    RdE<=5'b00000; 
    BranchE<=1'b0;
    ALUControlE<=4'h0; 
    ALUSrcE<=1'b0;
    RegDstE<=1'b0;
    end
else begin 
    RegWriteE<=RegWriteD;
    MemtoRegE<=MemtoRegD;
    MemWriteE<=MemWriteD;
    RD1E<=RD1D; 
    RD2E<=RD2D;
    SignImmE<=SignImmD;
    PCPlus4E<=PCPlus4D;
    RtE<=RtD;
    RdE<=RdD;
    BranchE<=BranchD;
    ALUControlE<=ALUControlD;
    ALUSrcE<=ALUSrcD;
    RegDstE<=RegDstD;

end
end

endmodule
`default_nettype wire 
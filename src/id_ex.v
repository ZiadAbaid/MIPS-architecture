// Purpose: ID/EX pipeline register buffering decode-stage control signals and operands.
//          Milestone 2: FlushE clears every output at the clock edge (bubble), RsD/RsE added for forwarding,
//          BranchD/E and PCPlus4D/E removed because the branch is now finished in ID.
// Inputs:  clk, reset, FlushE, RegWriteD, MemtoRegD, MemWriteD, RD1D[31:0], RD2D[31:0], SignImmD[31:0],
//          RsD[4:0], RtD[4:0], RdD[4:0], ALUControlD[3:0], ALUSrcD, RegDstD, MACD
// Outputs: RegWriteE, MemtoRegE, MemWriteE, RD1E[31:0], RD2E[31:0], SignImmE[31:0],
//          RsE[4:0], RtE[4:0], RdE[4:0], ALUControlE[3:0], ALUSrcE, RegDstE, MACE
`timescale 1ns/1ps
`default_nettype none

module id_ex (
input wire clk,
input wire reset,
input wire FlushE,

input wire RegWriteD,
input wire MemtoRegD,
input wire MemWriteD,
input wire[31:0] RD1D,
input wire[31:0] RD2D,
input wire[31:0] SignImmD,
input wire[4:0] RsD,
input wire[4:0] RtD,
input wire[4:0] RdD,
input wire[3:0] ALUControlD,
input wire ALUSrcD,
input wire RegDstD,
input wire MACD,

output reg RegWriteE,
output reg MemtoRegE,
output reg MemWriteE,
output reg [31:0] RD1E,
output reg [31:0] RD2E,
output reg [31:0] SignImmE,
output reg [4:0] RsE,
output reg [4:0] RtE,
output reg [4:0] RdE,
output reg [3:0] ALUControlE,
output reg ALUSrcE,
output reg  RegDstE,
output reg MACE
);

always @(posedge clk or posedge reset ) begin
    if (reset==1'b1) begin
    RegWriteE<=1'b0;
    MemtoRegE<=1'b0;
    MemWriteE<=1'b0;
    RD1E<=32'h00000000;
    RD2E<=32'h00000000;
    SignImmE<=32'h00000000;
    RsE<= 5'b00000;
    RtE<=5'b00000;
    RdE<=5'b00000;
    ALUControlE<=4'h0;
    ALUSrcE<=1'b0;
    RegDstE<=1'b0;
    MACE<=1'b0;
    end
else if (FlushE ==1'b1) begin     // M2: bubble, nothing is written and nothing is forwarded
    RegWriteE <=1'b0;
    MemtoRegE<= 1'b0;
    MemWriteE<=1'b0;
    RD1E <= 32'h00000000;
    RD2E<=32'h00000000;
    SignImmE<= 32'h00000000;
    RsE <=5'b00000;
    RtE<=5'b00000;
    RdE <= 5'b00000;
    ALUControlE<=4'h0;
    ALUSrcE <=1'b0;
    RegDstE<= 1'b0;
    MACE <= 1'b0;
end
else begin
    RegWriteE<=RegWriteD;
    MemtoRegE<=MemtoRegD;
    MemWriteE<=MemWriteD;
    RD1E<=RD1D;
    RD2E<=RD2D;
    SignImmE<=SignImmD;
    RsE <= RsD;
    RtE<=RtD;
    RdE<=RdD;
    ALUControlE<=ALUControlD;
    ALUSrcE<=ALUSrcD;
    RegDstE<=RegDstD;
    MACE<=MACD;

end
end

endmodule
`default_nettype wire

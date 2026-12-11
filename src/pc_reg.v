// Purpose: Program counter register. Holds its value while StallF = 1 (Milestone 2).
// Inputs:  clk, reset, StallF, PCNextF[31:0]
// Outputs: PCF[31:0]
`timescale 1ns/1ps
`default_nettype none

module pc_reg(
    input wire clk,
    input wire reset ,
    input wire StallF,
    input wire[31:0] PCNextF,
    output reg [31:0] PCF
);

always @(posedge clk or posedge reset) begin
    if (reset==1'b1) begin
        PCF <= 32'h00000000;
    end
    else if (StallF ==1'b1) begin
        PCF<= PCF;          // M2: stall -> fetch the same instruction again
    end
    else begin
        PCF<=PCNextF;
    end
end

endmodule
`default_nettype wire

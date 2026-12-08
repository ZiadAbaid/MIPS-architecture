// Purpose: EX-stage Multiply-Accumulate (MAC) unit with 32-bit accumulator register.
// Inputs:  clk, reset, MACE, AccE, SrcAE[31:0], SrcBE[31:0]
// Outputs: MACResult[31:0]
`timescale 1ns/1ps
`default_nettype none

module mac_unit (
    input  wire        clk,
    input  wire        reset,
    input  wire        MACE,
    input  wire        AccE,
    input  wire [31:0] SrcAE,
    input  wire [31:0] SrcBE,
    output wire [31:0] MACResult
);
    reg  [31:0] ACC;
    wire signed [31:0] product;
    wire [31:0] acc_in;

    // Signed 32x32 multiply keeping the low 32 bits (overflow wraps around).
    assign product   = $signed(SrcAE) * $signed(SrcBE);
    assign acc_in    = (AccE == 1'b1) ? ACC : 32'd0;
    assign MACResult = acc_in + product;

    always @(posedge clk or posedge reset) begin
        if (reset == 1'b1) begin
            ACC <= 32'd0;
        end else if (MACE == 1'b1) begin
            ACC <= MACResult;
        end
    end
endmodule
`default_nettype wire

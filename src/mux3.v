// Purpose: 3-input multiplexer used by the EX-stage forwarding muxes (forwardaemux, forwardbemux).
// Inputs:  d0[WIDTH-1:0] (register file value), d1[WIDTH-1:0] (ResultW), d2[WIDTH-1:0] (ALUOutM), s[1:0]
// Outputs: y[WIDTH-1:0]
// s = 00 -> d0, s = 01 -> d1, s = 10 -> d2. s = 11 never happens; it is treated like 10 so y is never X.
`timescale 1ns/1ps
`default_nettype none

module mux3 #(parameter WIDTH = 32)(
    input wire [WIDTH-1:0] d0,
    input wire[WIDTH-1:0] d1,
    input wire [WIDTH-1:0] d2,
    input wire[1:0] s ,
    output wire [WIDTH-1:0] y
);

assign y= (s==2'b00) ? d0 :
          (s == 2'b01) ? d1 : d2;

endmodule
`default_nettype wire

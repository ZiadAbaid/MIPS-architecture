`timescale 1ns/1ps
`default_nettype none 

module signext(
    input wire[15:0] a,
    input wire zeroext ,
    output wire[31:0] y
);

assign y = (zeroext == 1'b1) ? {16'b0, a} : {{16{a[15]}} , a};

endmodule
`default_nettype wire

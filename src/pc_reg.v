`timescale 1ns/1ps 
`default_nettype none

module pc_reg(
    input wire clk,
    input wire reset ,
    input wire[31:0] PCNextF,
    output reg [31:0] PCF
);

always @(posedge clk or posedge reset) begin
    if (reset==1'b1) begin
        PCF <= 32'h00000000;
    end
    else begin
        PCF<=PCNextF;
    end
end

endmodule
`default_nettype wire

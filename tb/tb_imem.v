`timescale 1ns/1ps 
`default_nettype none

module tb_imem; 
reg[31:0]A=32'd0; 
wire[31:0]RD;
localparam DIR = "C:/MATERIAL/semester 7/Microcomputer applications/mips_m1/programs/";
imem #(.MEMFILE({DIR, "imem_test.hex"})) dut (
    .A(A), .RD(RD)
);
initial begin
    A=32'd4 ; 
    #1; 
    $display("RD=%h" , RD) ; 
end

endmodule
`default_nettype wire 
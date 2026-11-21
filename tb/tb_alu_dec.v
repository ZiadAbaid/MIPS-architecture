`timescale 1ns/1ps 
`default_nettype none

module tb_alu_dec;
reg[2:0] ALUop=3'b000;
reg[5:0] funct=6'b000000;
wire[3:0] ALUControl;

alu_dec dut(
    .funct(funct) , .ALUControl(ALUControl) , .ALUop(ALUop)
);

initial begin 
    ALUop=3'b011; funct=6'b100100;
    #1;
    $display("ALUControl=%h", ALUControl);
    #1;
    ALUop=3'b010; funct=6'b100000;
    #1;
    $display("ALUControl=%h", ALUControl);
    $finish; 
end
endmodule
`default_nettype wire 
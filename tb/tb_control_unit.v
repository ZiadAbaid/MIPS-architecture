`timescale 1ns/1ps 
`default_nettype none 

module tb_control_unit; 
    reg [5:0] Op =6'b000000;
    reg [5:0] Funct=6'b000000;
    wire RegWriteD;
    wire MemtoRegD;
    wire MemWriteD;
    wire BranchD;
    wire [3:0]ALUControlD;
    wire ALUSrcD;
    wire RegDstD;
    wire JumpD;
    wire ZeroExtD;

control_unit dut( .Op(Op),
            .RegWriteD(RegWriteD) , .MemtoRegD(MemtoRegD) , .MemWriteD(MemWriteD) , .BranchD(BranchD)
        ,.ALUSrcD(ALUSrcD) , .RegDstD(RegDstD) , .JumpD(JumpD) , .ZeroExtD(ZeroExtD), .Funct(Funct), .ALUControlD(ALUControlD)
);

initial begin 
    Op=6'b000000 ; Funct=6'b100000; 
    #1
    $display("RegWriteD=%b" ,RegWriteD , "RegDst=%b", RegDstD ,"ALUSrc=%b", ALUSrcD ,"ALUcontrol=%b", ALUControlD);
    $finish; 
end

endmodule
`default_nettype wire
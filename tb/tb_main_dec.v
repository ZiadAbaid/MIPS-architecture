`timescale 1ns/1ps 
`default_nettype none 

module tb_main_dec ; 
 reg [5:0] op;
 wire RegWriteD; 
 wire MemtoRegD;
 wire MemWriteD;
 wire BranchD;
     wire[2:0] ALUop;
    wire ALUSrcD;
wire RegDstD;
    wire jump;
    wire ZeroExt;

    main_dec dut(
        .op(op),
        .RegWriteD(RegWriteD) , .MemtoRegD(MemtoRegD) , .MemWriteD(MemWriteD) , .BranchD(BranchD) , .ALUop(ALUop) 
        ,.ALUSrcD(ALUSrcD) , .RegDstD(RegDstD) , .jump(jump) , .ZeroExt(ZeroExt)
    ) ;

    initial begin 
    op=6'b000000;
    #10
    $display("RegWriteD =%d" , RegWriteD);
    $display("RegDst=%d" , RegDstD) ; $display("ALUop=%b" ,ALUop );
    
    end

endmodule

`default_nettype wire 


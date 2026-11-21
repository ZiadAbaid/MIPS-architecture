`timescale 1ns/1ps
`default_nettype none

module tb_datapath;
reg clk=1'b0;
reg reset = 1'b1;
reg RegWriteD=1'b1;
reg MemtoRegD = 1'b0;
reg MemWriteD=1'b0;
reg BranchD = 1'b0;
reg[3:0] ALUControlD=4'b0010;
reg ALUSrcD = 1'b1;
reg RegDstD=1'b0;
reg JumpD = 1'b0;
reg ZeroExtD=1'b0;
reg [31:0] InstrF = 32'h20080005;
reg[31:0] ReadDataM=32'd0;

wire[5:0] OpD;
wire [5:0] FunctD;
wire[31:0] PCF;
wire[31:0] ALUOutM;
wire [31:0] WriteDataM;
wire MemWriteM;

integer errors = 0;

datapath dut (
    .clk(clk) , .reset(reset),.RegWriteD(RegWriteD) , .MemtoRegD(MemtoRegD), .MemWriteD(MemWriteD),
    .BranchD(BranchD) , .ALUControlD(ALUControlD),.ALUSrcD(ALUSrcD) , .RegDstD(RegDstD), .JumpD(JumpD) , .ZeroExtD(ZeroExtD),
    .OpD(OpD),.FunctD(FunctD) , .PCF(PCF), .InstrF(InstrF) ,
    .ALUOutM(ALUOutM) , .WriteDataM(WriteDataM),.MemWriteM(MemWriteM) , .ReadDataM(ReadDataM)
) ;

always #5 clk=~clk;

initial begin
    #22;
    reset=1'b0;
    #1;
    if (PCF !== 32'h00000000) begin $display("FAIL reset PCF=%h", PCF); errors=errors+1; end
    if (MemWriteM!==1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors = errors + 1; end

    @(posedge clk);
    #1;
    if (PCF !== 32'h00000004) begin $display("FAIL edge1 PCF=%h", PCF); errors=errors+1; end
    if (OpD!==6'b001000) begin $display("FAIL OpD=%b", OpD); errors = errors + 1; end
    if (MemWriteM !== 1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors=errors+1; end

    @(posedge clk);
    #1;
    if (PCF!==32'h00000008) begin $display("FAIL edge2 PCF=%h", PCF); errors = errors + 1; end
    if (MemWriteM !== 1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors=errors+1; end

    @(posedge clk);
    #1;
    if (PCF !== 32'h0000000C) begin $display("FAIL edge3 PCF=%h", PCF); errors=errors+1; end
    if (ALUOutM!==32'h00000005) begin $display("FAIL ALUOutM=%h", ALUOutM); errors = errors + 1; end
    if (MemWriteM !== 1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors=errors+1; end

    @(posedge clk);
    #1;
    if (MemWriteM!==1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors = errors + 1; end

    @(posedge clk);
    #1;
    if (dut.rf.rf[8] !== 32'h00000005) begin $display("FAIL rf[8]=%h", dut.rf.rf[8]); errors=errors+1; end
    if (MemWriteM !== 1'b0) begin $display("FAIL MemWriteM=%b", MemWriteM); errors = errors + 1; end

    if (errors==0) $display("PASS tb_datapath");
    else $display("FAIL tb_datapath: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire

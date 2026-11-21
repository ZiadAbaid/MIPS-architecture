`timescale 1ns/1ps
`default_nettype none

module tb_pc_reg;
reg clk=1'b0;
reg reset = 1'b1;
reg[31:0] PCNextF=32'd0;
wire [31:0] PCF;
integer errors = 0;

pc_reg dut (
    .clk(clk) , .reset(reset),.PCNextF(PCNextF) , .PCF(PCF)
);

always #5 clk=~clk;

initial begin
    PCNextF = 32'h00000004;
    #6;
    if (PCF !== 32'h00000000) begin $display("FAIL reset got=%h", PCF); errors=errors+1; end

    #16;
    reset=1'b0;
    @(posedge clk);
    #1;
    if (PCF!==32'h00000004) begin $display("FAIL load 4 got=%h", PCF); errors = errors + 1; end

    PCNextF=32'h00000010;
    #1;
    if (PCF !== 32'h00000004) begin $display("FAIL hold got=%h", PCF); errors=errors+1; end

    @(posedge clk);
    #1;
    if (PCF !== 32'h00000010) begin $display("FAIL load 10 got=%h", PCF); errors = errors + 1; end

    reset = 1'b1;
    #1;
    if (PCF!==32'h00000000) begin $display("FAIL async reset got=%h", PCF); errors=errors+1; end

    if (errors == 0) $display("PASS tb_pc_reg");
    else $display("FAIL tb_pc_reg: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire

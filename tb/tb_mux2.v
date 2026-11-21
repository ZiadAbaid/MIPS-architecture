`timescale 1ns/1ps 
`default_nettype none

module tb_mux2;
reg[31:0] d0=32'd0;
reg [31:0] d1 = 32'd0;
reg s=1'b0;
wire[31:0] y;

reg[4:0] d0_5 = 5'd0;
reg[4:0] d1_5=5'd0;
reg s5 = 1'b0;
wire [4:0] y5;

integer errors = 0;

mux2 dut(
    .d0(d0) , .d1(d1) , .s(s),.y(y)
);

mux2 #(.WIDTH(5)) dut5 (
    .d0(d0_5),.d1(d1_5) , .s(s5) , .y(y5)
) ;

initial begin
    d0=32'hAAAAAAAA; d1 = 32'h55555555; s=1'b0;
    #1;
    if (y !== 32'hAAAAAAAA) begin $display("FAIL y s=0 got=%h", y); errors=errors+1; end

    s = 1'b1;
    #1;
    if (y!==32'h55555555) begin $display("FAIL y s=1 got=%h", y); errors = errors + 1; end

    d0_5 = 5'd8; d1_5=5'd10; s5 = 1'b0;
    #1;
    if (y5 !== 5'd8) begin $display("FAIL y5 s5=0 got=%d", y5); errors=errors+1; end

    s5=1'b1;
    #1;
    if (y5 !== 5'd10) begin $display("FAIL y5 s5=1 got=%d", y5); errors = errors + 1; end

    if (errors==0) $display("PASS tb_mux2");
    else $display("FAIL tb_mux2: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire

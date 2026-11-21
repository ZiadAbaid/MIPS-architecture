`timescale 1ns/1ps
`default_nettype none

module tb_adder;
reg[31:0] a=32'd0;
reg [31:0] b = 32'd0;
wire[31:0] y;
integer errors=0;

adder dut (
    .a(a) , .b(b),.y(y)
) ;

initial begin
    a=32'h00000000; b = 32'h00000004;
    #1;
    if (y !== 32'h00000004) begin $display("FAIL 1 got=%h", y); errors = errors + 1; end

    a = 32'h0000000C; b=32'h00000004;
    #1;
    if (y!==32'h00000010) begin $display("FAIL 2 got=%h", y); errors=errors+1; end

    a=32'h00000005; b=32'hFFFFFFFF;
    #1;
    if (y !== 32'h00000004) begin $display("FAIL 3 got=%h", y); errors = errors + 1; end

    a = 32'hFFFFFFFF; b = 32'h00000001;
    #1;
    if (y!==32'h00000000) begin $display("FAIL 4 got=%h", y); errors=errors+1; end

    a=32'h7FFFFFFF; b = 32'h00000001;
    #1;
    if (y !== 32'h80000000) begin $display("FAIL 5 got=%h", y); errors = errors + 1; end

    if (errors == 0) $display("PASS tb_adder");
    else $display("FAIL tb_adder: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire

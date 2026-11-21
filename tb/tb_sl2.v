`timescale 1ns/1ps 
`default_nettype none

module tb_sl2;
reg [31:0] a = 32'd0;
wire[31:0] y;
integer errors = 0;

sl2 dut(
    .a(a),.y(y)
);

initial begin
    a=32'h00000001;
    #1;
    if (y !== 32'h00000004) begin $display("FAIL 1 got=%h", y); errors=errors+1; end

    a = 32'h00000003;
    #1;
    if (y!==32'h0000000C) begin $display("FAIL 2 got=%h", y); errors = errors + 1; end

    a=32'hFFFFFFFE;
    #1;
    if (y !== 32'hFFFFFFF8) begin $display("FAIL 3 got=%h", y); errors=errors+1; end

    a = 32'h40000000;
    #1;
    if (y !== 32'h00000000) begin $display("FAIL 4 got=%h", y); errors = errors + 1; end

    if (errors==0) $display("PASS tb_sl2");
    else $display("FAIL tb_sl2: %0d errors", errors);
    $finish;
end
endmodule
`default_nettype wire

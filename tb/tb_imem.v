// tb_imem: Self-checking testbench for 64-word instruction memory.
`timescale 1ns/1ps 
`default_nettype none

module tb_imem; 
    localparam DIR = "C:/Users/monae/OneDrive/Desktop/MIPS-architecture-main/MIPS-architecture-main/programs/";

    reg  [31:0] A = 32'd0; 
    wire [31:0] RD;
    integer errors = 0;

    imem #(.MEMFILE({DIR, "imem_test.hex"})) dut (
        .A(A),
        .RD(RD)
    );

    task check_imem;
        input [31:0] addr_in;
        input [31:0] exp_rd;
        begin
            A = addr_in;
            #1;
            if (RD !== exp_rd) begin
                $display("FAIL: A=%0d got 0x%08h, expected 0x%08h", addr_in, RD, exp_rd);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        // Check addresses:
        // A=0   -> 20080005
        // A=4   -> 2009000A
        // A=12  -> 01095020
        // A=13  -> 01095020 (unaligned word 3)
        // A=16  -> 00000000 (uninitialized word 4)
        // A=256 -> 00000000 (out of 64-word range)
        check_imem(32'd0,   32'h20080005);
        check_imem(32'd4,   32'h2009000A);
        check_imem(32'd12,  32'h01095020);
        check_imem(32'd13,  32'h01095020);
        check_imem(32'd16,  32'h00000000);
        check_imem(32'd256, 32'h00000000);

        if (errors == 0)
            $display("PASS tb_imem");
        else
            $display("FAIL tb_imem: %0d errors", errors);

        $finish;
    end
endmodule
`default_nettype wire

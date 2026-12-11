// tb_hazard_unit: Independent self-checking testbench for hazard_unit (37 cases).
// Written from Project Milestone 2 Spec S3.2-S3.3 without inspecting hazard_unit.v.
`timescale 1ns/1ps
`default_nettype none

module tb_hazard_unit;
    reg  [4:0] RsD, RtD, RsE, RtE;
    reg  [4:0] WriteRegE, WriteRegM, WriteRegW;
    reg        RegWriteE, RegWriteM, RegWriteW;
    reg        MemtoRegE, MemtoRegM, BranchD;

    wire [1:0] ForwardAE, ForwardBE;
    wire       ForwardAD, ForwardBD;
    wire       StallF, StallD, FlushE;

    integer    errors = 0;

    hazard_unit dut (
        .RsD(RsD),
        .RtD(RtD),
        .RsE(RsE),
        .RtE(RtE),
        .WriteRegE(WriteRegE),
        .WriteRegM(WriteRegM),
        .WriteRegW(WriteRegW),
        .RegWriteE(RegWriteE),
        .RegWriteM(RegWriteM),
        .RegWriteW(RegWriteW),
        .MemtoRegE(MemtoRegE),
        .MemtoRegM(MemtoRegM),
        .BranchD(BranchD),
        .ForwardAE(ForwardAE),
        .ForwardBE(ForwardBE),
        .ForwardAD(ForwardAD),
        .ForwardBD(ForwardBD),
        .StallF(StallF),
        .StallD(StallD),
        .FlushE(FlushE)
    );

    task check_hz;
        input [4:0]   t_rsd, t_rtd, t_rse, t_rte;
        input [4:0]   t_wre, t_wrm, t_wrw;
        input         t_rwe, t_rwm, t_rww;
        input         t_mtre, t_mtrm, t_brd;
        input [1:0]   exp_fae, exp_fbe;
        input         exp_fad, exp_fbd;
        input         exp_sf, exp_sd, exp_fe;
        input [191:0] name;
        begin
            RsD       = t_rsd;
            RtD       = t_rtd;
            RsE       = t_rse;
            RtE       = t_rte;
            WriteRegE = t_wre;
            WriteRegM = t_wrm;
            WriteRegW = t_wrw;
            RegWriteE = t_rwe;
            RegWriteM = t_rwm;
            RegWriteW = t_rww;
            MemtoRegE = t_mtre;
            MemtoRegM = t_mtrm;
            BranchD   = t_brd;
            #1;
            if (ForwardAE !== exp_fae || ForwardBE !== exp_fbe ||
                ForwardAD !== exp_fad || ForwardBD !== exp_fbd ||
                StallF    !== exp_sf  || StallD    !== exp_sd  ||
                FlushE    !== exp_fe) begin
                $display("FAIL %s: FAE=%b(exp %b) FBE=%b(exp %b) FAD=%b(exp %b) FBD=%b(exp %b) SF=%b(exp %b) SD=%b(exp %b) FE=%b(exp %b)",
                         name,
                         ForwardAE, exp_fae, ForwardBE, exp_fbe,
                         ForwardAD, exp_fad, ForwardBD, exp_fbd,
                         StallF, exp_sf, StallD, exp_sd, FlushE, exp_fe);
                errors = errors + 1;
            end
        end
    endtask

    initial begin
        // -----------------------------------------------------------------
        // Rows 1-3: Baseline / No hazard
        // -----------------------------------------------------------------
        // 1. All-zero idle
        check_hz(5'd0, 5'd0, 5'd0, 5'd0, 5'd0, 5'd0, 5'd0,
                 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "01_idle_zero");

        // 2. Active distinct registers (rwe=rwm=rww=1)
        check_hz(5'd1, 5'd2, 5'd3, 5'd4, 5'd5, 5'd6, 5'd7,
                 1'b1, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "02_distinct_regs");

        // 3. Matching registers with writes disabled (rwe=rwm=rww=0)
        check_hz(5'd8, 5'd9, 5'd8, 5'd9, 5'd8, 5'd8, 5'd9,
                 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "03_writes_disabled");

        // -----------------------------------------------------------------
        // Rows 4-10: ForwardAE (EX stage operand A)
        // -----------------------------------------------------------------
        // 4. RAW 1 apart (MEM -> ForwardAE = 10)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd8, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b10, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "04_fwdAE_mem");

        // 5. RAW 2 apart (WB -> ForwardAE = 01)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd11, 5'd8,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b01, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "05_fwdAE_wb");

        // 6. MEM + WB conflict priority (MEM wins -> 10)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd8, 5'd8,
                 1'b0, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b10, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "06_fwdAE_mem_prio");

        // 7. MEM match with RegWriteM=0 falls through to WB (01)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd8, 5'd8,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b01, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "07_fwdAE_rwm0_wb");

        // 8. $zero never forwarded from MEM
        check_hz(5'd0, 5'd0, 5'd0, 5'd9, 5'd10, 5'd0, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "08_fwdAE_zero_mem");

        // 9. $zero never forwarded from WB
        check_hz(5'd0, 5'd0, 5'd0, 5'd9, 5'd10, 5'd11, 5'd0,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "09_fwdAE_zero_wb");

        // 10. No match on RsE
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd11, 5'd12,
                 1'b1, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "10_fwdAE_nomatch");

        // -----------------------------------------------------------------
        // Rows 11-19: ForwardBE & dual EX forwarding
        // -----------------------------------------------------------------
        // 11. RAW 1 apart / store data (MEM -> ForwardBE = 10)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd9, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b10, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "11_fwdBE_mem");

        // 12. RAW 2 apart (WB -> ForwardBE = 01)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd11, 5'd9,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b01, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "12_fwdBE_wb");

        // 13. MEM + WB conflict priority on RtE (MEM wins -> 10)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd9, 5'd9,
                 1'b0, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b10, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "13_fwdBE_mem_prio");

        // 14. MEM match with RegWriteM=0 falls through to WB (01)
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd9, 5'd9,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b01, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "14_fwdBE_rwm0_wb");

        // 15. $zero never forwarded on RtE from MEM
        check_hz(5'd0, 5'd0, 5'd8, 5'd0, 5'd10, 5'd0, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "15_fwdBE_zero_mem");

        // 16. $zero never forwarded on RtE from WB
        check_hz(5'd0, 5'd0, 5'd8, 5'd0, 5'd10, 5'd11, 5'd0,
                 1'b0, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "16_fwdBE_zero_wb");

        // 17. Simultaneous ForwardAE=10, ForwardBE=01
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd8, 5'd9,
                 1'b0, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b10, 2'b01, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "17_dual_AE10_BE01");

        // 18. Simultaneous ForwardAE=01, ForwardBE=10
        check_hz(5'd0, 5'd0, 5'd8, 5'd9, 5'd10, 5'd9, 5'd8,
                 1'b0, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0,
                 2'b01, 2'b10, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "18_dual_AE01_BE10");

        // 19. Simultaneous ForwardAE=10, ForwardBE=10 (same reg in RsE and RtE)
        check_hz(5'd0, 5'd0, 5'd8, 5'd8, 5'd10, 5'd8, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b10, 2'b10, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "19_dual_AE10_BE10");

        // -----------------------------------------------------------------
        // Rows 20-24: Load-use stall
        // -----------------------------------------------------------------
        // 20. lw -> use on RsD
        check_hz(5'd8, 5'd9, 5'd10, 5'd8, 5'd8, 5'd0, 5'd0,
                 1'b1, 1'b0, 1'b0, 1'b1, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "20_lw_stall_rsd");

        // 21. lw -> use on RtD
        check_hz(5'd8, 5'd9, 5'd10, 5'd9, 5'd9, 5'd0, 5'd0,
                 1'b1, 1'b0, 1'b0, 1'b1, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "21_lw_stall_rtd");

        // 22. lw -> use on both RsD and RtD
        check_hz(5'd8, 5'd8, 5'd10, 5'd8, 5'd8, 5'd0, 5'd0,
                 1'b1, 1'b0, 1'b0, 1'b1, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "22_lw_stall_both");

        // 23. Match on RtE with MemtoRegE=0 (no stall)
        check_hz(5'd8, 5'd9, 5'd10, 5'd8, 5'd8, 5'd0, 5'd0,
                 1'b1, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "23_no_lw_stall_mtr0");

        // 24. MemtoRegE=1 with no register match (no stall)
        check_hz(5'd1, 5'd2, 5'd4, 5'd3, 5'd3, 5'd0, 5'd0,
                 1'b1, 1'b0, 1'b0, 1'b1, 1'b0, 1'b0,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "24_no_lw_stall_nomatch");

        // -----------------------------------------------------------------
        // Rows 25-30: Branch forwarding in ID (BranchD=1)
        // -----------------------------------------------------------------
        // 25. beq 2 after ALU on RsD (ForwardAD=1, no stall)
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd3, 5'd8, 5'd4,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b1, 1'b0, 1'b0, 1'b0, 1'b0, "25_fwdAD_mem");

        // 26. beq 2 after ALU on RtD (ForwardBD=1, no stall)
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd3, 5'd9, 5'd4,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, "26_fwdBD_mem");

        // 27. beq 2 after ALU on both RsD and RtD (ForwardAD=1, ForwardBD=1, no stall)
        check_hz(5'd8, 5'd8, 5'd1, 5'd2, 5'd3, 5'd8, 5'd4,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b1, 1'b1, 1'b0, 1'b0, 1'b0, "27_fwdAD_BD_both");

        // 28. RegWriteM=0 -> ForwardAD=0, ForwardBD=0, no stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd3, 5'd8, 5'd4,
                 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "28_fwdAD_rwm0");

        // 29. $zero protection on RsD in ID forwarding
        check_hz(5'd0, 5'd9, 5'd1, 5'd2, 5'd3, 5'd0, 5'd4,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "29_fwdAD_zero");

        // 30. $zero protection on RtD in ID forwarding
        check_hz(5'd8, 5'd0, 5'd1, 5'd2, 5'd3, 5'd0, 5'd4,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "30_fwdBD_zero");

        // -----------------------------------------------------------------
        // Rows 31-37: Branch stalls & combined hazards
        // -----------------------------------------------------------------
        // 31. beq 1 after ALU on RsD -> stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd8, 5'd10, 5'd11,
                 1'b1, 1'b0, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "31_br_stall_alu_rsd");

        // 32. beq 1 after ALU on RtD -> stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd9, 5'd10, 5'd11,
                 1'b1, 1'b0, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "32_br_stall_alu_rtd");

        // 33. beq 1 after lw (lw in EX) -> stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd8, 5'd8, 5'd10, 5'd11,
                 1'b1, 1'b0, 1'b0, 1'b1, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "33_br_stall_lw_ex");

        // 34. beq 2 after lw (lw in MEM) on RsD -> ForwardAD=1 and stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd3, 5'd8, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b1, 1'b1,
                 2'b00, 2'b00, 1'b1, 1'b0, 1'b1, 1'b1, 1'b1, "34_br_stall_lw_mem_rsd");

        // 35. beq 2 after lw (lw in MEM) on RtD -> ForwardBD=1 and stall
        check_hz(5'd8, 5'd9, 5'd1, 5'd2, 5'd3, 5'd9, 5'd11,
                 1'b0, 1'b1, 1'b0, 1'b0, 1'b1, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b1, 1'b1, 1'b1, 1'b1, "35_br_stall_lw_mem_rtd");

        // 36. beq with nop/$zero in EX (WriteRegE=0, RegWriteE=1) -> MUST NOT stall
        check_hz(5'd8, 5'd0, 5'd0, 5'd0, 5'd0, 5'd10, 5'd11,
                 1'b1, 1'b0, 1'b0, 1'b0, 1'b0, 1'b1,
                 2'b00, 2'b00, 1'b0, 1'b0, 1'b0, 1'b0, 1'b0, "36_br_nop_zero_nostall");

        // 37. Combined EX forwarding + load-use stall:
        //     lw $t1, 0($t0) in EX (RsE=$t0=8, RtE=$t1=9, MemtoRegE=1)
        //     MEM writes $t0=8 (RegWriteM=1) -> ForwardAE=10
        //     ID reads $t1=9 (RsD=9, RtD=12) -> StallF=StallD=FlushE=1
        check_hz(5'd9, 5'd12, 5'd8, 5'd9, 5'd9, 5'd8, 5'd11,
                 1'b1, 1'b1, 1'b0, 1'b1, 1'b0, 1'b0,
                 2'b10, 2'b00, 1'b0, 1'b0, 1'b1, 1'b1, 1'b1, "37_comb_fwdAE_lwstall");

        if (errors == 0)
            $display("PASS tb_hazard_unit");
        else
            $display("FAIL tb_hazard_unit: %0d errors", errors);

        $finish;
    end
endmodule
`default_nettype wire

`timescale 1ns / 1ps
module jmp(
    input zero, Cond_Branch, Branch,
    input [3:0] inst,
    output reg jump
);
reg inst_test , cond_test;    //inst_test
always@(*)begin
    inst_test=((inst==12)&zero)|((~zero)&(inst==13));
    
    cond_test = Cond_Branch & inst_test;
    jump=Branch|cond_test;
end
endmodule

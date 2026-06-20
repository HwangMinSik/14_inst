`timescale 1ns / 1ps
module inst_split(inst, reg2Loc , addr1, addr2 , write_address , imm , op);
input [18:0] inst;
input reg2Loc;
output [4:0] addr1 , addr2 , write_address , imm;
output [3:0] op;
assign addr1 = inst[9:5];
assign addr2 = reg2Loc?inst[4:0]:inst[14:10];
assign write_address = inst[4:0];
assign imm = inst[14:10];
assign op=inst[18:15];
endmodule

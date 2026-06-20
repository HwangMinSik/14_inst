`timescale 1ns / 1ps
module processor(clk,reset);
input clk , reset;
wire [7:0] addr , eximm , data1 , data2 , ALUout , Memdata;
wire PCinc;
wire [18:0] inst;
wire [4:0] addr1 , addr2 , write_addr , imm;
wire [2:0] ALUOp;
wire [3:0] op;


PC PC(.clk(clk),.reset(reset),.PCout(addr),.PCin(jump?addr+eximm:addr+1),.PCinc(PCinc));
inst_mem Inst_Memory(.clk(clk),.address(addr),.inst(inst));
extender Extender(.in(imm),.out(eximm));
inst_split inst_split(.inst(inst),.addr1(addr1),.addr2(addr2),.write_address(write_addr),.imm(imm),.op(op),.reg2Loc(reg2Loc));
regfile regfile(.clk(clk),.addr1(addr1),.addr2(addr2),.write_addr(write_addr),.data1(data1),.data2(data2),.regwrite(regwrite),.write_data(MemtoReg?Memdata:ALUout));
ALU ALU(.d1(data1),.d2(ALUSrc?eximm:data2),.out(ALUout),.ALUOp(ALUOp),.zero(zero));
Data_Memory Data_Memory(.address(ALUout),.datain(data2),.clk(clk),.dataout(Memdata),.MemRead(MemRead),.MemWrite(MemWrite));
control control(.clk(clk),.reset(reset),.inst(op),.PCinc(PCinc),.reg2Loc(reg2Loc),.ALUSrc(ALUSrc),
                .ALUOp(ALUOp),.MemRead(MemRead),.MemWrite(MemWrite),.MemtoReg(MemtoReg),.regwrite(regwrite)
                ,.Branch(Branch),.Cond_Branch(Cond_Branch));
jmp jmp(.inst(op),.Branch(Branch),.Cond_Branch(Cond_Branch),.zero(zero),.jump(jump));
/*
(* dont_touch = "true" *)input clk, reset;
(* dont_touch = "true" *)wire [7:0] addr;
(* dont_touch = "true" *)wire [18:0] inst;
(* dont_touch = "true" *)wire [7:0] d1, d2 , imm ,ALUout , Memdata;
(* dont_touch = "true" *)wire [2:0] ALUOp;
(* dont_touch = "true" *)PC PC(.clk(clk),.reset(reset),.PCout(addr),.PCin(addr+8'b00000001),.PCinc(PCinc));
(* dont_touch = "true" *)inst_mem Inst_Memory(.clk(clk),.address(addr),.inst(inst));
(* dont_touch = "true" *)extender Sign_Extender(.clk(clk),.in(inst[14:10]),.out(imm));
(* dont_touch = "true" *)regfile regfile(.clk(clk),
                .addr1(inst[9:5]),
                .addr2(reg2Loc?inst[4:0]:inst[14:10]),
                .write_addr(inst[4:0]),
                .data1(d1),.data2(d2),
                .write_data(MemtoReg?Memdata:ALUout),
                .regwrite(regwrite));
(* dont_touch = "true" *)ALU ALU(.d1(d1),.d2(ALUSrc?imm:d2),.out(ALUout),.ALUOp(ALUOp));
(* dont_touch = "true" *)Data_Memory Data_Memory(.address(ALUout),.datain(d2),.clk(clk),.dataout(Memdata),.MemRead(MemRead),.MemWrite(MemWrite));
(* dont_touch = "true" *)control control(.clk(clk),.reset(reset),.inst(inst[18:15]),.PCinc(PCinc),.reg2Loc(reg2Loc),.ALUSrc(ALUSrc),
                .ALUOp(ALUOp),.MemRead(MemRead),.MemWrite(MemWrite),.MemtoReg(MemtoReg),.regwrite(regwrite));
*/
endmodule

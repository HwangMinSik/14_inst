`timescale 1ns / 1ps
module inst_mem(clk, address, inst);
input clk;
input [7:0] address;
output reg [18:0] inst;
reg [18:0] mem [0:255];
integer i=0;
initial begin
    mem[0]<=19'b0101000111111100000;  //ADDI X0,XZR,3
    mem[1]<=19'b0101000001111100001;  //ADDI X1,XZR,0
    mem[2]<=19'b0101000010000100001;  //jmp: ADDI X1,X1,1
    mem[3]<=19'b0110000010000000000;  //SUBI X0,X0,1
    mem[4]<=19'b1100000100000000000;  //CBZ X0,break
    mem[5]<=19'b1011111010000000000;  //B jmp
    mem[6]<=19'b0101010101111100010;  //break:ADDI X2,XZR,10
    mem[7]<=19'b0001000010000000100;  //ADD X4,X0,X1
    mem[8]<=19'b1010000001111100010;  //STUR X2,[XZR,0]
    mem[9]<=19'b1001000001111100011;  //LDUR X3,[XZR,0]
    
    for(i=10;i<256;i=i+1) mem[i]<=0;
end
always@(posedge clk) begin
    inst<=mem[address];
end
endmodule

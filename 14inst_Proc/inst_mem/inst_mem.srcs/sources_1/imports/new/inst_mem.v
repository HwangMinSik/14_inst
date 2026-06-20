`timescale 1ns / 1ps
module inst_mem(clk, address, inst);
input clk;
input [7:0] address;
output reg [18:0] inst;
reg [18:0] mem [0:255];
integer i=0;
initial begin
    mem[0]<=19'b0101000011111100000;  //ADDI X0,XZR,1
    mem[1]<=19'b1010000001111100000;  //STUR X0,[XZR,0]
    mem[2]<=19'b1001000001111100001;  //LDUR X1,[XZR,0]
    mem[3]<=19'b0001000010000000010;  //ADD X2,X0,X1
    
    for(i=4;i<256;i=i+1) mem[i]<=0;
end
always@(posedge clk) begin
    inst<=mem[address];
end
endmodule

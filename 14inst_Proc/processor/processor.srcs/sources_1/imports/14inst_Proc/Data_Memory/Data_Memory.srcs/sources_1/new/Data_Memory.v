`timescale 1ns / 1ps
module Data_Memory(clk, MemRead, MemWrite ,address ,datain, dataout);
input clk, MemRead, MemWrite;
input [7:0] datain, address;
output reg [7:0] dataout;
reg [7:0] memory [0:270];
integer i=0;
initial begin
    for(i=0;i<271;i=i+1) memory[i]<=0;
end
always@(posedge clk)begin
    if(MemRead==1)begin
        dataout=memory[address];
    end
    else begin
        dataout=8'bxxxxxxxx;
    end
    if(MemWrite==1)begin
        memory[address]=datain;
    end
    else begin
        
    end
end
endmodule

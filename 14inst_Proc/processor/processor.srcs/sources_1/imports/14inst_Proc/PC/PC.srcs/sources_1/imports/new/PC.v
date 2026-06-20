`timescale 1ns / 1ps
module PC(input clk,
          input reset,
          input PCinc, 
          input [7:0] PCin , 
          output reg [7:0] PCout
          );
always@(posedge clk or negedge reset) begin
    if(reset==0)begin
        PCout<=0;
    end
    else begin
        if(PCinc) PCout<=PCin;
        else PCout<=PCout;
    end
end
endmodule

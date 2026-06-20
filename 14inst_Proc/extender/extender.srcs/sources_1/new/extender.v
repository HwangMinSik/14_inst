`timescale 1ns / 1ps
module extender(in , out);
input [4:0] in;
output reg [7:0] out;
always@(*) begin
    if(in[4]==0) begin
        out<={3'b000, in};
    end
    else begin
        out<={3'b111, in};
    end
end
endmodule

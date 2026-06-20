`timescale 1ns / 1ps
module control(
    input clk, 
    input reset,
    input [3:0] inst,
    output reg [2:0] ALUOp,
    output reg PCinc , reg2Loc, regwrite,ALUSrc,MemRead,MemWrite,MemtoReg, Branch, Cond_Branch
    );
reg [3:0] state;
always@(posedge clk or negedge reset) begin
    if(reset==0) state<=0;
    else begin
        case(state)
            0:begin  //get pc
                state<=1;
            end
            1:begin  //get inst
                case(inst)
                    0: state<=2;  //nop
                    1: state<=3;  //(R) add
                    2: state<=3;  //(R)  sub
                    3: state<=3;  //(R) and
                    4: state<=3;  //(R) or
                    5: state<=4;  //(I) addi
                    6: state<=4;  //(I) subi
                    7: state<=4;  //(I) andi
                    8: state<=4;  //(I) ori
                    9: state<=5;   //ldur
                    10: state<=8;   //stur
                    11: state<=10;  //B
                    12: state<=11;  //CBZ
                    13: state<=11;  //CBNZ
                endcase
            end
            2:begin  //NOP
                state<=0;
            end
            3: state<=0;  //nop
            4: state<=0;  //(I) 1
            5: state<=6;  //LDUR 1
            6: state<=7;  //LDUR 2
            7: state<=0;  //LDUR 3
            8: state<=9;  //STUR 1
            9: state<=0;  //STUR 2
           10: state<=0; //B 1
           11: state<=0;  //CB 1
           default: state<=4'bxxxx;
        endcase
    end
end
always@(state)begin
    case(state)
        0:begin   //get PC
            PCinc<=0;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        1:begin   //get INST
            PCinc<=0;
            //reg2Loc
            reg2Loc<=0;
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        2:begin  //nop
            PCinc<=1;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        3:begin  //R
            PCinc<=1;
            reg2Loc<=0; 
            regwrite<=1;
            ALUSrc<=0;
            ALUOp<=inst[2:0];
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        4:begin   //I
            PCinc<=1;
            reg2Loc<=0; 
            regwrite<=1;
            ALUSrc<=1;
            ALUOp<=inst-4;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        5:begin  //LDUR 1
            PCinc<=0;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=1;
            ALUOp<=1;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        6:begin  //LDUR 2
            PCinc<=0;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=1;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        7:begin  //LDUR3
            PCinc<=1;
            reg2Loc<=0; 
            regwrite<=1;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=1; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        8:begin //STUR 1
            PCinc<=0;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=1;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        9:begin  //STUR 2
            PCinc<=1;
            reg2Loc<=1; 
            regwrite<=0;
            ALUSrc<=1;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=1;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=0;
        end
        10:begin  //B
            PCinc<=1;
            reg2Loc<=0; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=1; 
            Cond_Branch<=0;
        end
        11:begin
            PCinc<=1;
            reg2Loc<=1; 
            regwrite<=0;
            ALUSrc<=0;
            ALUOp<=0;  //pass
            MemRead<=0;
            MemWrite<=0;
            MemtoReg<=0; 
            Branch<=0; 
            Cond_Branch<=1;
        end
        default:begin
            PCinc<=1'bx;
            reg2Loc<=1'bx; 
            regwrite<=1'bx;
            ALUSrc<=1'bx;
            ALUOp<=1'bx;
            MemRead<=1'bx;
            MemWrite<=1'bx;
            MemtoReg<=1'bx; 
            Branch<=1'bx; 
            Cond_Branch<=1'bx;
        end
    endcase
end
endmodule

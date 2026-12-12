using System;
using System.Collections.Generic;
using System.Linq;

public sealed class Game2048
{
    public int[,] Board { get; } = new int[4, 4];
    private readonly Random random;
    public int Score { get; private set; }
    public bool Won { get; private set; }
    public Game2048(int seed = 0) { random = seed == 0 ? new Random() : new Random(seed); AddTile(); AddTile(); }
    public bool AddTile() { var empty = new List<(int r,int c)>(); for(int r=0;r<4;r++)for(int c=0;c<4;c++)if(Board[r,c]==0)empty.Add((r,c)); if(empty.Count==0)return false; var p=empty[random.Next(empty.Count)]; Board[p.r,p.c]=random.Next(10)==0?4:2; return true; }
    public bool Move(string direction)
    {
        int[,] next=(int[,])Board.Clone(); int gained=0;
        for(int line=0;line<4;line++) { var values=new List<int>(); for(int i=0;i<4;i++){int r=direction=="up"?i:direction=="down"?3-i:line;int c=direction=="left"?i:direction=="right"?3-i:line;int v=(direction=="up"||direction=="down")?Board[r,c]:Board[r,c]; if(v!=0)values.Add(v);}
            var merged=new List<int>(); for(int i=0;i<values.Count;i++){if(i+1<values.Count&&values[i]==values[i+1]){int v=values[i]*2;merged.Add(v);gained+=v;i++;if(v==2048)Won=true;}else merged.Add(values[i]);}
            while(merged.Count<4)merged.Add(0);for(int i=0;i<4;i++){int r=(direction=="up"||direction=="down")?(direction=="up"?i:3-i):line;int c=(direction=="left"||direction=="right")?(direction=="left"?i:3-i):line;next[r,c]=merged[i];}}
        bool changed=false;for(int r=0;r<4;r++)for(int c=0;c<4;c++)if(next[r,c]!=Board[r,c])changed=true;
        if(changed){Array.Copy(next,Board,next.Length);Score+=gained;AddTile();}return changed;
    }
    public bool CanMove(){for(int r=0;r<4;r++)for(int c=0;c<4;c++){if(Board[r,c]==0)return true;if(r<3&&Board[r,c]==Board[r+1,c]||c<3&&Board[r,c]==Board[r,c+1])return true;}return false;}
    public static bool SelfTest(){var g=new Game2048(7);Array.Clear(g.Board,0,16);g.Board[0,0]=2;g.Board[0,1]=2;g.Board[0,2]=4;g.Board[0,3]=4;bool moved=g.Move("left");return moved&&g.Score==12&&g.Board[0,0]==4&&g.Board[0,1]==8;}
}

public static class Program
{
    static void Draw(Game2048 g){Console.WriteLine("\nScore: "+g.Score);for(int r=0;r<4;r++){for(int c=0;c<4;c++)Console.Write("|{0,5}",g.Board[r,c]==0?".":g.Board[r,c].ToString());Console.WriteLine("|");}}
    public static void Main(string[] args){if(args.Contains("--test")){Console.WriteLine(Game2048.SelfTest()?"Self-test passed.":"Self-test failed.");Environment.ExitCode=Game2048.SelfTest()?0:1;return;}var g=new Game2048();Console.WriteLine("2048 | W A S D or arrows | Q quit");while(g.CanMove()){Draw(g);var k=Console.ReadKey(true).Key;string d=k switch{ConsoleKey.LeftArrow or ConsoleKey.A=>"left",ConsoleKey.RightArrow or ConsoleKey.D=>"right",ConsoleKey.UpArrow or ConsoleKey.W=>"up",ConsoleKey.DownArrow or ConsoleKey.S=>"down",ConsoleKey.Q=>"quit",_=>""};if(d=="quit")break;if(d!="")g.Move(d);if(g.Won){Draw(g);Console.WriteLine("You reached 2048!");break;}}Draw(g);if(!g.CanMove())Console.WriteLine("No moves left.");}
}

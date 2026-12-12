using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;

public static class CsvAnalytics
{
    public static List<string> ParseRow(string line)
    {
        var fields = new List<string>(); var current = new System.Text.StringBuilder(); bool quoted = false;
        for (int i=0;i<line.Length;i++) { char ch=line[i]; if(ch=='"') { if(quoted && i+1<line.Length && line[i+1]=='"'){current.Append('"');i++;} else quoted=!quoted; } else if(ch==','&&!quoted){fields.Add(current.ToString());current.Clear();} else current.Append(ch); }
        if(quoted) throw new FormatException("Unclosed quoted field"); fields.Add(current.ToString()); return fields;
    }
    public static string Analyze(string csv)
    {
        var lines=csv.Split(new[]{"\r\n","\n"},StringSplitOptions.RemoveEmptyEntries); if(lines.Length<2)throw new FormatException("CSV needs a header and at least one data row");
        var headers=ParseRow(lines[0]);var rows=lines.Skip(1).Select(ParseRow).ToList();
        if(rows.Any(r=>r.Count!=headers.Count))throw new FormatException("Rows have inconsistent column counts");
        var output=new List<string>{$"Rows: {rows.Count}",$"Columns: {headers.Count}"};
        for(int col=0;col<headers.Count;col++){
            var raw=rows.Select(r=>r[col]).Where(s=>!string.IsNullOrWhiteSpace(s)).ToList();
            var numbers=new List<double>();bool allNumeric=raw.Count>0;
            foreach(var value in raw){if(double.TryParse(value,NumberStyles.Float,CultureInfo.InvariantCulture,out double n))numbers.Add(n);else{allNumeric=false;break;}}
            if(allNumeric&&numbers.Count>0)output.Add($"{headers[col]}: numeric={numbers.Count}, min={numbers.Min().ToString("G",CultureInfo.InvariantCulture)}, max={numbers.Max().ToString("G",CultureInfo.InvariantCulture)}, avg={numbers.Average().ToString("G",CultureInfo.InvariantCulture)}");
            else output.Add($"{headers[col]}: non-empty={raw.Count}, distinct={raw.Distinct(StringComparer.Ordinal).Count()}");
        }
        return string.Join(Environment.NewLine,output);
    }
    public static bool SelfTest(){var result=Analyze("name,value\nalpha,2\nbeta,4\n");return result.Contains("Rows: 2")&&result.Contains("avg=3");}
}
public static class Program
{
    public static void Main(string[] args){if(args.Contains("--test")){bool ok=CsvAnalytics.SelfTest();Console.WriteLine(ok?"Self-test passed.":"Self-test failed.");if(!ok)Environment.ExitCode=1;return;}
        string path=args.FirstOrDefault()??"sample.csv";try{Console.WriteLine(CsvAnalytics.Analyze(File.ReadAllText(path)));}catch(Exception e){Console.Error.WriteLine(e.Message);Environment.ExitCode=1;}}
}

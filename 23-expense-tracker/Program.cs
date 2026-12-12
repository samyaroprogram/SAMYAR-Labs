using System.Globalization;
using System.Text;

record Expense(DateOnly Date, string Category, decimal Amount, string Note);
class Program
{
    static readonly string FilePath = Path.Combine(AppContext.BaseDirectory, "expenses.csv");
    static List<Expense> Load()
    {
        var result = new List<Expense>(); if (!File.Exists(FilePath)) return result;
        foreach (var line in File.ReadLines(FilePath).Skip(1))
        {
            var cells = ParseCsv(line); if (cells.Count != 4) continue;
            if (DateOnly.TryParse(cells[0], CultureInfo.InvariantCulture, out var date) && decimal.TryParse(cells[2], NumberStyles.Number, CultureInfo.InvariantCulture, out var amount)) result.Add(new(date, cells[1], amount, cells[3]));
        }
        return result;
    }
    static List<string> ParseCsv(string line)
    {
        var values = new List<string>(); var current = new StringBuilder(); bool quoted = false;
        for (int i=0;i<line.Length;i++) { char c=line[i]; if(c=='"' && quoted && i+1<line.Length && line[i+1]=='"'){current.Append('"');i++;} else if(c=='"') quoted=!quoted; else if(c==','&&!quoted){values.Add(current.ToString());current.Clear();} else current.Append(c); }
        values.Add(current.ToString()); return values;
    }
    static string Csv(string s) => "\"" + s.Replace("\"", "\"\"") + "\"";
    static void Save(List<Expense> items) { File.WriteAllText(FilePath, "date,category,amount,note\n" + string.Join("\n", items.Select(e => $"{e.Date:yyyy-MM-dd},{Csv(e.Category)},{e.Amount.ToString(CultureInfo.InvariantCulture)},{Csv(e.Note)}")) + "\n", new UTF8Encoding(false)); }
    static void Main()
    {
        var items=Load(); Console.WriteLine("SAMYAR Expense Tracker · " + FilePath);
        while(true)
        {
            Console.Write("\n1 List  2 Add  3 Total  4 Exit\n> "); var choice=Console.ReadLine();
            if(choice=="1") { if(items.Count==0) Console.WriteLine("No expenses yet."); foreach(var e in items) Console.WriteLine($"{e.Date:yyyy-MM-dd} | {e.Category} | {e.Amount:0.00} | {e.Note}"); }
            else if(choice=="2")
            {
                Console.Write("Date (YYYY-MM-DD, blank=today): "); var ds=Console.ReadLine(); var date=string.IsNullOrWhiteSpace(ds)?DateOnly.FromDateTime(DateTime.Today):(DateOnly.TryParse(ds,out var d)?d:default);
                Console.Write("Category: "); var cat=Console.ReadLine()?.Trim()??""; Console.Write("Amount: "); var raw=Console.ReadLine();
                if(date==default||cat.Length==0||!decimal.TryParse(raw,NumberStyles.Number,CultureInfo.InvariantCulture,out var amount)||amount<=0){Console.WriteLine("Invalid date, category, or positive amount.");continue;}
                Console.Write("Note: "); items.Add(new(date,cat,amount,Console.ReadLine()??"")); Save(items); Console.WriteLine("Saved.");
            }
            else if(choice=="3") Console.WriteLine("Total: "+items.Sum(e=>e.Amount).ToString("0.00",CultureInfo.InvariantCulture));
            else if(choice=="4"||choice==null) return; else Console.WriteLine("Choose 1, 2, 3, or 4.");
        }
    }
}

#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>

class Minesweeper {
    int rows, cols, mine_count;
    bool generated = false, lost = false, won = false;
    std::vector<std::vector<bool>> mines, open, flags;
    std::vector<std::vector<int>> around;
    std::mt19937 rng;

    void generate(int safe_r, int safe_c) {
        std::vector<int> cells;
        for (int i = 0; i < rows * cols; ++i) {
            int r = i / cols, c = i % cols;
            if (std::abs(r - safe_r) > 1 || std::abs(c - safe_c) > 1) cells.push_back(i);
        }
        std::shuffle(cells.begin(), cells.end(), rng);
        for (int i = 0; i < mine_count; ++i) mines[cells[i] / cols][cells[i] % cols] = true;
        for (int r = 0; r < rows; ++r) for (int c = 0; c < cols; ++c)
            for (int dr = -1; dr <= 1; ++dr) for (int dc = -1; dc <= 1; ++dc) {
                int nr = r + dr, nc = c + dc;
                if ((dr || dc) && nr >= 0 && nr < rows && nc >= 0 && nc < cols && mines[nr][nc]) ++around[r][c];
            }
        generated = true;
    }
    void reveal(int r, int c) {
        if (r < 0 || r >= rows || c < 0 || c >= cols || open[r][c] || flags[r][c]) return;
        open[r][c] = true;
        if (mines[r][c]) { lost = true; return; }
        if (around[r][c] == 0) for (int dr = -1; dr <= 1; ++dr) for (int dc = -1; dc <= 1; ++dc)
            if (dr || dc) reveal(r + dr, c + dc);
        int safe = 0;
        for (int y = 0; y < rows; ++y) for (int x = 0; x < cols; ++x) if (!mines[y][x] && open[y][x]) ++safe;
        won = safe == rows * cols - mine_count;
    }
public:
    Minesweeper(int r, int c, int m, unsigned seed = std::random_device{}())
        : rows(r), cols(c), mine_count(m), mines(r, std::vector<bool>(c)), open(r, std::vector<bool>(c)),
          flags(r, std::vector<bool>(c)), around(r, std::vector<int>(c)), rng(seed) {
        if (r < 3 || c < 3 || m < 1 || m > r * c - 9) throw std::invalid_argument("Invalid board dimensions or mine count");
    }
    void play(int r, int c) { if (lost || won || r < 0 || r >= rows || c < 0 || c >= cols) return; if (!generated) generate(r, c); reveal(r, c); }
    void toggle_flag(int r, int c) { if (!generated || lost || won || r < 0 || r >= rows || c < 0 || c >= cols || open[r][c]) return; flags[r][c] = !flags[r][c]; }
    bool is_open(int r, int c) const { return open[r][c]; }
    bool is_mine(int r, int c) const { return mines[r][c]; }
    bool is_won() const { return won; }
    bool is_lost() const { return lost; }
    void draw(bool show_mines = false) const {
        std::cout << "   "; for (int c = 0; c < cols; ++c) std::cout << c % 10 << ' '; std::cout << '\n';
        for (int r = 0; r < rows; ++r) { std::cout << r % 10 << "  "; for (int c = 0; c < cols; ++c) {
            char ch = flags[r][c] ? 'F' : open[r][c] ? (mines[r][c] ? '*' : around[r][c] ? char('0' + around[r][c]) : '.') : (show_mines && mines[r][c] ? '*' : '#');
            std::cout << ch << ' ';
        } std::cout << '\n'; }
    }
};

int main() {
    try {
        Minesweeper game(9, 9, 10);
        std::cout << "MINESWEEPER | r row col to reveal, f row col to flag, q to quit\n";
        while (!game.is_won() && !game.is_lost()) {
            game.draw(); std::cout << "> ";
            std::string action; if (!(std::cin >> action)) break;
            if (action == "q") break;
            int r, c; if (!(std::cin >> r >> c)) { std::cin.clear(); std::cin.ignore(10000, '\n'); continue; }
            if (action == "r") game.play(r, c); else if (action == "f") game.toggle_flag(r, c);
        }
        game.draw(game.is_lost());
        std::cout << (game.is_won() ? "You cleared the board!\n" : game.is_lost() ? "Mine hit. Game over.\n" : "Game closed.\n");
    } catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
}

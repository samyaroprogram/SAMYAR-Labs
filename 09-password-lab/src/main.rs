use std::io::{self, Write};

#[derive(Debug, PartialEq)]
pub struct Estimate { pub score: u8, pub label: &'static str, pub tips: Vec<&'static str> }

pub fn estimate(input: &str) -> Estimate {
    let mut tips = Vec::new();
    let len = input.chars().count();
    let mut pool = 0u32;
    if input.chars().any(|c| c.is_ascii_lowercase()) { pool += 26; } else { tips.push("Add lowercase letters."); }
    if input.chars().any(|c| c.is_ascii_uppercase()) { pool += 26; } else { tips.push("Add uppercase letters."); }
    if input.chars().any(|c| c.is_ascii_digit()) { pool += 10; } else { tips.push("Consider including digits."); }
    if input.chars().any(|c| !c.is_ascii_alphanumeric()) { pool += 33; } else { tips.push("Consider a few symbols."); }
    let mut score = 0u8;
    if len >= 8 { score += 1; } else { tips.push("Use at least 8 characters; longer is better."); }
    if len >= 12 { score += 1; } else { tips.push("Aim for 12 or more characters."); }
    if len >= 16 { score += 1; }
    if pool >= 62 { score += 1; }
    if pool >= 90 { score += 1; }
    let lower = input.to_ascii_lowercase();
    if ["password", "qwerty", "letmein", "admin", "123456", "welcome"].iter().any(|p| lower.contains(p)) {
        score = score.saturating_sub(2); tips.push("Avoid common words and sequences.");
    }
    if input.chars().collect::<Vec<_>>().windows(3).any(|w| w[0] == w[1] && w[1] == w[2]) {
        score = score.saturating_sub(1); tips.push("Avoid long repeated characters.");
    }
    let label = match score { 0..=1 => "Very weak", 2 => "Weak", 3 => "Fair", 4 => "Good", _ => "Strong" };
    Estimate { score, label, tips }
}

fn main() {
    print!("Enter sample text to estimate (input is not saved): "); let _ = io::stdout().flush();
    let mut value = String::new(); if io::stdin().read_line(&mut value).is_err() { eprintln!("Could not read input."); return; }
    let result = estimate(value.trim_end());
    println!("{} ({}/5)", result.label, result.score);
    for tip in result.tips { println!("- {}", tip); }
    println!("This is a simple local heuristic, not a security guarantee. The entered text is not stored.");
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test] fn longer_varied_input_scores_higher() { assert!(estimate("river").score < estimate("BlueRiver!4829#Sun").score); }
    #[test] fn common_phrase_is_penalized() { assert!(estimate("Password123456!").score < estimate("VioletOrbit!7392").score); }
    #[test] fn repeated_characters_are_penalized() { assert!(estimate("Abcdefgh111!!!").score < estimate("Abcdefgh19!Xyz").score); }
    #[test] fn empty_input_is_safe() { assert_eq!(estimate("").score, 0); }
}

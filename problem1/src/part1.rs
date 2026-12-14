use itertools::Itertools;
use macros::embed_lines;

embed_lines!("../input.txt");

pub fn main() {
    let nums = INPUT
        .into_iter()
        .map(|it| it.parse::<u64>().unwrap())
        .counts()
        .into_iter()
        .sorted_unstable_by_key(|it| it.1)
        .rev()
        .take(3)
        .map(|it| it.0)
        .product::<u64>();

    println!("Solution: {nums}");
}

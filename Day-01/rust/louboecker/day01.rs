use std::cmp::Reverse;

pub const INPUT: &[u8] = include_bytes!("day01.txt");

pub fn solve(input: &[u8]) -> (u64, u64) {
    let digits = input.iter().position(|&b| b == b'\n').unwrap_or(input.len());

    let mut counts = vec![0u32; 10usize.pow(digits as u32)];
    for line in input.chunks(digits + 1) {
        counts[parse(&line[..digits]) as usize] += 1;
    }

    let mut top = [(0, Reverse(0)); 3]; 
    let mut bottom = [(usize::MAX, Reverse(0)); 3];
    for (count, id) in counts
        .iter()
        .enumerate()
        .filter(|&(_, &count)| count > 0)
        .map(|(id, &count)| (count as usize, id as u64))
    {
        let key = (count, Reverse(id));
        if key > top[2] {
            top[2] = key;
            top.sort_unstable_by(|a, b| b.cmp(a));
        }
        if key < bottom[2] {
            bottom[2] = key;
            bottom.sort_unstable();
        }
    }

    let part1: u64 = top.iter().map(|&(_, Reverse(id))| id).product();
    let part2: u64 = bottom.iter().map(|&(_, Reverse(id))| id).product();

    (part1, part2)
}

fn parse(digits: &[u8]) -> u64 {
    digits.iter().fold(0, |n, &d| n * 10 + (d - b'0') as u64)
}

pub fn main() {
    let (part1, part2) = solve(INPUT);

    println!("Part 1: {:?}", part1);
    println!("Part 2: {:?}", part2);
}

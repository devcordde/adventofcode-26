use std::collections::HashMap;

pub fn main() {
    let input = include_str!("input.txt");

    let mut counter: HashMap<u32, u32> = HashMap::new();

    for number_str in input.lines() {
        let number = number_str.parse::<u32>().unwrap();

        let running_count = counter.get(&number).unwrap_or(&0);

        counter.insert(number, *running_count + 1);
    }

    let mut ids: Vec<&u32> = counter.keys().collect();

    ids.sort_by(|a, b| counter.get(*b).cmp(&counter.get(*a)));

    let part1 = &ids[0..=2].iter().copied().product::<u32>();
    
    println!("Part 1: {:?}", part1);
    
    let part2 = &ids[(ids.len() - 3)..=(ids.len() - 1)].iter().copied().product::<u32>();
    println!("Part 2: {:?}", part2);
}

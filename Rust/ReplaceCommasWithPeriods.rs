# Created using bard.google.com
use std::fs::File;
use std::io::prelude::*;
use std::io::BufReader;

fn main() {
    let input_file = File::open("input.txt").expect("Could not open input file");
    let mut input_reader = BufReader::new(input_file);

    let output_file = File::create("output.txt").expect("Could not create output file");
    let mut output_writer = BufWriter::new(output_file);

    for line in input_reader.lines() {
        let line = line.expect("Could not read line");
        let replaced_line = line.replace(",", ".");
        output_writer.write_all(replaced_line.as_bytes()).expect("Could not write line");
    }

    output_writer.flush().expect("Could not flush output");
}
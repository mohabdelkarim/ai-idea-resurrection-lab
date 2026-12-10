use std::env;
use std::fs::File;
use std::io::{self, BufRead, BufReader, Write};
use std::process;

/// Simple error type for the demo.
#[derive(Debug)]
enum SimpleError {
    Io(io::Error),
    MissingArgument,
}

impl From<io::Error> for SimpleError {
    fn from(err: io::Error) -> Self { SimpleError::Io(err) }
}

/// Reads from the given reader and writes only diff hunk header lines (those starting with "@@")
/// to the provided writer.
fn filter_hunks<R: BufRead, W: Write>(reader: R, mut writer: W) -> Result<(), SimpleError> {
    for line_res in reader.lines() {
        let line = line_res?;
        if line.starts_with("@@") {
            writeln!(writer, "{}", line)?;
        }
    }
    Ok(())
}

/// Entry point handling command‑line arguments.
fn run() -> Result<(), SimpleError> {
    let args: Vec<String> = env::args().collect();
    // Expect: program [--hunks-only] <file>
    if args.len() < 2 {
        return Err(SimpleError::MissingArgument);
    }

    // Determine if the flag is present.
    let (flag_present, file_path) = if args[1] == "--hunks-only" {
        if args.len() < 3 {
            return Err(SimpleError::MissingArgument);
        }
        (true, &args[2])
    } else {
        (false, &args[1])
    };

    // Open the input file.
    let file = File::open(file_path)?;
    let reader = BufReader::new(file);

    if flag_present {
        // Filter only hunk header lines.
        filter_hunks(reader, io::stdout())?;
    } else {
        // Default behaviour: just cat the file.
        let mut stdout = io::stdout();
        for line_res in reader.lines() {
            let line = line_res?;
            writeln!(stdout, "{}", line)?;
        }
    }
    Ok(())
}

fn main() {
    if let Err(e) = run() {
        eprintln!("Error: {:?}", e);
        process::exit(1);
    }
}
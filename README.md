# Number Range Analyzer

A Python desktop application for exploring integer ranges using Tkinter. It demonstrates input validation, basic algorithms and separation of application logic from the user interface.

## Screenshot

![Number Range Analyzer showing primes between 1 and 30](docs/screenshot.png)

## Features

- List all integers in an inclusive range.
- Find numbers divisible by 2, 3, 4, 5 or 9.
- Identify prime numbers, excluding values below 2.
- Display matching numbers, their count, sum and selected operation.
- Scrollable, read-only results and input validation.
- English interface, reset action and keyboard shortcuts.

The range is limited to 10,000 integers, with endpoints between -1,000,000,000 and 1,000,000,000, to keep the desktop interface responsive. Divisibility uses a stepped range instead of scanning all numbers. The primality test checks odd divisors only up to the integer square root.

## Run locally

Requires Python 3.10 or newer with Tkinter installed. On Debian/Ubuntu, install `python3-tk` if Tkinter is missing.

```bash
git clone https://github.com/ataberkgunes/number-range-analyzer-tkinter.git
cd number-range-analyzer-tkinter
python number_range_analyzer.py
```

Use `python3` instead of `python` if required by your system.

## Example

For the range 1 to 10, selecting Prime numbers returns 2, 3, 5 and 7, with count 4 and sum 17.

Press Enter to list all numbers, or Escape to reset.

## Tests

```bash
python -m unittest discover -s tests -v
```

Tests cover inclusive ranges, negative numbers, divisibility, primality, invalid input and range limits. GitHub Actions runs them on Windows and Linux.

## Project structure

```text
number_range_analyzer.py   Tkinter interface
number_analysis.py         Number-range operations
tests/                     Unit tests
```

## Author

Ataberk Güneş

## License

MIT — see [LICENSE](LICENSE).
